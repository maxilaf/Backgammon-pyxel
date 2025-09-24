import pyxel


class Jeu:
    
    def __init__(self):
        pyxel.init(140, 140, title="BACKGAMMON")

        pyxel.run(self.update, self.draw)

    def update(self):
        pass

    def draw(self):
        pass



Jeu()
