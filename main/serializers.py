from rest_framework import serializers
from .models import Driver, Vehicle, Route, Trip

class DriverSerializer(serializers.ModelSerializer):
    class Meta:
        model = Driver
        fields = '__all__' 

class ReportSerializer(serializers.Serializer):
    total_drivers = serializers.IntegerField()
    total_vehicles = serializers.IntegerField()
    average_experience = serializers.FloatField()