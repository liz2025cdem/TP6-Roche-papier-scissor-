from enum import Enum

class EtatJeu(Enum):
    NON_COMMENCE = 0
    TOUR_ACTIF = 1
    TOUR_TERMINE = 2
    PARTIE_TERMINEE = 3

