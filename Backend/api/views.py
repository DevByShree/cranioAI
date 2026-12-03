import os
import uuid
from pathlib import Path
from django.conf import settings
from django.core.files.storage import default_storage
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .serializers import ImageUploadSerializer
from apps.symmetry_analysis.services import (SymmetryAnalysisService)
from apps.model_generation.services import (FaceModelGenerator)
from apps.recommendations.services import (RecommendationService)
from analysis_history.models import AnalysisHistory

class AnalyzeAndGenerateAPIView(APIView):
    
    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = ImageUploadSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        image_file = serializer.validated_data["image"]

        suffix = Path(image_file.name).suffix.lower()
        filename = f"{uuid.uuid4().hex}{suffix}"
        image_name = default_storage.save(f"uploads/{filename}", image_file)
        image_path = default_storage.path(image_name)
        generated_paths = [image_path]

        try:
            service = SymmetryAnalysisService()
            recommendation_service = RecommendationService()
            symmetry_result = service.analyze(image_path)
            generated_paths.append(symmetry_result["overlay_image"])
            recommendations = recommendation_service.generate(symmetry_result)
            generator_service = FaceModelGenerator()
            model_result = generator_service.generate(image_path)
            generated_paths.append(model_result["model_path"])
            
            AnalysisHistory.objects.create(
                        user=request.user,
                        uploaded_image=image_name,
                        overall_score=symmetry_result["overall_score"],
                        eyes_score=symmetry_result["region_scores"]["eyes"],
                        eyebrows_score=symmetry_result["region_scores"]["eyebrows"],
                        nose_score=symmetry_result["region_scores"]["nose"],
                        mouth_score=symmetry_result["region_scores"]["mouth"],
                        jaw_score=symmetry_result["region_scores"]["jaw"],
                        alignment_angle=symmetry_result["alignment_angle"],
                        overlay_image=str(Path(symmetry_result["overlay_image"]).relative_to(settings.MEDIA_ROOT)),
                        glb_model=str(Path(model_result["model_path"]).relative_to(settings.MEDIA_ROOT))
                    )
            
        except ValueError as e:
            for path in generated_paths:
                if os.path.isfile(path):
                    os.remove(path)
            return Response(
                {"success": False, "error": str(e)},
                status=status.HTTP_400_BAD_REQUEST)
        except Exception:
            for path in generated_paths:
                if os.path.isfile(path):
                    os.remove(path)
            return Response(
                {"success": False, "error": "Image analysis failed. Please try another image."},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        response_data = {

            "success": True,
            "uploaded_image": request.build_absolute_uri(
                f"{settings.MEDIA_URL}{Path(image_name).as_posix()}"
            ),

            "symmetry_analysis": {
                **symmetry_result,
                "overlay_image": request.build_absolute_uri(
                    f"{settings.MEDIA_URL}{Path(symmetry_result['overlay_image']).relative_to(settings.MEDIA_ROOT).as_posix()}"
                )
            },
            "generated_model": {
                "glb_url": request.build_absolute_uri(
                    f"{settings.MEDIA_URL}{Path(model_result['model_path']).relative_to(settings.MEDIA_ROOT).as_posix()}"
                )
            },
            "recommendations": recommendations
        }   
        return Response(response_data)
