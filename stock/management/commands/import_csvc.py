import os
import pandas as pd
from django.core.management import BaseCommand
from django.utils.timezone import make_aware

from backend import settings
from stock.models import HistoricalData


class Command(BaseCommand):
    help = "Import daily NEPSE CSV files into the database"

    @staticmethod
    def clean_number(x):
        try:
            return float(str(x).replace(',', '').strip())
        except:
            return None

    def handle(self, *args, **options):

        folder = os.path.join(settings.BASE_DIR, "data")

        if not os.path.exists(folder):
            self.stdout.write(self.style.ERROR("data/ folder does not exist"))
            return

        # All CSV files
        files = [f for f in os.listdir(folder) if f.endswith(".csv")]

        for file in sorted(files):
            self.stdout.write(f"\nProcessing {file} ...")

            # Extract date from filename
            try:
                date_str = file.replace(".csv", "")
                date_obj = pd.to_datetime(date_str, format="%Y_%m_%d").date()
            except:
                self.stdout.write(self.style.WARNING(f"Skipping invalid date file: {file}"))
                continue

            if HistoricalData.objects.filter(date=date_obj).exists():
                self.stdout.write(self.style.WARNING(f"Skipping {file} (already imported)"))
                continue

            # Load CSV
            path = os.path.join(folder, file)
            df = pd.read_csv(path)

            # Insert rows
            for _, row in df.iterrows():
                HistoricalData.objects.update_or_create(
                    symbol=row["Symbol"],
                    date=date_obj,
                    defaults={
                        "conf": self.clean_number(row.get("Conf.", None)),
                        "open": self.clean_number(row.get("Open", None)),
                        "high": self.clean_number(row.get("High", None)),
                        "low": self.clean_number(row.get("Low", None)),
                        "close": self.clean_number(row.get("Close", None)),
                        "vwap": self.clean_number(row.get("VWAP", None)),
                        "volume": self.clean_number(row.get("Vol", None)),
                        "previousClose": self.clean_number(row.get("Prev. Close", None)),
                        "turnOver": self.clean_number(row.get("Turnover", None)),
                        "trans": self.clean_number(row.get("Trans.", None)),
                        "diff": self.clean_number(row.get("Diff", None)),
                        "range": self.clean_number(row.get("Range", None)),
                        "diffPercent": self.clean_number(row.get("Diff %", None)),
                        "rangePercent": self.clean_number(row.get("Range %", None)),
                        "vwapPercent": self.clean_number(row.get("VWAP %", None)),
                        "days120": self.clean_number(row.get("120 Days", None)),
                        "days180": self.clean_number(row.get("180 Days", None)),
                        "weeksHit": self.clean_number(row.get("52 Weeks High", None)),
                        "weeksLow": self.clean_number(row.get("52 Weeks Low", None)),
                    }
                )

            self.stdout.write(self.style.SUCCESS(f"Imported {file} successfully!"))

        self.stdout.write(self.style.SUCCESS("\nAll CSV files imported successfully!"))
