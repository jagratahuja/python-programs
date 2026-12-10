# Program ID: G402
# Exercise Type: Moving Blocks!
# Project Components:
# - Plan the screen and rectangle
# - Review the movement example
# - Draw and move the rectangle with keyboard controls

# Original code starts below

# ''' Task 1: Setting up the screen! '''
# import pygame
# pygame.init()

# # Set the display window to 500,500
# screen = pygame.display.set_mode([500,500])
# pygame.display.set_caption("Jagrat Ahuja")
# ''''''''''''''''''''''''''''''''''''''''''''''''''
# ''' Task 2: Running it '''
# # Create variables for x,y, height, width and vel
# x=50
# y=50
# height=50
# width=75
# vel=5
# # Create a variable called running
# running=True
# while running:
#    for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False
#         keys=pygame.key.get_pressed()
#         if (keys[pygame.K_LEFT]):
#             x-=vel
#         if (keys[pygame.K_RIGHT]):
#             x+=vel
#         if (keys[pygame.K_UP]):
#             y-=vel
#         if (keys[pygame.K_DOWN]):
#             y+=vel
#         pygame.draw.rect(screen,(255,0,0),(x,y,width,height))
#         pygame.display.update()

# ''''''''''''''''''''''''''''''''''''''''''''''''''   

# ''' Task 3: Finally! ''' 
# # Uncomment the lines of code to draw a rect and update it
        
# '''''''''''''''''''''''''''''''''''''''''''''''''' 
''' Task 1: Setting up the screen! '''
import pygame
pygame.init()

# Set the display window to 500,500
screen = pygame.display.set_mode([500,500])
pygame.display.set_caption("Jagrat Ahuja")

''' Task 2: Running it '''
# Create variables for x,y, height, width and vel
x=50
y=50
height=50
width=75
vel=5
# Create a variable called running
running=True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys=pygame.key.get_pressed()
    if (keys[pygame.K_LEFT]):
        x-=vel
    if (keys[pygame.K_RIGHT]):
        x+=vel
    if (keys[pygame.K_UP]):
        y-=vel
    if (keys[pygame.K_DOWN]):
        y+=vel
    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (255, 0, 0), (x, y, width, height))
    pygame.display.update()


