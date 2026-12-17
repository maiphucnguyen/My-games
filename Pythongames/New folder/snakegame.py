import pygame
import sys
import random
import time

pygame.init()
clock = pygame.time.Clock()

width = 800
height = 600

bg_img = pygame.image.load("images/images.png")
bg_img = pygame.transform.scale(bg_img, (width,height))
death_screen = pygame.image.load("images/Deathscreen.png")
death_screen = pygame.transform.scale(death_screen, (width,height))
menu_screen = pygame.image.load("images/MainMenu.png")
menu_screen = pygame.transform.scale(menu_screen,(width,height))
screen = pygame.display.set_mode((width, height))
eat_counter = 0

start_button = pygame.image.load("images/Startbutton.png")
start_button = pygame.transform.scale(start_button, (400, 125))
start_button_rect = start_button.get_rect(topleft=(200,300))
return_menu = pygame.image.load("images/Menubutton.png")
return_menu = pygame.transform.scale(return_menu, (300, 100))
return_menu_rect = return_menu.get_rect(topleft=(250,400))


class Apple:
    def __init__(self):
        self.apple = pygame.image.load('images/fruit.png')
        self.apple = pygame.transform.scale(self.apple,(100,100))
        self.x = random.randint(2,13) * 50
        self.y = random.randint(2,9) * 50

    def draw(self):
        screen.blit(self.apple, (self.x, self.y))

    def randomlocation(self, snake, bomb=None):
        while True:
            self.x = random.randint(0,15) * 50
            self.y = random.randint(0,11) * 50

            if [self.x, self.y] in [[part[0], part[1]] for part in snake.snake]:
                continue

            if bomb and self.x == bomb.x and self.y == bomb.y:
                continue

            break

class Bomb:
    def __init__(self):
        self.bomb = pygame.image.load('images/bomb.png')
        self.bomb = pygame.transform.scale(self.bomb,(100,100))
        self.x = random.randint(0,15) * 50
        self.y = random.randint(0,11) * 50

    def draw(self):
        screen.blit(self.bomb, (self.x,self.y))

    def randomlocation(self, snake, apple=None):
        while True:
            self.x = random.randint(0,15) * 50
            self.y = random.randint(0,11) * 50

            if [self.x, self.y] in [[part[0], part[1]] for part in snake.snake]:
                continue

            if apple and self.x == apple.x and self.y == apple.y:
                continue

            break

class Snake:
    def __init__(self):
        self.head_original = pygame.image.load('images/Snakehead.png')
        self.head_snake = pygame.transform.scale(self.head_original, (50, 50))
        self.head_original = pygame.transform.scale(self.head_original, (50, 50))
        self.x = 400
        self.y = 300
        self.body_original = pygame.image.load('images/Snakebody.png')
        self.snake_body = pygame.transform.scale(self.body_original, (50, 50))
        self.body_original = pygame.transform.scale(self.body_original, (50, 50))
        self.body_corner_original = pygame.image.load('images/Snakecorner.png')
        self.body_corner_original = pygame.transform.scale(
            self.body_corner_original, (50, 50)
        )
        self.tail_original = pygame.image.load('images/Snaketail.png')
        self.snaketail = pygame.transform.scale(self.tail_original, (50, 50))
        self.tail_original = pygame.transform.scale(self.tail_original, (50, 50))
        self.snake = [
            [self.x, self.y, "up"],
            [self.x, self.y + 50, "up"],
            [self.x, self.y + 100, "up"]
        ]
        self.d = "up"
        self.tail = self.snake[-1][:]

    def draw(self):
        angles = {
            "up": 0,
            "right": -90,
            "down": 180,
            "left": 90
        }

        def direction_to_neighbor(x, y, neighbor):
            dx = neighbor[0] - x
            dy = neighbor[1] - y
            if dx > 0:
                return "right"
            if dx < 0:
                return "left"
            if dy > 0:
                return "down"
            return "up"

        for i in range(len(self.snake)):
            x, y, direction = self.snake[i]

            if i == 0:
                image = pygame.transform.rotate(
                    self.head_original, angles[direction]
                )
                screen.blit(image, (x, y))

            elif i == len(self.snake) - 1:
                previous = self.snake[i-1]
                dx = previous[0] - x
                dy = previous[1] - y
                if dx > 0:
                    taildirection = "right"
                elif dx < 0:
                    taildirection = "left"
                elif dy > 0:
                    taildirection = "down"
                else:
                    taildirection = "up"
                image = pygame.transform.rotate(
                    self.tail_original, angles[taildirection]
                )
                screen.blit(image, (x, y))

            else:
                previous_direction = direction_to_neighbor(
                    x, y, self.snake[i - 1]
                )
                next_direction = direction_to_neighbor(
                    x, y, self.snake[i + 1]
                )

                if ((previous_direction == "up" and next_direction == "right")
                        or (previous_direction == "right" and next_direction == "up")):
                    corner_angle = 0
                elif ((previous_direction == "right" and next_direction == "down")
                        or (previous_direction == "down" and next_direction == "right")):
                    corner_angle = -90
                elif ((previous_direction == "down" and next_direction == "left")
                        or (previous_direction == "left" and next_direction == "down")):
                    corner_angle = 180
                elif ((previous_direction == "left" and next_direction == "up")
                        or (previous_direction == "up" and next_direction == "left")):
                    corner_angle = 90
                else:
                    corner_angle = None

                if corner_angle is not None:
                    image = pygame.transform.rotate(self.body_corner_original, corner_angle)
                else:
                    image = pygame.transform.rotate(
                        self.body_original, angles[direction]
                    )
                screen.blit(image, (x, y))

    def move(self, direction):
        opposite = {
            "up": "down",
            "down": "up",
            "left": "right",
            "right": "left"
        }

        if direction == opposite[self.d]:
            return

        self.tail = self.snake[-1][:]

        for i in range(len(self.snake) - 1, 0, -1):
            self.snake[i][0] = self.snake[i - 1][0]
            self.snake[i][1] = self.snake[i - 1][1]
            self.snake[i][2] = self.snake[i - 1][2]

        self.d = direction

        if direction == "up":
            self.y -= 50
        elif direction == "down":
            self.y += 50
        elif direction == "left":
            self.x -= 50
        elif direction == "right":
            self.x += 50

        self.snake[0] = [self.x, self.y, direction]

    def addpart(self):
        self.snake.append(self.tail[:])

