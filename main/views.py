from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import BasicAuthentication
from rest_framework.permissions import IsAuthenticated

from .serializers import DriverSerializer, ReportSerializer
from main.repositories.repomanager import Repository_manager

manager = Repository_manager()

class DriverListAPI(APIView):
    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """Отримати всіх водіїв через РЕПОЗИТОРІЙ"""
        drivers = manager.drivers.get_all() 
        serializer = DriverSerializer(drivers, many=True)
        return Response(serializer.data)

    def post(self, request):
        """Створити водія через РЕПОЗИТОРІЙ"""
        serializer = DriverSerializer(data=request.data)
        if serializer.is_valid():
            manager.drivers.create(serializer.validated_data) 
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DriverDetailAPI(APIView):
    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        """Пошук по ID через РЕПОЗИТОРІЙ"""
        driver = manager.drivers.get_by_id(pk)
        if driver:
            serializer = DriverSerializer(driver)
            return Response(serializer.data)
        return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)

class AggregatedReportAPI(APIView):
    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """Повертає загальну статистику"""
        drivers = manager.drivers.get_all()
        vehicles = manager.vehicles.get_all()

        total_drivers = len(drivers)
        total_vehicles = len(vehicles)
        avg_exp = sum([d.experience_years for d in drivers]) / total_drivers if total_drivers > 0 else 0

        data = {
            "total_drivers": total_drivers,
            "total_vehicles": total_vehicles,
            "average_experience": round(avg_exp, 2)
        }
        
        return Response(data)