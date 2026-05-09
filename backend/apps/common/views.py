"""Common API views."""

from rest_framework.response import Response
from rest_framework.views import APIView


class HealthView(APIView):
    """Readiness probe for development and orchestration."""

    authentication_classes = ()
    permission_classes = ()

    def get(self, request, *args, **kwargs):
        return Response({"status": "ok"})
