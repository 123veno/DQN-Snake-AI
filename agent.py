import torch
import random
import numpy as np
from collections import deque
from game import SnakeGame
from model import Linear_QNet, QTrainer
from plot import plot

MAX_MEMORY = 100000
BATCH_SIZE = 1000
LR = 0.001

scores = []
mean_scores = []
total_score = 0

best_score = 0

class Agent:
    def __init__(self):
        self.n_games = 0
        self.epsilon = 0
        self.gamma = 0.9
        self.memory = deque(maxlen=MAX_MEMORY)
        self.model = Linear_QNet(11, 128, 3)
        # self.model = Linear_QNet(8, 128, 3)
        self.trainer = QTrainer(self.model, lr=LR, gamma=self.gamma)

    def get_state(self, game):
        head = game.head

        from game import Point   # make sure this import is at top

        point_l = Point(head.x - 20, head.y)
        point_r = Point(head.x + 20, head.y)
        point_u = Point(head.x, head.y - 20)
        point_d = Point(head.x, head.y + 20)

        dir_l = game.direction == "LEFT"
        dir_r = game.direction == "RIGHT"
        dir_u = game.direction == "UP"
        dir_d = game.direction == "DOWN"

        state = [
            (dir_r and game._is_collision(point_r)) or
            (dir_l and game._is_collision(point_l)) or
            (dir_u and game._is_collision(point_u)) or
            (dir_d and game._is_collision(point_d)),

            (dir_u and game._is_collision(point_r)) or
            (dir_d and game._is_collision(point_l)) or
            (dir_l and game._is_collision(point_u)) or
            (dir_r and game._is_collision(point_d)),

            (dir_d and game._is_collision(point_r)) or
            (dir_u and game._is_collision(point_l)) or
            (dir_r and game._is_collision(point_u)) or
            (dir_l and game._is_collision(point_d)),

            dir_l,
            dir_r,
            dir_u,
            dir_d,

            game.food.x < head.x,
            game.food.x > head.x,
            game.food.y < head.y,
            game.food.y > head.y
        ]

        return np.array(state, dtype=int)

    def remember(self, state, action, reward, next_state, done):
        self.memory.append((state, action, reward, next_state, done))

    def train_long_memory(self):
        if len(self.memory) > BATCH_SIZE:
            mini_sample = random.sample(self.memory, BATCH_SIZE)
        else:
            mini_sample = self.memory

        states, actions, rewards, next_states, dones = zip(*mini_sample)
        self.trainer.train_step(states, actions, rewards, next_states, dones)

    # def get_action(self, state):
    #     # self.epsilon = max(10, 80 - self.n_games)
    #     self.epsilon = max(100, 300 - self.n_games)
    #     # self.epsilon = 80 - self.n_games
    #     final_move = [0,0,0]

    #     if random.randint(0,200) < self.epsilon:
    #         move = random.randint(0,2)
    #     else:
    #         state0 = torch.tensor(state, dtype=torch.float)
    #         prediction = self.model(state0)
    #         move = torch.argmax(prediction).item()

    #     final_move[move] = 1
    #     return final_move
    def get_action(self, state):
         final_move = [0, 0, 0]
         self.epsilon = max(0.01, 1.0 - self.n_games / 500)

         epsilon = self.epsilon

         if np.random.rand() < epsilon:
             move = np.random.randint(0, 3)
         else:
             state0 = torch.tensor(state, dtype=torch.float)
             prediction = self.model(state0)
             move = torch.argmax(prediction).item()
         final_move[move] = 1
         return final_move
        
        

def train():
    scores = []
    mean_scores = []
    total_score = 0   # ✅ ADD THIS
    best_score = 0    # ✅ ALSO ADD THIS (important)
    agent = Agent()
    game = SnakeGame()

    while agent.n_games < 1500:
        state_old = agent.get_state(game)
        final_move = agent.get_action(state_old)

        reward, done, score = game.play_step(final_move)
        state_new = agent.get_state(game)

        agent.trainer.train_step(state_old, final_move, reward, state_new, done)
        agent.remember(state_old, final_move, reward, state_new, done)

        if done:
            game.reset()
            agent.n_games += 1
            agent.train_long_memory()

            scores.append(score)
            total_score += score
        

        #mean_score = total_score / agent.n_games
        

            mean_score = total_score / agent.n_games
            mean_scores.append(mean_score)

    # 🔥 ADD THIS LINE HERE
            if done and agent.n_games % 10 == 0:
                plot(scores, mean_scores)

            print('Game', agent.n_games, 'Score', score, 'Mean Score', mean_score)

            if score > best_score:
                best_score = score
                print("New Best Score:", best_score)
            


if __name__ == '__main__':
    train()
    import matplotlib.pyplot as plt
    plt.show()