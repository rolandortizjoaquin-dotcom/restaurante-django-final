from rest_framework import serializers
from .models import Orden, Plato, Mesero


class PlatoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Plato
        fields = '__all__'


class MeseroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mesero
        fields = '__all__'


class OrdenSerializer(serializers.ModelSerializer):
    mesero = MeseroSerializer(read_only=True)
    platos = PlatoSerializer(many=True, read_only=True)

    class Meta:
        model = Orden
        fields = '__all__'