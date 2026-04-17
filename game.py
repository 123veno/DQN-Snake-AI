import pygame
import random
from collections import namedtuple

pygame.init()
font = pygame.font.Font(None, 25)

Point = namedtuple('Point', 'x, y')

BLOCK_SIZE = 20
SPEED = 100

class SnakeGame:
    def __init__(self, w=400, h=400):
        self.w = w
        self.h = h
        self.display = pygame.display.set_mode((self.w, self.h))
        pygame.display.set_caption('Snake AI')
        self.clock = pygame.time.Clock()
        self.reset()

    def reset(self):
        self.direction = "RIGHT"
        self.head = Point(self.w/2, self.h/2)
        self.snake = [self.head,
                      Point(self.head.x-20, self.head.y),
                      Point(self.head.x-40, self.head.y)]
        self.score = 0
        self.food = None
        self.frame_iteration = 0
        self._place_food()

    def _place_food(self):
        x = random.randint(0, (self.w-20)//20)*20
        y = random.randint(0, (self.h-20)//20)*20
        self.food = Point(x, y)

    def play_step(self, action):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

        self._move(action)
        self.snake.insert(0, self.head)
        self.frame_iteration += 1

        reward = -0.01   # ✅ ADD THIS (small penalty for each step)
        game_over = False

        if self._is_collision() or self.frame_iteration > 200 * len(self.snake):
            reward = -5
            game_over = True
            return reward, game_over, self.score

        if self.head == self.food:
            self.score += 1
            reward = 50
            self._place_food()
        else:
            self.snake.pop()

        self._update_ui()
        self.clock.tick(SPEED)

        return reward, game_over, self.score

    def _is_collision(self, pt=None):
        if pt is None:
            pt = self.head

    # Hits boundary
        if pt.x > self.w - 20 or pt.x < 0 or pt.y > self.h - 20 or pt.y < 0:
            return True

    # Hits itself
        if pt in self.snake[1:]:
            return True

        return False

    def _update_ui(self):
        self.display.fill((0, 0, 0))

        for pt in self.snake:
            pygame.draw.rect(self.display, (0, 255, 0), pygame.Rect(pt.x, pt.y, 20, 20))

        pygame.draw.rect(self.display, (255, 0, 0), pygame.Rect(self.food.x, self.food.y, 20, 20))

        text = font.render("Score: " + str(self.score), True, (255, 255, 255))
        self.display.blit(text, [0, 0])
        pygame.display.flip()

    def _move(self, action):
        directions = ["RIGHT", "DOWN", "LEFT", "UP"]
        idx = directions.index(self.direction)

        if action == [1,0,0]:
            new_dir = directions[idx]
        elif action == [0,1,0]:
            new_dir = directions[(idx+1)%4]
        else:
            new_dir = directions[(idx-1)%4]

        self.direction = new_dir

        x = self.head.x
        y = self.head.y

        if self.direction == "RIGHT":
            x += 20
        elif self.direction == "LEFT":
            x -= 20
        elif self.direction == "DOWN":
            y += 20
        elif self.direction == "UP":
            y -= 20

        self.head = Point(x, y)