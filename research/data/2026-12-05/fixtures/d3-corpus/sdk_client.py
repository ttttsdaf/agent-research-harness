class GatewayClient:
    """Reference client supporting idempotent retry."""
    def request(self, endpoint: str, timeout_ms: int = 3000) -> dict:
        if timeout_ms < 100:
            raise ValueError("GW-1004: timeout_ms below minimum floor")
        return {"endpoint": endpoint, "ok": True}
