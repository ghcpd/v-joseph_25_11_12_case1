import os
import asyncio
from logstream import LogReader, Transformer, DatabaseSink, Config

def test_pipeline(tmp_path):
    os.makedirs("input_logs", exist_ok=True)
    with open("input_logs/log1.json", "w") as f:
        f.write('[{"level": "INFO", "message": "test"}]')
    cfg = Config("configs/logstream.yml")
    reader = LogReader(cfg.input_dir)
    logs = asyncio.run(reader.load_all())
    transformer = Transformer()
    enriched = transformer.add_timestamp(logs)
    sink = DatabaseSink(cfg.db_path)
    asyncio.run(sink.save_async(enriched))
    assert os.path.exists(cfg.db_path)
