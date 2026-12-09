
import pygame
from pygame.locals import *

pygame.init()

SCREEN_WIDHT,SCREEN_HEIHGT=300,300
screen=pygame.display.set_mode((SCREEN_WIDHT,SCREEN_HEIHGT))
pygame.display.set_caption('Jogo do Galo')
LINE_WIDHT=6
markers=[]
clicked=False
pos=[]
player=1
winner=False
game_over=False

GREEN=(0,255,0)
RED=(255,0,0)
BLUE=(0,0,255)
win_font=pygame.font.SysFont(None,35)
FONT=pygame.font.SysFont(None,40)
again_rect=Rect(SCREEN_WIDHT//2-80,SCREEN_HEIHGT//2+80,160,50)
def draw_grid():
    BG=(255,255,200)
    grid=(50,50,50)
    screen.fill(BG)
    for x in range(1,3):
        pygame.draw.line(screen,grid,(0,x*100),(SCREEN_WIDHT,x*100),LINE_WIDHT)
        pygame.draw.line(screen,grid,(x*100,0),(x*100,SCREEN_HEIHGT),LINE_WIDHT)

for x in range(3):
    row=[0]*3
    markers.append(row)

def draw_markers():
    x_pos=0
    for x in markers:
        y_pos=0
        for y in x:
            if y ==1:
                pygame.draw.line(screen,GREEN,(x_pos*100+15,y_pos*100+15), (x_pos*100+85,y_pos*100+85),LINE_WIDHT)
                pygame.draw.line(screen,GREEN,(x_pos*100+15,y_pos*100+85), (x_pos*100+85,y_pos*100+15),LINE_WIDHT)
            if y==-1:
                pygame.draw.circle(screen,RED,(x_pos*100+50,y_pos*100+50),38,LINE_WIDHT) 
            y_pos+=1
        x_pos+=1        
def check_win():
    global winner
    global game_over
    y_pos=0
    for x in markers:
        if sum(x)==3:
            winner=1
            game_over=True
        if sum(x)==-3:
            winner=2
            game_over=True
        if markers[0][y_pos]+markers[1][y_pos]+markers[2][y_pos]==3:
            winner=1
            game_over=True 
        if markers[0][y_pos]+markers[1][y_pos]+markers[2][y_pos]==-3:
            winner=2
            game_over=True  
        y_pos+=1
    if markers[0][0]+markers[1][1]+markers[2][2]==3 or markers[2][0]+markers[1][1]+markers[0][2]==3:
        winner=1
        game_over=True   
    if markers[0][0]+markers[1][1]+markers[2][2]==-3 or markers[2][0]+markers[1][1]+markers[0][2]==-3 :
        winner=2
        game_over=True
    if game_over == False:
        vagas = 0
        for row in markers:
            vagas += row.count(0)
        if vagas == 0:
            winner = 0  # 0 indica Empate
            game_over = True

def draw_winner(winner):
    if not winner==0:
        win_text='Jogador '+str(winner)+' ganha'
        win_img=win_font.render(win_text,True,BLUE) 
        pygame.draw.rect(screen,GREEN,(SCREEN_WIDHT//2-100,SCREEN_HEIHGT//2-50,200,50))
        screen.blit(win_img,(SCREEN_WIDHT//2-100,SCREEN_HEIHGT//2-40))     
    else:
        win_text='Empate' 
        win_img=win_font.render(win_text,True,BLUE) 
        pygame.draw.rect(screen,GREEN,(SCREEN_WIDHT//2-100,SCREEN_HEIHGT//2-50,200,50))
        screen.blit(win_img,(SCREEN_WIDHT//2-50,SCREEN_HEIHGT//2-40)) 
    
    again_text='Recomeçar'  
    again_img=FONT.render(again_text,True,BLUE)
    pygame.draw.rect(screen,GREEN,again_rect)      
    screen.blit(again_img,(SCREEN_WIDHT//2-75,SCREEN_HEIHGT//2+90))                                                                  
run=True
while run:
    draw_grid()
    draw_markers()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run=False
        if game_over==False:
            if event.type==pygame.MOUSEBUTTONDOWN and clicked==False:
                clicked=True
            if pygame.MOUSEBUTTONUP and clicked==True:
                clicked=False
                pos=pygame.mouse.get_pos() 
                cell_x=pos[0]
                cell_y=pos[1]  
                if markers[cell_x//100][cell_y//100]==0:
                    markers[cell_x//100][cell_y//100]=player
                    player*=-1
                    check_win()

    if game_over==True:
        draw_winner(winner)
        if event.type==pygame.MOUSEBUTTONDOWN and clicked==False:
            clicked=True
        if event.type==pygame.MOUSEBUTTONUP and clicked==True:
            clicked=False
            pos=pygame.mouse.get_pos()
            if again_rect.collidepoint(pos):
                markers=[]
                pos=[]
                player=1
                winner=False
                game_over=False
                for x in range(3):
                    row=[0]*3
                    markers.append(row)
    
    pygame.display.update()        
pygame.quit()
