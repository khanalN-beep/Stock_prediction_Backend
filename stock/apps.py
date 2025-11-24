from django.apps import AppConfig
import os


class StockConfig(AppConfig):
    name = 'stock'

    def ready(self):
        # Run only once when the dev server starts (not on every import)
        if os.environ.get('RUN_MAIN'):
            return
        try:
            from .models import LiveData
            if not LiveData.objects.exists():
                print("Auto‑fetching NEPSE live data on startup…")
                from .nepse_service import NepseService
                NepseService().fetch_live_data()
        except Exception as e:
            print("Startup fetch skipped:", e)