# Gateway Error Reference

## Authentication & Token Errors

| Error Code | HTTP | Meaning | Mitigation |
| --- | --- | --- | --- |
| `GW-4012` | 401 | Rotating refresh token reused after revocation | Force full re-auth and revoke token family |
| `GW-4099` | 429 | Tenant burst quota exceeded on edge POP | Apply decorrelated jitter backoff (min 500ms) |
| `GW-5031` | 503 | Upstream gRPC pool drained during drain window | Enable health-check grace period >= 15s |
