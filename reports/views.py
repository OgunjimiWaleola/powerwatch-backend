from django.db import transaction
from django.utils import timezone
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Report
from .serializers import ReportSerializer
from .services import process_report


class ReportCreateAPIView(generics.CreateAPIView):

    queryset = Report.objects.all()
    serializer_class = ReportSerializer
    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def perform_create(self, serializer):

        report = serializer.save(
            user=self.request.user,
            reported_at=timezone.now()
        )

        process_report(report)
