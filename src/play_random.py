import env.snake_env as snake_env
import random

class RandomAgent:
    def __init__(self, env):
        self.env = env

    def get_action(self):
        return random.randint(0, 3)  # Random action from 0 to 3
    
    def play(self, num_episodes=10):
        for episode in range(num_episodes):
            state = self.env.reset()
            done = False
            total_reward = 0
            
            while not done:
                action = self.get_action()
                next_state, reward, done, info = self.env.step(action)
                total_reward += reward
                state = next_state
                print(f"Episode {episode + 1}, Step: {self.env.score}, Action: {action}, Reward: {reward}, Done: {done}")
            
            print(f"Episode {episode + 1}: Total Reward: {total_reward}")

if __name__ == "__main__":
    env = snake_env.SnakeEnv(grid_size=10)
    agent = RandomAgent(env)
    print("Running 5 random episodes...")
    agent.play(num_episodes=5)
