
# Backend (Django + DRF + Djongo)

Requirements:
- Python 3.10+
- MongoDB URI (use local or Supabase's Mongo if available — Djongo works with MongoDB 4+)

Install and run:
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # edit if needed (MONGODB_URI, JWT_SECRET)
python manage.py migrate
python manage.py createsuperuser
python seed_data.py   # loads sample users and courses
python manage.py runserver 0.0.0.0:8000
```

Notes:
- This scaffold uses Djongo to allow Django ORM to talk to MongoDB. Djongo may have limitations for some Django features; for production evaluate carefully.
- Channels are configured with in-memory layer for dev.
