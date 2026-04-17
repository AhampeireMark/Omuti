
# System Architecture

## Flow
Farmer → App/USSD → API → NDVI Engine → Carbon Engine → DB → Dashboard

## Modules
- ingestion: plot + images
- processing: NDVI + carbon
- storage: Supabase
- delivery: API + frontend

## Async Design
Heavy jobs handled via background workers
