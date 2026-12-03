import cv2
import os
from django.conf import settings
from .detector import FaceDetector
from .align import FaceAligner
from .symmetry import SymmetryAnalyzer
from .score import SymmetryScore
from .heatmap import AsymmetryHeatmap
import uuid

class SymmetryAnalysisService:

    def __init__(self):
        self.detector = FaceDetector()
        self.aligner = FaceAligner()
        self.analyzer = SymmetryAnalyzer()
        self.scorer = SymmetryScore()
        self.heatmap = AsymmetryHeatmap()

    def analyze(self, image_path):
        image = cv2.imread(image_path)

        if image is None:
            raise ValueError("The uploaded image could not be decoded.")

        landmarks = self.detector.detect(image)

        aligned_image, aligned_landmarks, angle = (
            self.aligner.align(
                image,
                landmarks
            )
        )
        normalized_results = self.analyzer.analyze(
            aligned_landmarks,
            normalize=True
        )
        pixel_results = self.analyzer.analyze(
            aligned_landmarks,
            normalize=False
        )
        overall_score, report = self.scorer.calculate(
            normalized_results
        )
        heatmap_img, overlay_img = self.heatmap.generate(
            aligned_image,
            aligned_landmarks,
            pixel_results["pair_errors"]
        )
        output_dir = settings.MEDIA_ROOT / "generated_images"
        output_dir.mkdir(parents=True, exist_ok=True)

        file_id = str(uuid.uuid4())
        overlay_path = output_dir / f"{file_id}_overlay.png"
        if not cv2.imwrite(str(overlay_path), overlay_img):
            raise ValueError("Could not save the analysis overlay.")

        return {
            "overall_score": overall_score,
            "region_scores": report,
            "alignment_angle": angle,
            "overlay_image": str(overlay_path)
        }