def Eat(ax, ay, bx, by, snake):
    global eat_counter

    if ax == snake.x and ay == snake.y:
        apple.randomlocation(snake, bomb)
        eat_counter += 1
        snake.addpart()

    for i in range(len(snake.snake)):
        sx = snake.snake[i][0]
        sy = snake.snake[i][1]
        if sx == bx and sy == by:
            return True

    if eat_counter == 3:
        bomb.randomlocation(snake, apple)
        eat_counter = 0
def checkDie(sx,sy):
    if sx < 0 or sx >= width or sy < 0 or sy >= height:
        return True
    else:
        return False
snake = Snake()
apple = Apple()
bomb = Bomb()

apple.randomlocation(snake, bomb)
bomb.randomlocation(snake, apple)
dir = 'up'
time_delay = 0.2
startTime = time.time()
gameOver = False
gameStart = False
while True:
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                if dir != 'down':
                    dir = 'up'
            if event.key == pygame.K_DOWN:
                if dir != 'up':
                    dir = 'down'
            if event.key == pygame.K_LEFT:
                if dir != 'right':
                    dir = 'left'
            if event.key == pygame.K_RIGHT:
                if dir != 'left':
                    dir = 'right'
            if event.key == pygame.K_SPACE and gameOver == True:
                snake = Snake()
                apple = Apple()
                bomb = Bomb()

                apple.randomlocation(snake, bomb)
                bomb.randomlocation(snake, apple)
                dir = 'up'
                time_delay = 0.2
                startTime = time.time()
                gameOver = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if start_button_rect.collidepoint(event.pos) and gameStart == False:
                gameStart = True
                snake = Snake()
                apple = Apple()
                bomb = Bomb()
                
                apple.randomlocation(snake, bomb)
                bomb.randomlocation(snake, apple)
                dir = 'up'
                time_delay = 0.2
                startTime = time.time()
                gameOver = False
            if return_menu_rect.collidepoint(event.pos) and gameOver == True:
                gameStart = False
                gameOver = False
                    
    if gameStart == False:
        screen.blit(bg_img, (0,0))
        screen.blit(menu_screen,(0,0))
        screen.blit(start_button,(200,300))
    elif gameOver == False:
        endTime = time.time()
        if endTime - startTime >= time_delay:
            startTime = time.time() 
            snake.move(dir)
        if Eat(apple.x, apple.y, bomb.x, bomb.y, snake) == True:
            gameOver = True
        if checkDie(snake.x,snake.y):
            gameOver = True
        screen.blit(bg_img, (0,0))
        snake.draw()
        apple.draw()
        bomb.draw()
    elif gameOver == True:
        screen.blit(bg_img, (0,0))
        screen.blit(death_screen, (0,-100))
        screen.blit(return_menu,(250,400))
    pygame.display.update()
    clock.tick(60)