import asyncio
from logstream import LogReader, Transformer, DatabaseSink, Config

async def main():
    cfg = Config("configs/logstream.yml")
    reader = LogReader(cfg.input_dir)
    logs = await reader.load_all()

    transformer = Transformer()
    enriched = transformer.add_timestamp(logs)

    sink = DatabaseSink(cfg.db_path)
    await sink.save_async(enriched)

if __name__ == "__main__":
    asyncio.run(main())
