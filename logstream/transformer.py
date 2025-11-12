from datetime import datetime

class Transformer:
    def add_timestamp(self, records):
        for rec in records:
            rec["timestamp"] = datetime.utcnow().isoformat()
        return records
