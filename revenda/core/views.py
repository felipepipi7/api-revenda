from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Carro
from .serializers import CarroSerializer


class CarroViewSet(viewsets.ModelViewSet):
    queryset = Carro.objects.all()
    serializer_class = CarroSerializer

    @action(detail=False, methods=['get'], url_path=r'marca/(?P<marca>[^/]+)')
    def por_marca(self, request, marca=None):
        carros = self.queryset.filter(marca__icontains=marca)
        serializer = self.get_serializer(carros, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path=r'ano/(?P<ano>[0-9]+)')
    def por_ano(self, request, ano=None):
        carros = self.queryset.filter(ano=ano)
        serializer = self.get_serializer(carros, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path=r'categoria/(?P<categoria>[^/]+)')
    def por_categoria(self, request, categoria=None):
        carros = self.queryset.filter(categoria__icontains=categoria)
        serializer = self.get_serializer(carros, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path=r'modelo/(?P<modelo>[^/]+)')
    def por_modelo(self, request, modelo=None):
        carros = self.queryset.filter(modelo__icontains=modelo)
        serializer = self.get_serializer(carros, many=True)
        return Response(serializer.data)