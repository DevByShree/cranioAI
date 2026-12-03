import numpy as np
from .constants import LEFT_EYE, RIGHT_EYE
from .utils import eye_center


class LandmarkNormalizer:
    def normalize(self, landmarks):

        left = eye_center(landmarks, LEFT_EYE)
        right = eye_center(landmarks, RIGHT_EYE)
        eye_distance = np.linalg.norm(right - left)

        if not np.isfinite(eye_distance) or eye_distance <= 1e-6:
            raise ValueError("Could not determine facial scale from eye landmarks.")
        
        landmarks = landmarks.copy()
        landmarks /= eye_distance

        return landmarks
