from django.contrib.contenttypes.models import ContentType

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from rest_framework import status

from .models import Company, Client, Approval
from .serializers import CompanySerializer, ClientSerializer, ApprovalSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.permissions import IsAuthenticated




def build_object_with_approval(obj, data_serializer_class):
    """
    دالة مساعدة ترجع الـ object + آخر Approval مربوط فيه
    بالشكل المطلوب:
    {
      "data": ...,
      "approval": ...
    }
    """
    data = data_serializer_class(obj).data

    content_type = ContentType.objects.get_for_model(obj.__class__)
    approval = (
        Approval.objects.filter(content_type=content_type, object_id=obj.id)
        .order_by("-created_at")
        .first()
    )

    approval_data = (
        ApprovalSerializer(approval).data if approval is not None else None
    )

    return {
        "data": data,
        "approval": approval_data,
    }


class CompanyListCreateView(APIView):
    """
    GET  → Get All Companies
    POST → Add Company + إنشاء Approval بحالة Pending
    """
    # permission_classes = [IsAuthenticatedOrReadOnly]
    permission_classes = [IsAuthenticated]
    def get(self, request):
        companies = Company.objects.all()

        if not companies.exists():
            raise ValidationError("No companies found.")

        result = [
            build_object_with_approval(company, CompanySerializer)
            for company in companies
        ]

        return Response(result, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = CompanySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        company = serializer.save()

        # إنشاء Approval مرتبط بالشركة
        content_type = ContentType.objects.get_for_model(Company)
        approval = Approval.objects.create(
            content_type=content_type,
            object_id=company.id,
            status=Approval.PENDING,
        )

        response_data = {
            "data": CompanySerializer(company).data,
            "approval": ApprovalSerializer(approval).data,
        }

        return Response(response_data, status=status.HTTP_201_CREATED)


class ClientListCreateView(APIView):
    """
    GET  → Get All Clients
    POST → Add Client + إنشاء Approval بحالة Pending
    """
    permission_classes = [IsAuthenticatedOrReadOnly]
    def get(self, request):
        clients = Client.objects.select_related("company").all()

        if not clients.exists():
            raise ValidationError("No clients found.")

        result = [
            build_object_with_approval(client, ClientSerializer)
            for client in clients
        ]

        return Response(result, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = ClientSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        client = serializer.save()

        # إنشاء Approval مرتبط بالعميل
        content_type = ContentType.objects.get_for_model(Client)
        approval = Approval.objects.create(
            content_type=content_type,
            object_id=client.id,
            status=Approval.PENDING,
        )

        response_data = {
            "data": ClientSerializer(client).data,
            "approval": ApprovalSerializer(approval).data,
        }

        return Response(response_data, status=status.HTTP_201_CREATED)
