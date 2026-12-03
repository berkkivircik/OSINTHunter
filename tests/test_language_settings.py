import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import httpx

from app import analysis, main
from app.config import Settings


class LanguageSettingsTests(unittest.IsolatedAsyncioTestCase):
    async def test_saved_language_drives_new_browsers_and_ai_without_changing_other_preferences(self):
        with tempfile.TemporaryDirectory() as directory, patch("app.config._init_keyring", return_value=None):
            path = Path(directory) / "settings.json"
            settings = Settings(path)
            transport = httpx.ASGITransport(app=main.app)
            with patch.object(main, "settings", settings):
                async with httpx.AsyncClient(transport=transport, base_url="http://localhost") as client:
                    token = (await client.get("/")).cookies["osint_token"]
                    headers = {"X-Osint-Token": token}
                    response = await client.put("/api/settings", headers=headers, json={"username_timeout": 27})
                    self.assertEqual(response.status_code, 200)
                    previous = response.json()
                    response = await client.put("/api/settings", headers=headers, json={"lang": "tr"})
                    self.assertEqual(response.status_code, 200)
                    self.assertEqual(response.json(), {**previous, "lang": "tr"})

            saved = Settings(path)
            with patch.object(main, "settings", saved), patch.object(analysis, "settings", saved):
                self.assertIn('<meta name="osint-lang" content="tr">', main.index().body.decode())
                prompt = analysis._ai_system()
                self.assertIn("perfil breve de la persona en turco", prompt)
                self.assertIn("frase corta en turco", prompt)
                self.assertIn("misma persona|probable|dudosa|otra persona", prompt)
