from django.urls import path, include
from rest_framework.routers import DefaultRouter

from . import views
from .views import StockViewSet, LiveDataViewSet, DemoView, HistoricalDataViewSet

router = DefaultRouter()
router.register(r'stocks', StockViewSet, basename='stock')
router.register(r'live-data', LiveDataViewSet, basename='live-data')
router.register(r'historical', HistoricalDataViewSet, basename='historical-list')

urlpatterns = [
    path('demo/', DemoView.as_view(), name='demo'),   # <-- tiny UI
    path('', include(router.urls)),
]