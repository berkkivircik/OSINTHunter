import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

import httpx

from app.modules import username as lookup


class SweepEvidenceTests(unittest.IsolatedAsyncioTestCase):
    async def load_catalog(self, upstream=None):
        with tempfile.TemporaryDirectory() as directory:
            data_dir = Path(directory)
            if upstream is not None:
                (data_dir / "sherlock.json").write_text(json.dumps(upstream), encoding="utf-8")
            with (
                patch.object(lookup, "DATA_DIR", data_dir),
                patch.object(lookup, "_sites_cache", None),
                patch.object(lookup.settings, "get", return_value=upstream is not None),
            ):
                return await lookup.load_sites(None)

    async def probe(self, site, status=200, headers=None, body="", username="sample", request_url=None):
        def response(request):
            if request_url is not None:
                self.assertEqual(str(request.url), request_url)
            return httpx.Response(status, headers=headers or {}, text=body)

        async with httpx.AsyncClient(transport=httpx.MockTransport(response)) as client:
            return await lookup.check_site(client, site, username, 3)

    async def test_error_url_only_applies_to_redirects(self):
        site = {"url": "https://example.org/{}", "errorUrl": "https://example.org/{}", "errorType": "response_url"}
        self.assertEqual(await self.probe(site), "found")
        self.assertEqual(await self.probe(site, 406), "error")

    async def test_challenge_page_cannot_validate_reference(self):
        site = {"url": "https://example.org/{}", "errorType": "status_code"}
        for code, headers, body in [
            (202, {"x-amzn-waf-action": "challenge"}, ""),
            (200, {"cf-mitigated": "challenge"}, ""),
            (200, {}, "<html><title>Client Challenge</title></html>"),
            (451, {}, ""),
        ]:
            with self.subTest(code=code, headers=headers, body=body):
                self.assertEqual(await self.probe(site, code, headers, body), "blocked")

    async def test_an_accepted_request_is_not_a_profile(self):
        site = {"url": "https://example.org/{}", "errorType": "status_code"}
        self.assertEqual(await self.probe(site, 202), "ambiguous")

    async def test_linkedin_authwall_requires_evidence_from_linkedin(self):
        wall = "<script>window.location.href='/authwall';</script>"
        for host, status, body, expected in (
            ("www.linkedin.com", 999, wall, "blocked"),
            ("linkedin.com", 999, wall, "blocked"),
            ("www.linkedin.com", 999, "", "error"),
            ("www.linkedin.com", 200, "<a href='/authwall'>Sign in</a>", "found"),
            ("www.linkedin.com.example.org", 999, wall, "error"),
        ):
            with self.subTest(host=host, status=status, expected=expected):
                site = {"url": f"https://{host}/in/{{}}", "errorType": "status_code"}
                self.assertEqual(await self.probe(site, status, body=body), expected)

    async def test_catalog_session_cookie_is_not_replayed(self):
        seen = []
        def response(request):
            seen.append(request.headers.get("cookie"))
            return httpx.Response(404)
        site = {"url": "https://example.org/{}", "errorType": "status_code",
                "headers": {"Cookie": "stale=example; "}}
        async with httpx.AsyncClient(transport=httpx.MockTransport(response)) as client:
            await lookup.check_site(client, site, "sample", 3)
        self.assertEqual(seen, [None])

    async def test_live_catalog_rules_identify_known_profile_and_missing_blog(self):
        upstream = {
            "DeviantArt": {"url": "https://www.deviantart.com/{}", "errorType": "message",
                           "errorMsg": "Llama Not Found", "username_claimed": "blue"},
            "WordPress": {"url": "https://{}.wordpress.com/", "errorType": "response_url",
                          "errorUrl": "wordpress.com/typo/?subdomain=", "username_claimed": "blue"},
        }
        sites = await self.load_catalog(upstream)
        with self.subTest(site="DeviantArt"):
            profile = """<meta property="og:title" content="Sample on DeviantArt">
                <script>const text='Llama Not Found'</script>"""
            self.assertEqual(await self.probe(sites["DeviantArt"], body=profile), "found")
            self.assertEqual(await self.probe(sites["DeviantArt"], body="<title>About DeviantArt</title>"), "ambiguous")
        with self.subTest(site="WordPress"):
            self.assertEqual(await self.probe(sites["WordPress"], 302, {"location":"https://wordpress.com/typo/?subdomain=sample"}), "missing")

    async def test_pinterest_oembed_requires_profile_specific_positive_and_negative_evidence(self):
        site = (await self.load_catalog())["Pinterest"]
        for status, data, expected in (
            (200, {"provider_name": "Pinterest", "author_url": "https://www.pinterest.com/sample/"}, "found"),
            (200, {"provider_name": "Pinterest", "author_url": "https://www.pinterest.com/another/"}, "ambiguous"),
            (200, {"provider_name": "Pinterest", "author_url": None}, "ambiguous"),
            (400, {"error": "Url was not found: https://www.pinterest.com/sample/"}, "missing"),
            (400, {"error": "Url was not found: https://www.pinterest.com/another/"}, "ambiguous"),
            (400, {"error": "Bad request"}, "ambiguous"),
        ):
            with self.subTest(status=status, data=data):
                result = await self.probe(
                    site, status, body=json.dumps(data),
                    request_url="https://www.pinterest.com/oembed.json?url=https://www.pinterest.com/sample/",
                )
                self.assertEqual(result, expected)

        missing_international = {"error": "Url was not found: https://www.pinterest.com/música/"}
        result = await self.probe(
            site, 400, body=json.dumps(missing_international), username="música",
            request_url="https://www.pinterest.com/oembed.json?url=https://www.pinterest.com/m%C3%BAsica/",
        )
        self.assertEqual(result, "missing")

    async def test_ok_and_xing_require_profile_metadata(self):
        sites = await self.load_catalog()
        fixtures = (
            ("OK.ru", "admin", "profile", "https://ok.ru/profile/546404557558"),
            ("OK.ru", "ok", "organization", "https://ok.ru/group/50582132228315"),
            ("XING", "Sample_User", "profile", "https://www.xing.com/profile/Sample_User"),
            ("XING", "Sample_User", "website", "https://www.xing.com/profile/Sample_User"),
        )
        for name, username, resource_type, canonical in fixtures:
            with self.subTest(name=name, username=username, resource_type=resource_type):
                body = (
                    f'<link rel="canonical" href="{canonical}">'
                    f'<meta property="og:url" content="{canonical}">'
                    f'<meta property="og:type" content="{resource_type}">'
                )
                result = await self.probe(sites[name], body=body, username=username)
                if resource_type == "profile":
                    self.assertEqual(result, "found")
                else:
                    self.assertNotEqual(result, "found")

    async def test_catalog_api_checks_require_account_evidence(self):
        sites = await self.load_catalog()
        for name, data, expected in (
            ("Kick", {"slug": "Sample"}, "found"),
            ("Kick", {"slug": "another"}, "ambiguous"),
            ("Imgur", {"message": "Maintenance"}, "ambiguous"),
            ("YouNow", {"errorCode": 206, "userId": 123}, "found"),
            ("YouNow", {"errorCode": 206}, "ambiguous"),
            ("YouNow", {"errorCode": 102, "errorMsg": "No users found"}, "missing"),
            ("YouNow", {"errorCode": 500, "errorMsg": "Unexpected error"}, "ambiguous"),
        ):
            with self.subTest(name=name, data=data):
                self.assertEqual(await self.probe(sites[name], body=json.dumps(data)), expected)

    async def test_vimeo_distinguishes_profile_from_marketing_page(self):
        site = (await self.load_catalog())["Vimeo"]
        profile = '<meta property="og:type" content="profile">'
        marketing = '<meta property="og:type" content="website"><meta property="og:title" content="About Vimeo">'
        self.assertEqual(await self.probe(site, body=profile, username="staff"), "found")
        self.assertNotEqual(await self.probe(site, body=marketing, username="about"), "found")

    async def test_giphy_channel_and_missing_redirect(self):
        site = (await self.load_catalog())["Giphy"]
        channel = '<meta property="og:title" content="Disney GIFs on GIPHY - Be Animated">'
        self.assertEqual(await self.probe(site, body=channel, username="disney"), "found")
        self.assertEqual(await self.probe(site, 301, {"Location": "/explore/sample"}), "missing")
        self.assertNotIn(await self.probe(site, 301, {"Location": "/categories"}), ("found", "missing"))
        about = '<meta property="og:title" content="About GIPHY">'
        self.assertNotEqual(await self.probe(site, body=about, username="about"), "found")

    async def test_snapchat_accepts_short_and_numeric_handles_within_platform_rules(self):
        site = (await self.load_catalog())["Snapchat"]
        self.assertEqual(site["url"], "https://www.snapchat.com/@{}")
        for handle in ("nba", "abc1", "a12345678901234"):
            with self.subTest(handle=handle):
                self.assertEqual(await self.probe(site, username=handle), "found")
        for handle in ("ab", "a123456789012345", "1ab", "ab-"):
            with self.subTest(handle=handle):
                self.assertEqual(await self.probe(site, username=handle), "invalid")

    async def test_catalog_keeps_manual_profiles_and_excludes_other_resource_types(self):
        excluded = ("Discord", "Slack", "Periscope", "Kik", "Steam Community (Group)")
        upstream = {
            **{name: {"url": "https://example.org/{}", "errorType": "status_code"} for name in excluded},
            "threads": {"url": "https://www.threads.net/@{}", "errorType": "status_code"},
            "Giphy": {"url": "https://giphy.com/{}", "errorType": "status_code"},
        }
        local = await self.load_catalog()
        merged = await self.load_catalog(upstream)
        for sites in (local, merged):
            for key, expected_url in (("threads", "https://www.threads.com/@{}"), ("Giphy", "https://giphy.com/{}")):
                with self.subTest(key=key, sherlock=sites is merged):
                    self.assertEqual(sites[key]["url"], expected_url)
                    self.assertEqual([name for name in sites if name.casefold() == key.casefold()], [key])

        with patch.object(lookup.settings, "get", return_value=False):
            targets = lookup.sweep_targets(merged)
        self.assertTrue(set(excluded).isdisjoint(targets))
        self.assertIn("Tinder", targets)
        self.assertNotIn("OnlyFans", targets)

        with patch.object(lookup.settings, "get", return_value=True):
            nsfw_targets = lookup.sweep_targets(merged)
        self.assertTrue(set(excluded).isdisjoint(nsfw_targets))
        self.assertIn("OnlyFans", nsfw_targets)

        for key in ("Tinder", "OnlyFans"):
            with self.subTest(key=key):
                self.assertEqual(await lookup.check_site(None, merged[key], "sample", 3), "manual")

    async def test_transient_connection_failure_rechecked_after_the_sweep(self):
        calls = {}
        sites = {name: {"url": f"https://{name}.example/{{}}", "errorType": "status_code", "username_claimed": "reference"}
                 for name in ("first", "reference", "absent", "denied", "always")}

        def respond(req):
            name = req.url.host.split(".")[0]
            key = name, req.url.path
            calls[key] = calls.get(key, 0) + 1
            if (name == "always" or (name, req.url.path) in (("first", "/sample"), ("reference", "/reference")) and calls[key] == 1):
                raise httpx.ConnectTimeout("timed out", request=req)
            if name == "denied":
                return httpx.Response(403)
            return httpx.Response(200 if req.url.path == "/reference" else 404)

        async with httpx.AsyncClient(transport=httpx.MockTransport(respond)) as http:
            stats = await lookup.sweep_sites(SimpleNamespace(http=http, add=Mock()), sites, "sample", 12, 1)
        self.assertEqual(stats["outcomes"], {"first": "missing", "reference": "missing", "absent": "missing",
                                            "denied": "blocked", "always": "error"})
        self.assertEqual(calls["always", "/sample"], 2)
        self.assertEqual(calls["denied", "/sample"], 1)
        self.assertEqual(calls["absent", "/sample"], 1)
        self.assertEqual(stats["error"], 1)
