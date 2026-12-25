"""Second facteur de l'admin : un code par email, demandé à chaque nouvelle session."""

import re
from io import StringIO
from unittest import mock

from django.core import mail
from django.core.cache import cache
from django.core.management import CommandError, call_command
from django.test import TestCase

from content.tests import make_user


class AdminCodeTests(TestCase):
    def setUp(self):
        cache.clear()
        self.staff = make_user("sonia", is_staff=True, is_superuser=True)
        self.client.force_login(self.staff)

    def code(self):
        return re.search(r"\d{6}", mail.outbox[-1].subject).group()

    def test_the_password_alone_does_not_open_the_admin(self):
        response = self.client.get("/admin/accounts/user/")
        self.assertRedirects(response, "/admin/code/?next=%2Fadmin%2Faccounts%2Fuser%2F")
        self.assertEqual(mail.outbox[0].to, ["sonia@example.com"])

    def test_the_emailed_code_opens_the_requested_page_once(self):
        page = self.client.get("/admin/code/?next=/admin/accounts/user/")
        self.assertContains(page, "s•••@example.com")
        self.assertNotContains(page, "sonia@example.com")
        code = self.code()
        # Un espace au milieu, comme on le recopie parfois.
        response = self.client.post("/admin/code/", {"code": f"{code[:3]} {code[3:]}", "next": "/admin/accounts/user/"})
        self.assertRedirects(response, "/admin/accounts/user/")
        self.assertEqual(self.client.get("/admin/").status_code, 200)
        # Une autre session, avec le même code.
        self.client.logout()
        self.client.force_login(self.staff)
        self.assertContains(self.client.post("/admin/code/", {"code": code}), "pas le bon")

    def test_a_code_dies_after_five_wrong_tries(self):
        self.client.get("/admin/code/")
        code = self.code()
        wrong = "000000" if code != "000000" else "111111"
        for _ in range(5):
            self.assertContains(self.client.post("/admin/code/", {"code": wrong}), "pas le bon")
        self.assertContains(self.client.post("/admin/code/", {"code": code}), "pas le bon")

    def test_reloading_the_page_sends_one_email(self):
        for _ in range(3):
            self.client.get("/admin/code/")
        self.assertEqual(len(mail.outbox), 1)

    def test_it_never_redirects_to_another_site(self):
        self.client.get("/admin/code/")
        response = self.client.post("/admin/code/", {"code": self.code(), "next": "https://exemple.org/admin/"})
        self.assertRedirects(response, "/admin/")

    def test_when_the_email_fails_the_page_says_so_and_the_server_gives_a_code(self):
        with mock.patch("accounts.admin_code.send_mail", return_value=0):
            self.assertContains(self.client.get("/admin/code/"), "L'email n'est pas parti", html=False)
        out = StringIO()
        call_command("code_admin", "sonia", stdout=out)
        self.client.get("/admin/code/")  # recharger la page n'annule pas ce code
        code = re.search(r"\d{6}", out.getvalue()).group()
        self.assertRedirects(self.client.post("/admin/code/", {"code": code}), "/admin/")

    def test_a_member_is_neither_asked_nor_given_a_code(self):
        member = make_user("lea")
        self.client.force_login(member)
        self.assertRedirects(self.client.get("/admin/"), "/admin/login/?next=/admin/")
        self.assertEqual(self.client.get("/admin/code/").status_code, 302)
        self.assertEqual(mail.outbox, [])
        with self.assertRaises(CommandError):
            call_command("code_admin", "lea")

    def test_the_site_itself_does_not_ask_for_it(self):
        self.assertEqual(self.client.get("/api/auth/me").json()["username"], "sonia")

    def test_every_page_carries_a_content_policy(self):
        for path in ("/admin/code/", "/admin/login/", "/api/health"):
            self.assertIn("frame-ancestors 'none'", self.client.get(path)["Content-Security-Policy"])
