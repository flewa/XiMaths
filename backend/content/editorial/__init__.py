"""Exercices de la rédaction, publiés par le compte « XiMaths ».

Énoncés originaux sur des résultats classiques, ou repris d'oraux de concours, un fichier par lot, et
une banque publique reprise telle quelle (ccinp.py). Chaque réponse finale est lisible par SymPy
(training.answers) et a été vérifiée par un calcul indépendant ; un gabarit de défi donne sa réponse
en fonction des paramètres tirés. `manage.py import_exercises` les publie, en passant par la même
validation et la même détection de doublons qu'un exercice proposé sur le site. Les corrigés sont à
part, dans corriges/.
"""

from .ccinp import EXERCISES as CCINP
from .corriges import with_corrections
from .filieres import with_filieres
from .lot1 import EXERCISES as LOT1
from .lot10 import EXERCISES as LOT10
from .lot11 import EXERCISES as LOT11
from .lot12 import EXERCISES as LOT12
from .lot13 import EXERCISES as LOT13
from .lot2 import EXERCISES as LOT2
from .lot3 import EXERCISES as LOT3
from .lot4 import EXERCISES as LOT4
from .lot5 import EXERCISES as LOT5
from .lot6 import EXERCISES as LOT6
from .lot7 import EXERCISES as LOT7
from .lot8 import EXERCISES as LOT8
from .lot9 import EXERCISES as LOT9

# Le lot 4 est écrit pour les prépas BCPST, ECG et B/L ; les autres y sont rattachés à la main.
# Le lot 5 reprend des démonstrations classiques de MP, sans réponse finale.
# Les lots 6, 7 et 8 (prépa première année, deuxième année, L3) donnent leurs niveaux
# eux-mêmes, filières comprises.
# Le lot 9 complète la géométrie, l'arithmétique, les exercices difficiles et le master.
# Le lot 10 couvre les points du programme de première année qui n'avaient aucun exercice. Il est
# publié en commençant par la fin : les listes montrent le plus récent d'abord, donc le plus facile.
# Les lots 11, 12 et 13 reprennent des oraux des Mines et de Centrale (MP et MPI), leur source indiquée.
# La banque de l'oral du CCINP commence aussi par la fin : son exercice 1 est alors le premier.
EXERCISES = with_corrections(
    with_filieres(LOT1 + LOT2 + LOT3 + LOT5)
    + LOT4
    + LOT6
    + LOT7
    + LOT8
    + LOT9
    + LOT10[::-1]
    + LOT11
    + LOT12
    + LOT13
    + CCINP[::-1]
)
