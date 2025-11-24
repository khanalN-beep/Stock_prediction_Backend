# stock/nepse_service.py
from datetime import date
from http import client

from nepse_scraper import NepseScraper
import urllib3

# Optional: disable SSL warnings (safe for dev, not production)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


class NepseService:
    def __init__(self):
        # Initialize the scraper
        self.client = NepseScraper(verify_ssl=False)

    def get_today_price(self):
        return self.client.get_today_price()

    def fetch_live_data(self, symbol):
        data = self.client.get_today_price()
        filtered = [item for item in data if item["symbol"].upper() == symbol.upper()]
        if not filtered:
            raise ValueError(f"No live data found for symbol: {symbol}")
        return filtered

    def get_historical_data(self, symbol):
        end_date = date.today().isoformat()
        return self.client.get_ticker_price_history(symbol, end_date)