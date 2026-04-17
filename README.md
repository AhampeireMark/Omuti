
# Carbon Marketplace Platform (Enhanced Starter)

## Vision
A dual-channel (mobile + USSD) platform enabling farmers to measure, verify, and monetize carbon.

## Architecture Layers
- Farmer App (PWA)
- USSD Interface
- API (FastAPI)
- Data Layer (Supabase)
- Analytics (NDVI + Carbon Engine)
- Payments (MoMo)

## Quick Start
1. pip install -r requirements.txt
2. cp .env.example .env
3. uvicorn app.main:app --reload

## Key Features
- GeoJSON plot handling
- NDVI time-series (extensible)
- Carbon estimation engine
- Wallet + earnings tracking
