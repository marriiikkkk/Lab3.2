from django.urls import path
from .views import DriverListAPI, DriverDetailAPI, AggregatedReportAPI

urlpatterns = [
    path('drivers/', DriverListAPI.as_view(), name='driver-list'),
    path('drivers/<int:pk>/', DriverDetailAPI.as_view(), name='driver-detail'),
    path('report/', AggregatedReportAPI.as_view(), name='api-report'),
]