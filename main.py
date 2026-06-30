from cognition.decision_engine import DecisionNet
import torch

brain = DecisionNet()

state_vector = torch.randn(1,10)
decision = brain(state_vector)

print("Decision probabilities:", decision)