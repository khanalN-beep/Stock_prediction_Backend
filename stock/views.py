from django.core.paginator import Paginator
from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db import models
from .models import Stock, LiveData, HistoricalData
from .serializers import StockSerializer, LiveDataSerializer, HistoricalDataSerializer
from .nepse_service import NepseService
from django.views.generic import TemplateView


class DemoView(TemplateView):
    template_name = 'demo.html'


class StockViewSet(viewsets.ModelViewSet):
    queryset = Stock.objects.all()
    serializer_class = StockSerializer
    lookup_field = 'symbol'


class LiveDataViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = LiveData.objects.all()
    serializer_class = LiveDataSerializer

    @action(detail=False, methods=['post'])
    def fetch_live(self, request):
        symbol = request.data.get('symbol')
        try:
            svc = NepseService()
            data = svc.fetch_live_data(symbol)
            ser = self.get_serializer(data, many=True)
            return Response({
                'status': 'success',
                'count': len(data),
                'data': ser.data
            }, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'status': 'error', 'message': str(e)},
                            status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get'])
    def latest(self, request):
        latest = LiveData.objects.filter(
            id__in=LiveData.objects.values('stock')
            .annotate(max_id=models.Max('id'))
            .values('max_id')
        )
        ser = self.get_serializer(latest, many=True)
        return Response(ser.data)

    @action(detail=False, methods=['get'])
    def by_symbol(self, request):
        symbol = request.query_params.get('symbol')
        if not symbol:
            return Response({'error': 'symbol required'}, status=400)
        try:
            stock = Stock.objects.get(symbol=symbol.upper())
            obj = LiveData.objects.filter(stock=stock).order_by('-timestamp').first()
            if not obj:
                return Response({'error': 'no data'}, status=404)
            ser = self.get_serializer(obj)
            return Response(ser.data)
        except Stock.DoesNotExist:
            return Response({'error': 'stock not found'}, status=404)


from rest_framework import viewsets, serializers
from stock.models import HistoricalData

class HistoricalDataViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = HistoricalData.objects.all().order_by('-date')
    serializer_class = HistoricalDataSerializer
