import sqlite3
import asyncio
import pandas as pd

class DatabaseSink:
    def __init__(self, db_path):
        self.db_path = db_path

    async def save_async(self, data):
        df = pd.DataFrame(data)
        await asyncio.sleep(0.05)
        with sqlite3.connect(self.db_path) as conn:
            df.to_sql("logs", conn, if_exists="replace", index=False)
