import torch 
import torch.nn as nn

class TicTacToeNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.layers = nn.Sequential(
                nn.Linear(9, 32),
                nn.ReLU(),
                nn.Linear(32, 9)
                )
    def forward(self,x):
        return self.layers(x)

model = TicTacToeNet()

def encode(board):
    mapping = {"X":1.0, "O": -1.0, "":0.0}
    return torch.tensor([mapping[v] for v in board])

def evaluate_moves(board):
    with torch.no_grad():
        x = encode(board)
        scores = model(x)
    return scores 

