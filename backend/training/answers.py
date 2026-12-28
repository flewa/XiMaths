"""Vérification d'une réponse finale par SymPy : « 2 », « sqrt(2)/2 », « π/4 », « 1,5 ».

Les réponses viennent des utilisateurs : seule une petite grammaire passe (chiffres,
opérateurs, parenthèses, une lettre par variable et quelques fonctions connues)
avant toute analyse par SymPy, qui évalue du Python.
"""

import re
from functools import lru_cache

from sympy import (
    E,
    Add,
    Float,
    I,
    Integer,
    Mul,
    Pow,
    Rational,
    Symbol,
    cos,
    exp,
    latex,
    log,
    nan,
    oo,
    pi,
    simplify,
    sin,
    sqrt,
    tan,
    zoo,
)
from sympy.parsing.sympy_parser import (
    convert_xor,
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)

MAX_LENGTH = 100
# Garde contre les calculs interminables : 9^9^9 bloquerait le serveur.
MAX_EXPONENT = 100
ALLOWED_RE = re.compile(r"^[0-9A-Za-z+\-*/^()., ]*$")
NAMES = {
    "sqrt": sqrt,
    "exp": exp,
    "ln": log,
    "log": log,
    "sin": sin,
    "cos": cos,
    "tan": tan,
    "pi": pi,
    "e": E,
    "i": I,
    "oo": oo,
    "inf": oo,
    "infty": oo,
}
TRANSFORMATIONS = standard_transformations + (implicit_multiplication_application, convert_xor)
# Tout ce que l'expression analysée peut appeler : ni builtins, ni module.
GLOBALS = {
    "__builtins__": {},
    "Integer": Integer,
    "Float": Float,
    "Rational": Rational,
    "Symbol": Symbol,
    # Écrits explicitement par parse_expr quand l'évaluation est désactivée.
    "Add": Add,
    "Mul": Mul,
    "Pow": Pow,
}


def _parse(text):
    """Expression SymPy, ou None si le texte sort de la grammaire autorisée."""
    # √2 → sqrt(2) ; √(…) → sqrt(…).
    text = re.sub(r"√\s*(\d+|[A-Za-z])", r"sqrt(\1)", text.strip()).replace("√", "sqrt")
    text = text.replace("π", "pi").replace("∞", "oo").replace("−", "-")
    # « R = 2 » : on garde le membre de droite.
    text = text.rsplit("=", 1)[-1].strip()
    # Virgule décimale française, seulement entre deux chiffres.
    text = re.sub(r"(?<=\d),(?=\d)", ".", text)
    if not text or len(text) > MAX_LENGTH or not ALLOWED_RE.match(text):
        return None
    # Un point n'est permis qu'entre deux chiffres : pas d'accès aux attributs.
    if re.search(r"\.(?!\d)|(?<!\d)\.", text) or "," in text:
        return None
    for word in re.findall(r"[A-Za-z]+", text):
        if word not in NAMES and len(word) > 1:
            return None
    local = dict(NAMES)
    for letter in set(re.findall(r"\b[A-Za-z]\b", text)) - NAMES.keys():
        local[letter] = Symbol(letter)
    try:
        expression = parse_expr(
            text,
            local_dict=local,
            global_dict=dict(GLOBALS),
            transformations=TRANSFORMATIONS,
            evaluate=False,
        )
    except Exception:
        return None
    return expression if _small_powers(expression) else None


def _small_powers(expression):
    """Pas de tour de puissances, et des exposants numériques modestes."""
    for power in expression.atoms(Pow):
        exponent = power.exp
        if exponent.atoms(Pow):
            return False
        if exponent.is_number and abs(exponent.evalf(5)) > MAX_EXPONENT:
            return False
    return True


def check_answer(given, expected):
    """True ou False si les deux réponses se comparent ; None sinon (pas de réponse
    attendue, ou une réponse qui ne se lit pas)."""
    if not expected.strip():
        return None
    target = _parse(expected)
    answer = _parse(given)
    if target is None or answer is None:
        return None
    try:
        if answer == target:  # couvre aussi les infinis, dont la différence n'est pas définie
            return True
        return bool(simplify(answer - target) == 0)
    except Exception:
        return None


# Au-delà, un nombre ou une formule se lit mieux comme l'auteur l'a écrit.
MAX_DIGITS = 9
MAX_LATEX = 160


def _tidy(node):
    """Calcule ce qui n'est que des fractions et des entiers, sans toucher au reste : « (4 + 1)^2 »
    devient 25, « (1 + sqrt(5))/2 » garde la forme et l'ordre choisis par l'auteur."""
    if not node.args:
        return node
    args = [_tidy(arg) for arg in node.args]
    if not isinstance(node, (Add, Mul, Pow)):
        return node.func(*args, evaluate=False)
    if isinstance(node, Pow):
        value = Pow(*args) if all(arg.is_Rational for arg in args) else None
        short = value is not None and (not value.is_Rational or len(str(value)) <= MAX_DIGITS)
        return value if short else Pow(*args, evaluate=False)
    args = [part for arg in args for part in (arg.args if isinstance(arg, type(node)) else [arg])]
    numbers = [arg for arg in args if arg.is_Rational]
    total = type(node)(*numbers)
    rest = [arg for arg in args if not arg.is_Rational]
    if not rest:
        return total
    if numbers and total != type(node).identity:
        # Un facteur se lit devant ; un terme reste à la place du premier nombre.
        rest.insert(0 if isinstance(node, Mul) else args.index(numbers[0]), total)
    return rest[0] if len(rest) == 1 else type(node)(*rest, evaluate=False)


@lru_cache(maxsize=512)
def answer_latex(text):
    """La réponse écrite en maths : « -1/((4) + 1)^2 » donne -1/25, en fraction. Vide si elle ne se
    lit pas : il reste alors le texte d'origine."""
    expression = _parse(text)
    if expression is None:
        return ""
    try:
        tidied = _tidy(expression)
        if tidied.has(zoo, nan):
            return ""
        written = latex(tidied, ln_notation=True, decimal_separator="comma", order="none")
    except Exception:
        return ""
    return written if len(written) <= MAX_LATEX else ""
