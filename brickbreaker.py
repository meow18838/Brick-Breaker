import pygame
import time

pygame.init()
screen = pygame.display.set_mode((500,500))


gameStart = True
running = True
while running:
    if gameStart == True:
        gameEnded = False
        spaceBar = pygame.Rect(200,475,100,15)
        screen.fill((255,200,255))
        circlePos = pygame.Vector2(250,250)
        move = pygame.Vector2(0,1)
        gameStart = False
        gameBlocks = []
        for i in range(9):
            for l in range(3):
                gameBlocks.append(pygame.Rect(i*50+30,l*50+100,40,20))

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running= False
    pressedKeys = pygame.key.get_pressed()
    if pressedKeys[pygame.K_LEFT]:
        if spaceBar.x > 12:
            spaceBar.x -= 3
    if pressedKeys[pygame.K_RIGHT]:
        if spaceBar.x < 388:
            spaceBar.x += 3
    if pressedKeys[pygame.K_SPACE] and gameEnded:
        gameEnded=False
        gameStart=True
        continue
    screen.fill((255,200,255))
    pygame.draw.rect(screen, (150, 150,150), spaceBar, border_radius=5)
    circlePos.y = circlePos.y + move.y
    circlePos.x = circlePos.x + move.x
    isX = max(spaceBar.left, min(circlePos.x, spaceBar.right))
    isY = max(spaceBar.top, min(circlePos.y, spaceBar.bottom))
    if circlePos.distance_to(pygame.Vector2(isX,isY)) < 3:
        if circlePos.x < spaceBar.x + 10:
            move.x = -2
        elif circlePos.x < spaceBar.x+50:
            move.x = -1
        elif circlePos.x > spaceBar.x + 90:
            move.x = +2
        elif circlePos.x > spaceBar.x+50:
            move.x = +1
        move.y = -1
    if circlePos.y < 12:
        move.y = 1
    if circlePos.y > 500:
        gameOver = pygame.Rect(97,197,306,106)
        pygame.draw.rect(screen, (255, 255,255), gameOver, border_radius=10)
        gameOver = pygame.Rect(100,200,300,100)
        pygame.draw.rect(screen, (255, 0,0), gameOver, border_radius=10)
        text = pygame.font.Font(None,40)
        size = text.size("Game Over")
        text = text.render("Game Over", True,(255,255,255))
        screen.blit(text, (250-size[0]/2,230-size[1]/2))
        text = pygame.font.Font(None,25)
        size = text.size("Press Space to Try Again")
        text = text.render("Press Space to Try Again", True,(255,255,255))
        screen.blit(text, (250-size[0]/2,270-size[1]/2))
        gameEnded = True
    if len(gameBlocks) == 0:
        gameOver = pygame.Rect(97,197,306,106)
        pygame.draw.rect(screen, (255, 255,255), gameOver, border_radius=10)
        gameOver = pygame.Rect(100,200,300,100)
        pygame.draw.rect(screen, (0, 255,255), gameOver, border_radius=10)
        text = pygame.font.Font(None,40)
        size = text.size("Congratulations!")
        text = text.render("Congratulations!", True,(255,255,255))
        screen.blit(text, (250-size[0]/2,230-size[1]/2))
        text = pygame.font.Font(None,25)
        size = text.size("Press Space to Try Again")
        text = text.render("Press Space to Try Again", True,(255,255,255))
        screen.blit(text, (250-size[0]/2,270-size[1]/2))
        gameEnded = True
    if circlePos.x < 12 or circlePos.x > 488:
        move.x = -move.x
    isImmuneAgainstEnemies = False
    if not gameEnded:
        for enemy in gameBlocks:
            isX = max(enemy.left, min(circlePos.x, enemy.right))
            isY = max(enemy.top, min(circlePos.y, enemy.bottom))
            if not circlePos.distance_to(pygame.Vector2(isX,isY)) < 3:
                isImmuneAgainstEnemies = False
            if circlePos.distance_to(pygame.Vector2(isX,isY)) < 3 and not isImmuneAgainstEnemies:
                if enemy.left in [circlePos.x-2,circlePos.x-1,circlePos.x,circlePos.x+1,circlePos.x+2]: move.x = -move.x
                elif enemy.right in [circlePos.x-2,circlePos.x-1,circlePos.x,circlePos.x+1,circlePos.x+2]: move.x = -move.x
                elif enemy.top in [circlePos.y-2,circlePos.y-1,circlePos.y,circlePos.y+1,circlePos.y+2]: move.y = -move.y
                elif enemy.bottom in [circlePos.y-2,circlePos.y-1,circlePos.y,circlePos.y+1,circlePos.y+2]: move.y = -move.y
                isImmuneAgainstEnemies = True
                gameBlocks.remove(enemy)
        for enemy in gameBlocks:
            pygame.draw.rect(screen, (255,100,100),enemy,border_radius=5)
    pygame.draw.circle(screen, (50, 0, 50), (circlePos.x, circlePos.y),5)
    pygame.display.flip()
    pygame.time.Clock().tick(180)

pygame.display.flip()
pygame.quit()
