"""
Starting Template
"""
import arcade
import random
from game_state import EtatJeu
from attack_animation import TypeAttaque

WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720
WINDOW_TITLE = "Roche, papier, ciseaux"


class GameView(arcade.View):
    def __init__(self):
        super().__init__()
        self.background_color = arcade.color.BYZANTIUM

        # Les sprites
        self.roche = arcade.Sprite("assets/srock.png")
        self.roche.position = (500, 200)
        self.liste_roche = arcade.SpriteList()
        self.liste_roche.append(self.roche)

        self.papier = arcade.Sprite("assets/spaper.png")
        self.papier.position = (800, 200)
        self.liste_papier = arcade.SpriteList()
        self.liste_papier.append(self.papier)

        self.ciseaux = arcade.Sprite("assets/scissors.png")
        self.ciseaux.position = (200, 200)
        self.liste_ciseaux = arcade.SpriteList()
        self.liste_ciseaux.append(self.ciseaux)

        self.ordi_sprite = arcade.Sprite("assets/compy.png")
        self.joueur_sprite = arcade.Sprite("assets/faceBeard.png")
        self.ordi_sprite.position = (1000, 400)
        self.joueur_sprite.position = (200, 400)

        self.liste_ordi = arcade.SpriteList()
        self.liste_ordi.append(self.ordi_sprite)
        self.liste_joueur = arcade.SpriteList()
        self.liste_joueur.append(self.joueur_sprite)

        # Les variables
        self.mon_score = 0
        self.ordi_score = 0
        self.etat_jeu = EtatJeu.NON_COMMENCE
        self.texte_ecran = "Appuyez sur ESPACE pour commencer"
        self.texte_ordi = ""

        # Utilisation d'un dictionnaire ici
        self.dictionnaire_attaques = {
            TypeAttaque.ROCHE: False,
            TypeAttaque.PAPIER: False,
            TypeAttaque.CISEAUX: False
        }

        # Le flag pour savoir si j'ai cliqué
        self.flag_attaque = False

        self.choix_ordi = None

    def on_draw(self):

        self.clear()

        self.liste_roche.draw()
        self.liste_papier.draw()
        self.liste_ciseaux.draw()
        self.liste_ordi.draw()
        self.liste_joueur.draw()

        # Dessiner le score
        arcade.draw_text(f"Mon score: {self.mon_score}", 100, 100, arcade.color.WHITE, 18)
        arcade.draw_text(f"Score de l'ordi: {self.ordi_score}", 900, 100, arcade.color.WHITE, 18)

        # Dessiner le texte au milieu
        arcade.draw_text(self.texte_ecran, 350, 450, arcade.color.WHITE, 24)
        arcade.draw_text(self.texte_ordi, 350, 350, arcade.color.YELLOW, 20)

    def on_key_press(self, key, modifiers):

        if key == arcade.key.SPACE:
            if self.etat_jeu == EtatJeu.NON_COMMENCE:
                self.etat_jeu = EtatJeu.TOUR_ACTIF
                self.texte_ecran = "Cliquez sur une image!"
                self.texte_ordi = ""

            if self.etat_jeu == EtatJeu.TOUR_TERMINE:
                self.etat_jeu = EtatJeu.TOUR_ACTIF
                self.texte_ecran = "Cliquez sur une image!"
                self.texte_ordi = ""
                # Reset le flag et le dictionnaire sinon ca bug
                self.flag_attaque = False
                self.dictionnaire_attaques[TypeAttaque.ROCHE] = False
                self.dictionnaire_attaques[TypeAttaque.PAPIER] = False
                self.dictionnaire_attaques[TypeAttaque.CISEAUX] = False

            if self.etat_jeu == EtatJeu.PARTIE_TERMINEE:
                self.etat_jeu = EtatJeu.TOUR_ACTIF
                self.mon_score = 0
                self.ordi_score = 0
                self.texte_ecran = "Cliquez sur une image!"
                self.texte_ordi = ""
                # Reset encore
                self.flag_attaque = False
                self.dictionnaire_attaques[TypeAttaque.ROCHE] = False
                self.dictionnaire_attaques[TypeAttaque.PAPIER] = False
                self.dictionnaire_attaques[TypeAttaque.CISEAUX] = False

    def on_mouse_press(self, x, y, button, modifiers):

        if self.etat_jeu == EtatJeu.TOUR_ACTIF and button == arcade.MOUSE_BUTTON_LEFT:
            # Changer le dictionnaire et le flag
            if self.roche.collides_with_point((x, y)):
                self.dictionnaire_attaques[TypeAttaque.ROCHE] = True
                self.flag_attaque = True
            if self.papier.collides_with_point((x, y)):
                self.dictionnaire_attaques[TypeAttaque.PAPIER] = True
                self.flag_attaque = True
            if self.ciseaux.collides_with_point((x, y)):
                self.dictionnaire_attaques[TypeAttaque.CISEAUX] = True
                self.flag_attaque = True

    def on_update(self, delta_time):


        if self.etat_jeu == EtatJeu.TOUR_ACTIF and self.flag_attaque == True:

            # L'ordi choisit
            self.choix_ordi = random.choice([TypeAttaque.ROCHE, TypeAttaque.PAPIER, TypeAttaque.CISEAUX])


            mon_choix = None
            if self.dictionnaire_attaques[TypeAttaque.ROCHE]:
                mon_choix = TypeAttaque.ROCHE
            if self.dictionnaire_attaques[TypeAttaque.PAPIER]:
                mon_choix = TypeAttaque.PAPIER
            if self.dictionnaire_attaques[TypeAttaque.CISEAUX]:
                mon_choix = TypeAttaque.CISEAUX

            # Annoncer qui gagne la ronde
            if mon_choix == self.choix_ordi:
                self.texte_ecran = "Égalité! Appuyez sur ESPACE."
            elif mon_choix == TypeAttaque.ROCHE and self.choix_ordi == TypeAttaque.CISEAUX:
                self.texte_ecran = "Je gagne la ronde! ESPACE pour continuer."
                self.mon_score += 1
            elif mon_choix == TypeAttaque.PAPIER and self.choix_ordi == TypeAttaque.ROCHE:
                self.texte_ecran = "Je gagne la ronde! ESPACE pour continuer."
                self.mon_score += 1
            elif mon_choix == TypeAttaque.CISEAUX and self.choix_ordi == TypeAttaque.PAPIER:
                self.texte_ecran = "Je gagne la ronde! ESPACE pour continuer."
                self.mon_score += 1
            else:
                self.texte_ecran = "L'ordi gagne la ronde... ESPACE pour continuer."
                self.ordi_score += 1

            # Afficher le choix de l'ordi
            self.texte_ordi = f"L'ordi a fait: {self.choix_ordi.name}"

            # Changer l'état
            self.etat_jeu = EtatJeu.TOUR_TERMINE

            # Vérifier si quelqu'un a 3 points
            if self.mon_score == 3:
                self.etat_jeu = EtatJeu.PARTIE_TERMINEE
                self.texte_ecran = "J'AI GAGNÉ LA PARTIE! ESPACE pour rejouer."
            if self.ordi_score == 3:
                self.etat_jeu = EtatJeu.PARTIE_TERMINEE
                self.texte_ecran = "L'ORDI A GAGNÉ... ESPACE pour rejouer."


def main():
    window = arcade.Window(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE)
    game = GameView()
    window.show_view(game)
    arcade.run()


if __name__ == "__main__":
    main()