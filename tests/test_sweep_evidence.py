import json
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

import httpx

from app.modules import username as lookup


class SweepEvidenceTests(unittest.IsolatedAsyncioTestCase):
    async def probe(self, site, status=200, headers=None, body=""):
        def response(request):
            return httpx.Response(status, headers=headers or {}, text=body)

        async with httpx.AsyncClient(transport=httpx.MockTransport(response)) as client:
            return await lookup.check_site(client, site, "sample", 3)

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
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory) / "sherlock.json").write_text(json.dumps(upstream))
            with patch.object(lookup, "DATA_DIR", Path(directory)), patch.object(lookup, "_sites_cache", None), patch.object(lookup.settings, "get", return_value=True):
                sites = await lookup.load_sites(None)
        with self.subTest(site="DeviantArt"):
            self.assertEqual(await self.probe(sites["DeviantArt"], body="<script>const text='Llama Not Found'</script>"), "found")
        with self.subTest(site="WordPress"):
            self.assertEqual(await self.probe(sites["WordPress"], 302, {"location":"https://wordpress.com/typo/?subdomain=sample"}), "missing")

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
