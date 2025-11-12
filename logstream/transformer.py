from datetime import datetime, timezone

class Transformer:
    def add_timestamp(self, records):
        for rec in records:
            rec["timestamp"] = datetime.now(timezone.utc).isoformat()
        return records
