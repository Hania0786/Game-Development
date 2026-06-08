import pygame
pygame.init()
screenWidth, screenHeight = 500, 500
displaySurface = pygame.display.set_mode((screenWidth, screenHeight))
pygame.display.set_caption("Adding image and background image")
backgroundImage = pygame.transform.scale(pygame.image.load('bg.png').convert(), (screenWidth, screenHeight))
penguinimg = pygame.transform.scale(pygame.image.load('penguin.jpeg').convert_alpha(), (200, 200))
penguinrect = penguinimg.get_rect(center = (screenWidth//2, screenHeight//2-30))
text = pygame.font.Font(None, 36).render('This is a penguin', True, pygame.Color('black'))
textRect = text.get_rect(center = (screenWidth//2, screenHeight//2+110))
def gameloop():
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        displaySurface.blit(backgroundImage, (0,0))
        displaySurface.blit(penguinimg, penguinrect)
        displaySurface.blit(text, textRect)
        pygame.display.flip()
        clock.tick(30)
    pygame.quit()

if __name__ == '__main__':
    gameloop()
