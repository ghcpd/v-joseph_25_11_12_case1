import asyncio
import os
import json

class LogReader:
    def __init__(self, directory):
        self.directory = directory

    async def load_all(self):
        files = [f for f in os.listdir(self.directory) if f.endswith(".json")]
        results = []
        for f in files:
            await asyncio.sleep(0.05)
            with open(os.path.join(self.directory, f)) as fp:
                results.extend(json.load(fp))
        return results
