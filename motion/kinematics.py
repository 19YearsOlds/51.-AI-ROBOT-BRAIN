import numpy as np

def forward_kinematics(joint_angles):
    return np.sum(joint_angles)