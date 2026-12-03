from rest_framework import serializers
from analysis_history.models import AnalysisHistory

class HistorySerializer(serializers.ModelSerializer):
    uploaded_image = serializers.SerializerMethodField()
    overlay_image = serializers.SerializerMethodField()
    glb_model = serializers.SerializerMethodField()

    def _file_url(self, obj, field):
        file_value = getattr(obj, field)
        if not file_value:
            return None
        request = self.context.get("request")
        return request.build_absolute_uri(file_value.url) if request else file_value.url

    def get_uploaded_image(self, obj):
        return self._file_url(obj, "uploaded_image")

    def get_overlay_image(self, obj):
        return self._file_url(obj, "overlay_image")

    def get_glb_model(self, obj):
        return self._file_url(obj, "glb_model")

    class Meta:
        model = AnalysisHistory
        fields = (
            "id", "uploaded_image", "overall_score", "eyes_score",
            "eyebrows_score", "nose_score", "mouth_score", "jaw_score",
            "alignment_angle", "overlay_image", "glb_model", "created_at",
        )
