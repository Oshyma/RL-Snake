import random
import numpy as np
from dataclasses import dataclass, field
from typing import List

# Sample dataclass
@dataclass
class Sample: 
    state: np.ndarray
    nextState: np.ndarray
    action: int = 0
    reward: int = 0 
    done: bool = False

# ReplayBuffer Class
class ReplayBuffer:
    def __init__(self, capacity: int = 10000):
        self.samples: List[Sample] = []
        self.capacity = capacity

    def __len__(self):
        return len(self.samples)

    def add(self, state: np.ndarray, next_state: np.ndarray, action: int, reward: int, done: bool):
        # Create a new Sample instance
        sample = Sample(state, next_state, action, reward, done)
        
        # Implement capacity limit (FIFO)
        if len(self.samples) >= self.capacity:
            self.samples.pop(0) 
            
        self.samples.append(sample)

    def sample(self, batch_size: int) -> List[Sample]:
        # Ensure we don't sample more than available
        batch_size = min(batch_size, len(self.samples))
        return random.sample(self.samples, batch_size)

