class OnchainFetcher:
    def fetch_blocks(self, start_height: int, end_height: int):
        # Mocked implementation for demo purposes
        for h in range(start_height, end_height + 1):
            yield {"height": h, "ts": f"2025-01-01T00:00:{h%60:02d}Z", "txs": h * 3}
