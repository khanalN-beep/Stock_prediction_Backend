from nepse_scraper.Scraper import Nepse_scraper
from datetime import datetime, timedelta
from stock.models import HistoricalStock

def fetch_and_save_historical(symbol, years=5):
    scraper = Nepse_scraper()

    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=365 * years)

    print(f"Fetching historical data for {symbol} from {start_date} to {end_date}")
    data = scraper.get_price_history(
        symbol=symbol,
        start_date=start_date.strftime("%Y-%m-%d"),
        end_date=end_date.strftime("%Y-%m-%d")
    )

    if not data:
        print(f"No historical data returned for {symbol}")
        return

    for item in data:
        HistoricalStock.objects.update_or_create(
            symbol=symbol,
            date=item["businessDate"],
            defaults={
                "opening_price": item["openPrice"],
                "closing_price": item["closePrice"],
                "high_price": item["highPrice"],
                "low_price": item["lowPrice"],
                "quantity": item["totalTradedQuantity"],
                "trade_price": item["totalTradedValue"],
            }
        )

    print(f"[SUCCESS] Saved {len(data)} historical records for {symbol}")
