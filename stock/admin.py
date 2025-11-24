# from accounts import admin
from django.contrib import admin

from stock.models import HistoricalData

admin.site.register(HistoricalData)