import pygame
import pytmx
import pyscroll

class Game:
    def init(self):
        self.screen = pygame.display.set_mode((1920,1080))
        pygame.display.set_caption("BasiqueGame")

        # Charger la carte clasique
        tmx_data = pytmx.util_pygame.load_pygame("Entrée (Carte 1).tmx")
        map_data = pyscroll.data.TiledMapData(tmx_data)
        map_layer = pyscroll.orthographic.BufferedRenderer(map_data, self.screen.get_size())

        self.group = pyscroll.PyscrollGroup(map_layer=map_layer, default_layer=5)

    def run(self):
        running = True
        while running:
            self.group.draw(self.screen)
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

    pygame.quit()
import pygame

from game import Game

if name=='main':
    pygame.init()
    game=Game()
    game.run()