def estimate_pose(prev_pose, motion, dt):
    x = prev_pose["x"] + motion["vx"] * dt
    y = prev_pose["y"] + motion["vy"] * dt
    return {"x": x, "y": y}