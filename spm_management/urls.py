from django.urls import path
from .views import CompanyListCreateView, ClientListCreateView

urlpatterns = [
    path("companies/", CompanyListCreateView.as_view(), name="company-list-create"),
    path("clients/", ClientListCreateView.as_view(), name="client-list-create"),
]
