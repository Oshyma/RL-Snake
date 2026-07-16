import numpy as np

class QNetwork:
    def __init__(self,  input_size, hidden_size, output_size):
        self.input_size = input_size
        self.hidden_size = hidden_size
        self.output_size = output_size
        # Initialize weights and biases for the neural network
        self.W1 = np.random.randn(input_size, hidden_size) * np.sqrt(2 / input_size)
        self.b1 = np.zeros((1,hidden_size))

        self.W2 = np.random.randn(hidden_size, output_size) * np.sqrt(2 / hidden_size)
        self.b2 = np.zeros((1,output_size))


        
    def relu(self, x):
        return np.maximum(0, x)
    
    def relu_derivative(self, x):
        return np.where(x > 0, 1, 0)

    def forward(self, x):
        # Implement the forward pass of the neural network
        # For simplicity, we will use a single hidden layer with ReLU activation
        self.x = np.atleast_2d(x)

        if x.shape[-1] != self.input_size:
            raise ValueError(
                f"Expected input size {self.input_size}, got {x.shape[-1]}"
            )
        
        self.z1 = np.dot(x, self.W1) + self.b1
        self.a1 = self.relu(self.z1)
        self.z2 = np.dot(self.a1, self.W2) + self.b2
        return self.z2
    
    def predict(self, state):
        # Predict Q-values for the given state
        q_values = self.forward(state)

        return (np.argmax(q_values), q_values)  # Return the action with the highest Q-value and the Q-values themselves
    

    def update_parameters(self, dW1, db1, dW2, db2, learning_rate):
        self.W1 -= learning_rate * dW1
        self.b1 -= learning_rate * db1
        self.W2 -= learning_rate * dW2
        self.b2 -= learning_rate * db2


    def save(self, filename):
        # Save the model parameters to a file
        np.savez(filename, W1=self.W1, b1=self.b1, W2=self.W2, b2=self.b2)

    def load(self, filename):
        # Load the model parameters from a file
        data = np.load(filename)
        self.W1 = data['W1']
        self.b1 = data['b1']
        self.W2 = data['W2']
        self.b2 = data['b2']
    
        
