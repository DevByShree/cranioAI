import numpy as np

def mirror(point, mid_x):
    p = point.copy()
    p[0] = 2 * mid_x - p[0]
    return p

def eye_center(landmarks, indices):
    return np.mean(landmarks[indices], axis=0)
