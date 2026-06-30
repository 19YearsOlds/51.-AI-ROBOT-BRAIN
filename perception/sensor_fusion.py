import numpy as np

def fuse(vision_data, imu_data):
    return {
        "visual_features": np.mean(vision_data),
        "orientation": imu_data["rotation"]
    }