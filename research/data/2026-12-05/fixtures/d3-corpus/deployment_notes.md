# Production Deployment Notes

When rolling out new edge nodes, ensure connection pools drain gracefully before SIGTERM.
If clients experience sudden disconnects during rolling restarts, verify the grace window configuration
and client retry jitter behavior to avoid thundering herd cascades against the auth cluster.
