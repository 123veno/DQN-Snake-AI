from agent import Agent
from game import SnakeGame

def play_trained():
    agent = Agent()
    game = SnakeGame()

    agent.epsilon = 0   # no exploration

    while True:
        state = agent.get_state(game)
        final_move = agent.get_action(state)

        reward, done, score = game.play_step(final_move)

        if done:
            print("Score:", score)
            game.reset()

if __name__ == '__main__':
    play_trained()