from django.core.management.base import BaseCommand, CommandError

from accounts.admin_code import create_code, hold_email
from accounts.attempts import account_for


class Command(BaseCommand):
    help = "Donne un code pour ouvrir l'administration, si l'email n'arrive pas. À lancer sur le serveur."

    def add_arguments(self, parser):
        parser.add_argument("pseudo", help="Pseudo ou adresse email d'un compte de l'équipe.")

    def handle(self, *args, pseudo, **options):
        user = account_for(pseudo)
        if user is None or not user.is_staff or not user.is_active:
            raise CommandError("Aucun compte actif de l'équipe n'a ce pseudo ou cette adresse.")
        code = create_code(user)
        hold_email(user)
        self.stdout.write(f"Code de {user.username}, valable 10 minutes : {code}")
