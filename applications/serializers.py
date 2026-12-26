from datetime import date
from rest_framework import serializers
from .models import Application


class ApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = '__all__'
        read_only_fields = ['owner']
    def validate_date_applied(self,value):
        if value > date.today():
            raise serializers.ValidationError("Date applied can't be in the future.")
        return value