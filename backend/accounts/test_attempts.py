from unittest import mock

from django.contrib.auth.tokens import default_token_generator
from django.core.cache import cache
from django.test import TestCase
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode

from config.throttles import AnonRouteThrottle

from . import attempts
from .models import User

PASSWORD = "une-phrase-solide"


class AttemptTests(TestCase):
    def setUp(self):
        cache.clear()
        self.admin = User.objects.create_superuser("chef", "chef@example.com", PASSWORD)
        # La limite par minute et par adresse IP s'ajoute à celles-ci : on la teste à part.
        self.per_minute = mock.patch.object(AnonRouteThrottle, "allow_request", return_value=True)
        self.per_minute.start()
        self.addCleanup(self.per_minute.stop)

    def admin_login(self, password, username="chef", ip="10.0.0.1"):
        return self.client.post(
            "/admin/login/", {"username": username, "password": password}, headers={"x-forwarded-for": ip}
        )

    def site_login(self, password, login="chef", ip="10.0.0.1"):
        return self.client.post(
            "/api/auth/login",
            {"login": login, "password": password},
            content_type="application/json",
            headers={"x-forwarded-for": ip},
        )

    def test_the_admin_opens_with_the_right_password(self):
        self.assertEqual(self.admin_login("faux").status_code, 200)
        self.assertEqual(self.admin_login(PASSWORD).status_code, 302)

    def test_the_admin_stops_answering_after_ten_wrong_passwords(self):
        for _ in range(attempts.PER_ADDRESS):
            self.admin_login("faux")

        response = self.admin_login(PASSWORD)

        self.assertContains(response, "Trop d&#x27;essais")
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_the_admin_also_limits_an_address_that_changes_accounts(self):
        self.per_minute.stop()
        self.per_minute.stop()
        for number in range(10):
            self.admin_login("faux", username=f"inconnu{number}")
        self.assertContains(self.admin_login(PASSWORD), "Trop d&#x27;essais")
        self.assertEqual(self.admin_login(PASSWORD, ip="10.0.0.2").status_code, 302)

    def test_the_site_and_the_admin_share_the_count(self):
        for _ in range(attempts.PER_ADDRESS):
            self.admin_login("faux")
        # Par l'email comme par le pseudo : c'est le même compte.
        response = self.site_login(PASSWORD, login="CHEF@example.com")
        self.assertEqual(response.status_code, 429)
        self.assertIn("quart d'heure", response.json()["detail"])

    def test_changing_address_does_not_help_for_long(self):
        for number in range(attempts.PER_ACCOUNT):
            self.assertEqual(self.site_login("faux", ip=f"10.0.1.{number}").status_code, 401)
        self.assertEqual(self.site_login(PASSWORD, ip="10.0.2.1").status_code, 429)

    def test_one_address_cannot_lock_the_owner_out(self):
        for _ in range(attempts.PER_ACCOUNT + 5):
            self.site_login("faux", ip="10.0.0.9")
            self.assertEqual(self.site_login(PASSWORD, ip="10.0.0.1").status_code, 200)

    def test_the_right_password_clears_the_count(self):
        for _ in range(attempts.PER_ADDRESS - 1):
            self.site_login("faux")
        self.assertEqual(self.site_login(PASSWORD).status_code, 200)
        self.assertEqual(self.site_login("faux").status_code, 401)

    def test_an_unknown_name_is_blocked_like_a_real_one(self):
        for _ in range(attempts.PER_ADDRESS):
            self.assertEqual(self.site_login("faux", login="personne").status_code, 401)
        self.assertEqual(self.site_login("faux", login="personne").status_code, 429)

    def test_a_new_password_by_email_unlocks_the_account(self):
        for _ in range(attempts.PER_ADDRESS + 1):
            self.site_login("faux")
        self.client.post(
            "/api/auth/password-reset/confirm",
            {
                "uid": urlsafe_base64_encode(force_bytes(self.admin.pk)),
                "token": default_token_generator.make_token(self.admin),
                "password": "une-autre-phrase-solide",
            },
            content_type="application/json",
            headers={"x-forwarded-for": "10.0.0.1"},
        )
        self.assertEqual(self.site_login("une-autre-phrase-solide").status_code, 200)
