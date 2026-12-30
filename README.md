# Rankey

Rankey is a weighted comparison tool for classical piano repertoire, ranking pieces
across five dimensions of difficulty, with community voting on head-to-head matchups.

🎹 **Live:** [rankey.app](https://rankey.app)

## About

Rankey scores each piece across five weighted dimensions (Technicality 30%, Musicality 30%, Rhythmic Complexity 15%,
Endurance 15%, Ornamentation 10%) to produce a consistent overall difficulty score.

Visitors can also vote between two pieces. Each vote updates both pieces' Elo ratings (starting at 1500, K = 32), and
each matchup pairs a piece with one of the five closest to it in rating.

## Features

- Vote on head-to-head matchups as a player or a listener
- Separate Elo leaderboards for players and listeners
- Browse 60 iconic classical pieces ranging in difficulty
- Live search across titles and composers (accent + period insensitive)
- Filter by difficulty tier (Beginner → Virtuoso)
- Click any piece for a detailed score breakdown
- Compare up to 6 pieces side-by-side
- Embedded YouTube search for every piece

## Tech Stack

- **Frontend:** Next.js 16 (App Router), TypeScript, Tailwind CSS v4, Framer Motion
- **Backend:** FastAPI, Pydantic, SQLAlchemy, SQLite
- **Deployment:** Vercel (frontend), Railway (backend)

## Local Development

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Runs on http://localhost:8000.

### Frontend

Create `frontend/.env.local` with the backend's address:

```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

Then, in a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Runs on http://localhost:3000.

## Project Structure

```
rankey/
├── backend/         # FastAPI + SQLAlchemy, 60 hardcoded pieces, voting and Elo
└── frontend/        # Next.js App Router, Tailwind v4
```

## Author

Built by [Ethan Yeung](https://github.com/ethan-yeung) — UBC Sauder BCom + CS