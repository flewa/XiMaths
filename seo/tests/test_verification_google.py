"""Tests de seo/verification_google.py : python -m unittest discover -s seo/tests"""

import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import verification_google as vg  # noqa: E402


class FakeResponse:
    def __init__(self, status, payload):
        self.status_code = status
        self.ok = 200 <= status < 300
        self._payload = payload

    def json(self):
        if self._payload is None:
            raise ValueError("pas de JSON")
        return self._payload


class FakeHttp:
    """Répond dans l'ordre des appels et garde ce qui a été demandé."""

    def __init__(self, *responses):
        self.responses = list(responses)
        self.calls = []

    def _answer(self, method, url, **kwargs):
        self.calls.append((method, url, kwargs))
        return self.responses.pop(0)

    def post(self, url, **kwargs):
        return self._answer("POST", url, **kwargs)

    def put(self, url, **kwargs):
        return self._answer("PUT", url, **kwargs)

    def get(self, url, **kwargs):
        return self._answer("GET", url, **kwargs)


OWNERS = {"owners": ["proprietaire@example.com", "compte@projet.iam.gserviceaccount.com"]}


class VerificationFileTests(unittest.TestCase):
    def test_name_and_content(self):
        name, content = vg.verification_file("google0123456789abcdef.html")
        self.assertEqual(name, "google0123456789abcdef.html")
        self.assertEqual(content, "google-site-verification: google0123456789abcdef.html")

    def test_unexpected_token_is_refused(self):
        for token in ("<meta name=x>", "google../../etc.html", "abc.html", "google123.txt"):
            with self.subTest(token=token), self.assertRaises(ValueError):
                vg.verification_file(token)


class DnsRecordTests(unittest.TestCase):
    def test_value_is_kept_as_given(self):
        token = "google-site-verification=AbC_12-x"
        self.assertEqual(vg.dns_record(token), token)

    def test_unexpected_token_is_refused(self):
        for token in ("google42.html", "google-site-verification=", "google-site-verification=a b", "v=spf1 -all"):
            with self.subTest(token=token), self.assertRaises(ValueError):
                vg.dns_record(token)


class TokenTests(unittest.TestCase):
    def test_asks_for_a_file_token_for_the_site(self):
        http = FakeHttp(FakeResponse(200, {"method": "FILE", "token": "google42.html"}))
        self.assertEqual(vg.get_token(http), "google42.html")
        method, url, kwargs = http.calls[0]
        self.assertEqual((method, url), ("POST", f"{vg.VERIFICATION_API}/token"))
        self.assertEqual(kwargs["json"]["verificationMethod"], "FILE")
        self.assertEqual(kwargs["json"]["site"], {"type": "SITE", "identifier": "https://ximaths.fr/"})

    def test_asks_for_a_dns_token_for_the_domain(self):
        http = FakeHttp(FakeResponse(200, {"method": "DNS_TXT", "token": "google-site-verification=abc"}))
        self.assertEqual(vg.get_token(http, "dns"), "google-site-verification=abc")
        _, _, kwargs = http.calls[0]
        self.assertEqual(kwargs["json"]["verificationMethod"], "DNS_TXT")
        self.assertEqual(kwargs["json"]["site"], {"type": "INET_DOMAIN", "identifier": "ximaths.fr"})

    def test_disabled_api_says_what_to_enable(self):
        error = {"error": {"code": 403, "status": "PERMISSION_DENIED",
                           "message": "API disabled in project 123456789",
                           "details": [{"reason": "SERVICE_DISABLED"}]}}
        http = FakeHttp(FakeResponse(403, error))
        with self.assertRaises(SystemExit) as raised:
            vg.get_token(http)
        message = str(raised.exception.code)
        self.assertIn("Site Verification API", message)
        self.assertNotIn("123456789", message)


