from django.db import models
from decimal import Decimal

class Stock(models.Model):
    symbol = models.CharField(max_length=20, unique=True)
    company_name = models.CharField(max_length=200)
    sector = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return self.symbol

class LiveData(models.Model):
    stock = models.ForeignKey(Stock, on_delete=models.CASCADE)
    ltp = models.DecimalField(max_digits=10, decimal_places=2)
    open_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    high = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    low = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    close_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    volume = models.BigIntegerField(default=0)
    change = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    percent_change = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)


class HistoricalData(models.Model):
    date = models.DateField()
    symbol = models.CharField(max_length=20, null=True, blank=True)
    name = models.CharField(max_length=200, null=True, blank=True)
    conf = models.FloatField(null=True, blank=True)
    open = models.FloatField(null=True, blank=True)
    high = models.FloatField(null=True, blank=True)
    low = models.FloatField(null=True, blank=True)
    close = models.FloatField(null=True, blank=True)
    vwap = models.FloatField(null=True, blank=True)
    volume = models.FloatField(null=True, blank=True)
    previousClose = models.FloatField(null=True, blank=True)
    turnOver = models.FloatField(null=True, blank=True)
    trans = models.IntegerField(null=True, blank=True)
    diff = models.FloatField(null=True, blank=True)
    range = models.FloatField(null=True, blank=True)
    diffPercent = models.FloatField(null=True, blank=True)
    rangePercent = models.FloatField(null=True, blank=True)
    vwapPercent = models.FloatField(null=True, blank=True)
    days120 = models.FloatField(null=True, blank=True)
    days180 = models.FloatField(null=True, blank=True)
    weeksHit = models.FloatField(null=True, blank=True)
    weeksLow = models.FloatField(null=True, blank=True)

    class Meta:
        unique_together = ('symbol', 'date')

    def __str__(self):
        return f"{self.symbol} - {self.date}"