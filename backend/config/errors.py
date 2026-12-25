from ninja.errors import HttpError


class RuleError(ValueError):
    """Une règle métier refuse l'action : déjà relu, déjà voté, mauvais statut…

    L'API la renvoie en 409 avec le message, qui s'adresse à l'utilisateur.
    """


class FieldError(HttpError):
    """Un champ du formulaire est refusé : le site affiche le message sous ce champ."""

    def __init__(self, status_code, message, field):
        super().__init__(status_code, message)
        self.field = field
