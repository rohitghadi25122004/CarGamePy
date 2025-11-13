
import pygame as pg
from pygame.locals import *
import random as r
pg.init()
pg.RESIZABLE
w=600
h=800
sz=(w,h)
screen=pg.display.set_mode(sz)
pg.display.set_caption("Bhoom Bhoom Gadi")

gray=(100,100,100)
green=(76,208,56)
red=(200,0,0)
white=(255,255,255)
yellow=(255,232,0)
#game config
gover=False
speed=2
score=0
#coordinates of lanes left,
ll=150
cl=250
rl=350
lanes=[ll,cl,rl]
#marker w marker h
mw=10
mh=50

#road edge
road=(100,0,300,h)
ledge=(95,0,mw,h)
redge=(395,0,mw,h)

#game loop
clock=pg.time.Clock()
fps=120
run=True
#for animating movement of lane marker
lmmy=0


#create players cars
class Vehicle(pg.sprite.Sprite):
    
    def __init__(self, image, x, y):
        pg.sprite.Sprite.__init__(self)
        
        # scale the image down so it's not wider than the lane
        image_scale = 45 / image.get_rect().width
        new_width = image.get_rect().width * image_scale
        new_height = image.get_rect().height * image_scale
        self.image = pg.transform.scale(image, (new_width, new_height))
        
        self.rect = self.image.get_rect()
        self.rect.center = [x, y]
        
class PlayerVehicle(Vehicle):
    
    def __init__(self, x, y):
        image = pg.image.load("D:\Projects\CG GAME\car.png")
        super().__init__(image, x, y)
    #op player cords
px=250
py=400
# sprite groups
pgp = pg.sprite.Group()

# create the player's car
player = PlayerVehicle(px, py)
pgp.add(player)
#load other vehicles 
imgfiles=['pt.png','semi_trailer.png','taxi.png','van.png']
vimgs=[]
for imgf in imgfiles:
    image=pg.image.load(imgf)
    vimgs.append(image)

    #sprite group for other vehicles
vgroup=pg.sprite.Group()

#load the crash image
crash=pg.image.load('crash.png')
crect=crash.get_rect()
while run:
    clock.tick(fps)
    for event in pg.event.get():
        if event.type==QUIT:
            run=False
    #move player car left /right
        if event.type==KEYDOWN:
            if event.key==K_LEFT and player.rect.center[0]>ll:
                player.rect.x-=100
            elif event.key==K_RIGHT and player.rect.center[0]<rl:
                player.rect.x+=100
            #check for side collision
            for vehicle in vgroup:
                if pg.sprite.collide_rect(player,vehicle):
                    gover=True
                #place player car next to other cars
                #determine where to show crash image
                    if event.key==K_LEFT:
                        player.rect.left=vehicle.rect.right
                        crect.center=[player.rect.left,(player.rect.center[1] +vehicle.rect.center[1])/2]
                    elif event.key== K_RIGHT:
                        player.rect.right=vehicle.rect.left
                        crect.center=[player.rect.right,(player.rect.center[1]+ vehicle.rect.center[1])/2]
    #grass
    screen.fill(green)
    
    #road draw
    pg.draw.rect(screen,gray,road)
    #draw edge right and left
    pg.draw.rect(screen,yellow,ledge)
    pg.draw.rect(screen,yellow,redge)
    #draw the lane markers
    lmmy+=speed*2
    if lmmy >=mh*2:
        lmmy=0
    for y in range(mh*-2,h,mh*2):
        pg.draw.rect(screen,white,(ll+45,y+lmmy,mw,mh))
        pg.draw.rect(screen,white,(cl+45,y+lmmy,mw,mh))
        #draw car
    pgp.draw(screen) 
    #add atmost 2 vehicle 
    if len(vgroup)<2:
        #enough gaps
        addcar=True
        for v in vgroup:
            if v.rect.top<v.rect.height*1.5:
                addcar=False
        if addcar:
            #select random lane
            lane=r.choice(lanes)
            #select random car img
            image=r.choice(vimgs)
            carx=Vehicle(image,lane,h/-2)
            vgroup.add(carx)
        #make vcars moves
    for car in vgroup:
        car.rect.y+=speed
        #remove car when it leave
        if car.rect.top>=h:
            car.kill()
            #add score
            score+=2
            #speed up game after 5vehicles
            if score>0 and score %5==0:
                speed+=1
      
    #draw vehicles
    vgroup.draw(screen)
    #display scores
    font=pg.font.Font(pg.font.get_default_font(),16)
    text=font.render("Score: "+str(score),True,white)
    trect=text.get_rect()
    trect.center=(50,450)
    screen.blit(text,trect)
    #check if head on crash
    if pg.sprite.spritecollide(player,vgroup,True):
        gover=True 
        crect.center=[player.rect.center[0],player.rect.top]
        #disp gover
    if gover:
        screen.blit(crash,crect)
        pg.draw.rect(screen,red,(0,50,w,100))
        font=pg.font.Font(pg.font.get_default_font(),16)
        text=font.render("Game Over -> Enter Yes/No",True,white)
        trect=text.get_rect()
        trect.center=(w/2,100)
        screen.blit(text,trect)
    #display high scores
        font=pg.font.Font(pg.font.get_default_font(),16)
        text1=font.render("High Score: "+str(score),True,white)
        trect1=text1.get_rect()
        trect1.center=(500,250)
        screen.blit(text1,trect1) 
    pg.display.update()
    #check player input
    while gover:
        clock.tick(fps)
        for event in pg.event.get():
            if event.type==QUIT:

                gover=False
                run=False
            #get p input
            if event.type==KEYDOWN:
                if event.key==K_y:
                    #reset game
                    gover=False
                    speed=2
                    score=0
                    vgroup.empty()
                    player.rect.center=[px,py]
                elif event.key==K_n:
                    gover=False
                    run=False
pg.quit()