# NOVA CORE foundation

The first backend foundation lives in backend/ on branch nova-core-foundation.

It adds an API orchestration entry point, SQLite conversation memory, skill registry with pending-review and explicit approval states, improvement proposal log, optional server-side model and web-search adapters, and container packaging.

This is a foundation, not a trained independent model. No external provider is enabled until the owner configures server-side secrets. The existing GitHub Pages UI is not connected to this API yet.

See backend/README.md for setup and deployment.
