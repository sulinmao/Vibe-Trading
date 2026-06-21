# Local Chinese UI Notes

This folder is local-only. It is not intended to be pushed upstream.

Rules:
- UI text may be translated.
- Backend behavior must not change.
- API paths, JSON keys, environment variables, provider ids, model ids, ticker symbols, and strategy ids must stay unchanged.
- The running app is verified at http://localhost:8899.

Rollback:
```powershell
cd C:\project\Vibe-Trading
git switch main
docker compose up -d --build
```
