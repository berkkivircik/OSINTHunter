import asyncio
import json
import unittest
from unittest.mock import Mock, patch
from types import SimpleNamespace

import httpx

from app.engine import Context
from app.modules.username import PROFILE_CHECKS, UsernameProfiles, _check_profile


def body(status, text, content_type="text/html"):
    return httpx.Response(status, text=text, headers={"Content-Type": content_type})


def payload(status, data):
    return httpx.Response(status, json=data)


class ProfileResponseTests(unittest.IsolatedAsyncioTestCase):
    async def classify(self, platform, *responses, username="example", expected_path=None):
        replies = iter(responses)

        def reply(request):
            if expected_path is not None:
                self.assertEqual(request.url.raw_path, expected_path)
            return next(replies)

        async with httpx.AsyncClient(transport=httpx.MockTransport(reply), follow_redirects=True) as client:
            ctx = Context(SimpleNamespace(http=client), SimpleNamespace(case_id=0), {"value": username}, None)
            state, _ = await _check_profile(ctx, platform, username)
            return state

    async def test_provider_specific_negative_responses(self):
        cases = {
            "Keybase": [payload(200, {"status": {"code": 0, "name": "OK"}, "them": [None]})],
            "Bluesky": [payload(400, {"error": "InvalidRequest", "message": "Profile not found"})],
            "Mastodon": [payload(404, {"error": "Record not found"})],
            "Chess.com": [payload(404, {"code": 0, "message": 'User "example" not found.'})],
            "Lichess": [payload(404, {"error": "Not found"})],
            "Minecraft": [payload(404, {"path": "/users/profiles/minecraft/example",
                                        "errorMessage": "Couldn't find any profile with name example"})],
            "Steam": [body(200, "<response><error>The specified profile could not be found.</error></response>", "text/xml")],
            "Dev.to": [payload(404, {"error": "not found", "status": 404})],
            "Docker Hub": [payload(404, {"message": "User not found", "errinfo": {}})],
            "Lobsters": [body(404, "<html><title>User not found | Lobsters</title></html>")],
            "Stack Overflow": [payload(200, {"items": [], "has_more": False})],
            "Hacker News": [payload(200, None), body(200, "No such user.")],
            "X/Twitter": [payload(404, {"code": 404, "message": "User not found"}),
                          body(404, "<title>User Profile Not Found - X | 404 Error</title>")],
        }
        for platform, replies in cases.items():
            with self.subTest(platform=platform):
                self.assertEqual(await self.classify(platform, *replies), "missing")

    async def test_generic_or_incomplete_responses_remain_inconclusive(self):
        cases = {
            "Keybase": [payload(200, {"them": [None]})],
            "Bluesky": [payload(400, {"error": "InvalidRequest", "message": "Invalid handle"})],
            "Mastodon": [body(404, "Not Found")],
            "Chess.com": [payload(404, {"code": 0, "message": 'User "someoneelse" not found.'})],
            "Minecraft": [payload(404, {"errorMessage": "Couldn't find any profile with name other"})],
            "Steam": [body(200, "<response><error>Community is unavailable.</error></response>", "text/xml")],
            "Dev.to": [payload(404, {"error": "API route not found"})],
            "Docker Hub": [payload(404, {"message": "Route not found"})],
            "Lobsters": [body(404, "<title>Page not found | Lobsters</title>")],
            "Stack Overflow": [payload(200, {"items": [], "has_more": True})],
            "Hacker News": [payload(200, None), body(200, "temporarily unavailable")],
            "X/Twitter": [payload(404, {"code": 404, "message": "User not found"}), body(200, "Sign in")],
        }
        for platform, replies in cases.items():
            with self.subTest(platform=platform):
                self.assertEqual(await self.classify(platform, *replies), "ambiguous")

    async def test_tiktok_challenge_stops_profile_check(self):
        challenge = body(200, '<html><script>var SlardarWAF = {}</script></html>')
        embed = payload(200, {"author_url": "https://www.tiktok.com/@example", "author_name": "Example"})
        self.assertEqual(await self.classify("TikTok", challenge, embed), "blocked")

    async def test_x_missing_page_in_default_app_language(self):
        fx = payload(404, {"code": 404, "message": "User not found"})
        page = body(404, "<title>Perfil de usuario no encontrado: X | Error 404</title>")
        self.assertEqual(await self.classify("X/Twitter", fx, page), "missing")

    async def test_public_identity_survives_enrichment_failure(self):
        for platform in ("X/Twitter", "Instagram"):
            for title, expected in (("Example (@example)", "found"), ("Other (@other)", "blocked"),
                                    ("Sign in", "blocked")):
                with self.subTest(platform=platform, title=title):
                    page = body(200, f'<meta property="og:type" content="profile"><meta property="og:title" content="{title}">')
                    result = await self.classify(platform, payload(429, {}), page)
                    self.assertEqual(result, expected)
        self.assertEqual(await self.classify("X/Twitter", payload(403, {}), body(200, '<title>@example</title>')), "blocked")

    async def test_rate_limited_enrichment_waits_before_next_request(self):
        hosts = []
        def reply(request):
            hosts.append(request.url.host)
            if request.url.host == "api.fxtwitter.com":
                return httpx.Response(429, headers={"Retry-After": "120"})
            return body(200, '<meta property="og:type" content="profile"><meta property="profile:username" content="example">')

        async with httpx.AsyncClient(transport=httpx.MockTransport(reply)) as client:
            ctx = SimpleNamespace(http=client)
            for _ in range(2):
                self.assertEqual((await _check_profile(ctx, "X/Twitter", "example"))[0], "found")
        self.assertEqual(hosts, ["api.fxtwitter.com", "x.com", "x.com"])

    async def test_profile_url_checks_only_its_own_platform(self):
        module = UsernameProfiles()
        for url, site in (("https://www.instagram.com/example.name/", "Instagram"), ("https://x.com/example", "X/Twitter")):
            entity = {"type": "url", "value": url}
            self.assertTrue(module.applies(entity))
            ctx = SimpleNamespace(entity=entity, value=url, enrich=Mock())
            with patch("app.modules.username._check_profile", return_value=("ambiguous", None)) as check:
                await module.run(ctx)
            check.assert_awaited_once_with(ctx, site, url.rstrip("/").rsplit("/", 1)[1])
            self.assertEqual(ctx.enrich.call_args.args[0]["_estado_perfiles"], {site: "ambiguous"})
        for url in ("https://x.com/example/status/123", "https://x.com.example.org/example", "https://www.instagram.com/p/123/"):
            self.assertFalse(module.applies({"type": "url", "value": url}))

    async def test_youtube_decodes_vanity_handles_in_supported_scripts(self):
        cases = (
            ("猫", b"/@%E7%8C%AB", "http://www.youtube.com/@%E7%8C%AB/"),
            ("한", b"/@%ED%95%9C", "https://www.youtube.com/@한"),
            ("CAFÉ·Canal", b"/@CAF%C3%89%C2%B7Canal", "https://www.youtube.com/@caf%C3%A9%C2%B7canal"),
            ("শ্রী", b"/@%E0%A6%B6%E0%A7%8D%E0%A6%B0%E0%A7%80", "https://www.youtube.com/@শ্রী"),
        )
        for username, expected_path, vanity_url in cases:
            with self.subTest(username=username):
                meta = {"vanityChannelUrl": vanity_url}
                page = body(200, '"channelMetadataRenderer":' + json.dumps(meta))
                self.assertEqual(await self.classify("YouTube", page, username=username, expected_path=expected_path),
                                 "found")

    async def test_youtube_rejects_unsafe_path_inputs_before_requesting(self):
        for username in ("", "/猫", "name\\other", "name?query", "name#fragment", "%E7%8C%AB",
                         "..", "-name", "name·", "＠猫", "a😀", "name\n", "hello world"):
            with self.subTest(username=username):
                self.assertEqual(await self.classify("YouTube", username=username), "invalid")

    async def test_youtube_unicode_negative_requires_the_exact_profile(self):
        self.assertEqual(await self.classify("YouTube", body(404, "Not found"), username="猫",
                                             expected_path=b"/@%E7%8C%AB"),
                         "missing")
        redirect = httpx.Response(302, headers={"Location": "/error"})
        self.assertEqual(await self.classify("YouTube", redirect, body(404, "Not found"), username="猫"), "ambiguous")
        for vanity_url in ("https://www.youtube.com/@犬", "https://example.org/@猫",
                           "https://www.youtube.com/watch/@猫", "https://www.youtube.com/@%25E7%258C%25AB",
                           "https://www.youtube.com/@%E7%8C%AB%2F", "https://www.youtube.com/@猫?next=/other",
                           "https://www.youtube.com:8443/@猫"):
            with self.subTest(vanity_url=vanity_url):
                page = body(200, '"channelMetadataRenderer":' + json.dumps({"vanityChannelUrl": vanity_url}))
                self.assertEqual(await self.classify("YouTube", page, username="猫"), "ambiguous")

    async def test_provider_http_failures_preserve_their_cause(self):
        for platform in PROFILE_CHECKS:
            for status, expected in ((403, "blocked"), (503, "error")):
                with self.subTest(platform=platform, status=status):
                    replies = [payload(status, {"error": "Not found"})]
                    if platform in ("X/Twitter", "Instagram"):
                        replies.append(body(status, "Service unavailable"))
                    self.assertEqual(await self.classify(platform, *replies), expected)

    async def test_profile_module_bounds_parallel_connections(self):
        active = peak = 0

        async def observe(ctx, platform, username):
            nonlocal active, peak
            active += 1
            peak = max(peak, active)
            await asyncio.sleep(0)
            active -= 1
            return "missing", None

        ctx = SimpleNamespace(entity={"type": "username"}, value="example", enrich=Mock())
        with patch("app.modules.username._check_profile", observe):
            await UsernameProfiles().run(ctx)
        self.assertGreater(peak, 1)
        self.assertLessEqual(peak, 5)
        self.assertEqual(set(ctx.enrich.call_args.args[0]["_estado_perfiles"]), set(PROFILE_CHECKS))
