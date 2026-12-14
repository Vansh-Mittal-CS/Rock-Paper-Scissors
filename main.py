import pygame
import random
pygame.init()
sc=pygame.display.set_mode((1550,800))
pygame.display.set_caption("RPS Ultimate")
nbg=pygame.image.load("Assets/nbg.png")
dt=pygame.image.load("Assets/dt.png")
lt=pygame.image.load("Assets/lt.png")
wt=pygame.image.load("Assets/wt.png")
r=pygame.image.load("Assets/r.png")
s=pygame.image.load("Assets/s.png")
p=pygame.image.load("Assets/p.png")
nbg=pygame.transform.scale(nbg,(1550,800))
dt=pygame.transform.scale(dt,(250,98))
lt=pygame.transform.scale(lt,(335,95))
wt=pygame.transform.scale(wt,(335,100))
rp=pygame.transform.scale(r,(198,143))
pp=pygame.transform.scale(p,(198,143))
sp=pygame.transform.scale(s,(198,143))
rr=pygame.Rect(329,354,262,191)
pr=pygame.Rect(617,354,265,191)
sr=pygame.Rect(913,354,265,191)
quit_rect=pygame.Rect(1264,0,286,92)
chos=["r","p","s"]
plc=""
comc=""
running=True
wc=0
lc=0
dc=0
tgc=0
f=pygame.font.SysFont("Arial",60)
while running:
    sc.blit(nbg,(0,0))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.MOUSEBUTTONDOWN and event.button==1:
            if rr.collidepoint(event.pos):
                plc="r"
            elif pr.collidepoint(event.pos):
                plc="p"
            elif sr.collidepoint(event.pos):
                plc="s"
            elif quit_rect.collidepoint(event.pos):
                running=False
                continue
            else:
                continue
            comc=random.choice(chos)
            if comc==plc:
                dc+=1
            elif (comc=="r" and plc=="p") or (comc=="p" and plc=="s") or (comc=="s" and plc=="r"):
                wc+=1
            else:
                lc+=1
    if plc=="r":
        sc.blit(rp,(346,598))
    elif plc=="p":
        sc.blit(pp,(346,598))
    elif plc=="s":
        sc.blit(sp,(346,598))
    if comc=="r":
        sc.blit(rp,(984,595))
    elif comc=="p":
        sc.blit(pp,(984,595))
    elif comc=="s":
        sc.blit(sp,(984,595))
    if plc!="":
        if comc==plc:
            sc.blit(dt,(650,640))
        elif (comc=="r" and plc=="p") or (comc=="p" and plc=="s") or (comc=="s" and plc=="r"):
            sc.blit(wt,(583,640))
        else:
            sc.blit(lt,(583,640))
    tw=f.render(str(wc),True,(255,255,255))
    tl=f.render(str(lc),True,(255,255,255))
    td=f.render(str(dc),True,(255,255,255))
    tgc=wc+lc+dc
    ttgc=f.render(str(tgc),True,(255,255,255))
    sc.blit(ttgc,(480,202))
    sc.blit(tw,(680,202))
    sc.blit(tl,(880,202))
    sc.blit(td,(1100,202))
    pygame.display.update()
pygame.quit()