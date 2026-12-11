from rest_framework import serializers

from .models import Report
from areas.models import Community


class ReportSerializer(serializers.ModelSerializer):

    community = serializers.PrimaryKeyRelatedField(
        queryset=Community.objects.filter(is_active=True)
    )

    class Meta:
        model = Report

        fields = [
            'id',
            'community',
            'status',
            'reason',
            'description',
            'reported_at',
            'outage',
        ]

        read_only_fields = [
            'id',
            'reported_at',
            'outage',
        ]
