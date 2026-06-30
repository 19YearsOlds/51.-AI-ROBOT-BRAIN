def generate_trajectory(start, end, steps=10):
    return [(start + (end-start)*i/steps) for i in range(steps)]