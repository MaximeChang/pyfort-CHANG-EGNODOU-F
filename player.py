import pygame

from animation import AnimateSprite


class Entity(AnimateSprite):

    def __init__(self,name, x, y):
        super().__init__(name)
        self.image = self.get_image(0, 0)
        self.image.set_colorkey(0, 0)
        self.rect = self.image.get_rect()
        self.position = [x, y]

        self.feet = pygame.Rect(0, 0, self.rect.width * 0.5, 12)
        self.old_position = self.position.copy()

    def get(self):
        self.image = self.images["down"]
        self.image.set_colorkey([0, 0, 0])
        return self.image

    def save_location(self): self.old_position = self.position.copy()

    def move_player(self,type):
        self.image=self.image[type]
        self.image.set_colorkey([0, 0, 0])
        if type=="right":
            self.change_animation("right")
            self.position[0]+=self.speed
        elif type=="left":
            self.change_animation("left")
            self.position[0] -= self.speed
        elif type=="up":
            self.change_animation("up")
            self.position[1] -= self.speed
        elif type=="down":
            self.change_animation("down")
            self.position[1] += self.speed

    def update(self):
        self.rect.topleft = self.position
        self.feet.midbottom = self.rect.midbottom

    def move_back(self):
        self.position = self.old_position
        self.update()

    def get_image(self, x, y):
        image = pygame.Surface([32, 32])
        image.blit(self.sprite_sheet, (0, 0), (x, y, 32, 32))
        return image

class Player(Entity):
    def __init__(self):
        super().__init__("player",0,0)

class NPC(Entity):
    def __init__(self,name,nb_points,dialog):
        super().__init__(name,0,0)
        self.dialog=dialog
        self.nb_points=nb_points
        self.points=[]
        self.name=name
        self.current_point=0


    def load_points(self,map):
        for num in range(1,self.nb_points+1):
            point=map.get_object(f"{self.name}_path{num}")
            rect=pygame.Rect(point.x,point.y,point.width,point.height)
            self.points.append(rect)




    def teleport_spawn(self):
        location=self.points[self.current_point]
        self.position[0]= location.x
        self.position[1]= location.y
        self.save_location()

