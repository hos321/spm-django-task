from rest_framework import serializers
from .models import Company, Client, Approval


class ApprovalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Approval
        fields = [
            "id",
            "status",
            "created_at",
            "updated_at",
            "reviewed_by",
        ]


class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = [
            "id",
            "name",
            "company_type",
            "employees_count",
            "founded_year",
            "annual_revenue",
            "has_investors",
            "created_at",
        ]


class ClientSerializer(serializers.ModelSerializer):
    # لما نعمل GET نرجع بيانات الشركة كاملة
    company = CompanySerializer(read_only=True)

    # ولما نعمل POST نرسل فقط company_id
    company_id = serializers.PrimaryKeyRelatedField(
        queryset=Company.objects.all(),
        source="company",
        write_only=True,
    )

    class Meta:
        model = Client
        fields = [
            "id",
            "full_name",
            "email",
            "phone",
            "company",      # للـ GET (read-only)
            "company_id",   # للـ POST/PUT (write-only)
            "created_at",
        ]
