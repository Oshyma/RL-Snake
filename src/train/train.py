import numpy as np

class Trainer:
    def __init__(self, q_network, gamma=0.99):
        """
        Initialize the Trainer.
        
        Args:
            q_network: instance of QNetwork
            gamma: discount factor
        """
        self.q_network = q_network
        self.gamma = gamma

    def compute_targets(self, batch):
        """
        Compute Q-targets for a batch of samples using Bellman equation.
        
        Args:
            batch: list of Sample objects
            
        Returns:
            np.array of shape (batch_size,) with Q-targets
        """
        batch_size = len(batch)
        targets = np.zeros(batch_size)
        
        for i, sample in enumerate(batch):
            if sample.done:
                targets[i] = sample.reward
            else:
                # Get Q-values for next state
                next_q_values = self.q_network.forward(np.atleast_2d(sample.nextState))
                next_max = np.max(next_q_values)
                targets[i] = sample.reward + self.gamma * next_max
        
        return targets

    def compute_loss(self, batch):
        """
        Compute loss and gradients for a batch.
        
        Args:
            batch: list of Sample objects
            
        Returns:
            loss, dW1, db1, dW2, db2
        """
        batch_size = len(batch)
        
        # Extract batch data
        states = np.array([sample.state for sample in batch])
        actions = np.array([sample.action for sample in batch], dtype=np.int32)
        next_states = np.array([sample.nextState for sample in batch])
        rewards = np.array([sample.reward for sample in batch], dtype=np.float32)
        dones = np.array([sample.done for sample in batch], dtype=np.float32)
        
        # Get Q-values for current states
        q_values = self.q_network.forward(states)
        
        # Compute Q-values for next states
        q_next = self.q_network.forward(next_states)
        
        # Compute targets using Bellman equation
        targets = rewards + self.gamma * np.max(q_next, axis=1) * (1 - dones)
        
        # Create target vector: copy q_values but replace action values with targets
        target_vector = np.copy(q_values)
        target_vector[np.arange(batch_size), actions] = targets
        
        # Compute backward pass (get loss and gradients)
        loss, dW1, db1, dW2, db2 = self.q_network.backward(states, target_vector, q_values)
        
        return loss, dW1, db1, dW2, db2

    def train_step(self, batch, learning_rate):
        """
        Perform one training step: forward, compute loss, backward, update.
        
        Args:
            batch: list of Sample objects
            learning_rate: float
            
        Returns:
            loss: float, the loss for this batch
        """
        # Compute loss and gradients
        loss, dW1, db1, dW2, db2 = self.compute_loss(batch)
        
        # Update network parameters using gradient descent
        self.q_network.update_parameters(dW1, db1, dW2, db2, learning_rate)
        
        return loss