class ValidationTests(unittest.TestCase):
    def test_validates_adds_the_property_and_lists_levels(self):
        http = FakeHttp(
            FakeResponse(200, {"id": "https%3A%2F%2Fximaths.fr%2F", **OWNERS}),
            FakeResponse(204, None),
            FakeResponse(200, {"siteEntry": [{"siteUrl": "https://ximaths.fr/", "permissionLevel": "siteOwner"}]}),
        )
        self.assertEqual(vg.verify(http), [("https://ximaths.fr/", "siteOwner")])
        (m1, u1, k1), (m2, u2, _), (m3, u3, _) = http.calls
        self.assertEqual((m1, u1, k1["params"]), ("POST", f"{vg.VERIFICATION_API}/webResource", {"verificationMethod": "FILE"}))
        self.assertEqual((m2, u2), ("PUT", f"{vg.SEARCH_CONSOLE_API}/sites/https%3A%2F%2Fximaths.fr%2F"))
        self.assertEqual((m3, u3), ("GET", f"{vg.SEARCH_CONSOLE_API}/sites"))

    def test_dns_validation_adds_the_domain_property(self):
        http = FakeHttp(
            FakeResponse(200, {"id": "dns%3A%2F%2Fximaths.fr", **OWNERS}),
            FakeResponse(204, None),
            FakeResponse(200, {"siteEntry": [{"siteUrl": "sc-domain:ximaths.fr", "permissionLevel": "siteOwner"}]}),
        )
        self.assertEqual(vg.verify(http, "dns"), [("sc-domain:ximaths.fr", "siteOwner")])
        (_, _, k1), (m2, u2, _), _ = http.calls
        self.assertEqual(k1["params"], {"verificationMethod": "DNS_TXT"})
        self.assertEqual(k1["json"]["site"], {"type": "INET_DOMAIN", "identifier": "ximaths.fr"})
        self.assertEqual((m2, u2), ("PUT", f"{vg.SEARCH_CONSOLE_API}/sites/sc-domain%3Aximaths.fr"))

    def test_missing_dns_record_is_explained(self):
        http = FakeHttp(FakeResponse(400, {"error": {"code": 400, "message": "token not found"}}))
        with self.assertRaises(SystemExit) as raised:
            vg.verify(http, "dns")
        self.assertIn("TXT", str(raised.exception.code))

    def test_dns_step_prints_the_record_to_add(self):
        http = FakeHttp(FakeResponse(200, {"method": "DNS_TXT", "token": "google-site-verification=abc"}))
        with mock.patch.object(vg, "session", return_value=http), \
                mock.patch.dict("os.environ", {"GITHUB_STEP_SUMMARY": ""}), \
                mock.patch("sys.stdout", new_callable=io.StringIO) as out:
            vg.main(["verification_google.py", "jeton-dns"])
        self.assertIn("`TXT`", out.getvalue())
        self.assertIn("google-site-verification=abc", out.getvalue())

    def test_missing_file_is_explained(self):
        http = FakeHttp(FakeResponse(400, {"error": {"code": 400, "message": "The necessary verification token could not be found on your site."}}))
        with self.assertRaises(SystemExit) as raised:
            vg.verify(http)
        self.assertIn("frontend/public", str(raised.exception.code))

    def test_owner_addresses_never_reach_the_public_log(self):
        """Les journaux d'un dépôt public sont publics : pas d'adresse de propriétaire."""
        http = FakeHttp(
            FakeResponse(200, {"id": "x", **OWNERS}),
            FakeResponse(204, None),
            FakeResponse(200, {"siteEntry": [{"siteUrl": "https://ximaths.fr/", "permissionLevel": "siteOwner"}]}),
        )
        with tempfile.NamedTemporaryFile("r", suffix=".md") as step_summary, \
                mock.patch.object(vg, "session", return_value=http), \
                mock.patch.dict("os.environ", {"GITHUB_STEP_SUMMARY": step_summary.name}), \
                mock.patch("sys.stdout", new_callable=io.StringIO) as out:
            vg.main(["verification_google.py", "validation"])
            written = out.getvalue() + Path(step_summary.name).read_text(encoding="utf-8")
        self.assertIn("siteOwner", written)
        self.assertNotIn("@", written)


if __name__ == "__main__":
    unittest.main()
