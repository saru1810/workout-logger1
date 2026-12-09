# 🏋️‍♂️ Workout Logger App

Welcome to the **Workout Logger**, a fitness tracking web application built with **Django**. Log your workouts, track your stats, and stay on top of your fitness goals — all in one place.

---

## ✨ Features

- 🧍 User Registration & Login
- 📝 Log Daily Workouts (CRUD)
- 👤 Create & View User Profile
- ✏️ Edit Profile Details (bio, age, gender, height, weight)
- 📊 Leaderboard (coming soon)
- 🧠 AI Trainer Bot (planned)

---

## 🛠 Tech Stack

- Python 3.13
- Django 5.2
- HTML5 + CSS3
- SQLite (default Django DB)

---

## 🚀 Getting Started

Clone the repository:

```bash
git clone https://github.com/Sanjaygv0410/workout-logger.git
cd workout-logger
```

## Deploy to Vercel

1. Create a PostgreSQL database (for example with Neon or Supabase).
2. Import this project into Vercel or run `npx vercel` in the project directory.
3. Add these Vercel environment variables:

```text
DATABASE_URL=postgresql://USER:PASSWORD@HOST:5432/DATABASE
SECRET_KEY=<a-long-random-secret>
DEBUG=False
ALLOWED_HOSTS=<your-project>.vercel.app
CSRF_TRUSTED_ORIGINS=https://<your-project>.vercel.app
```

4. Run migrations against the deployed database before testing:

```bash
python manage.py migrate
python manage.py createsuperuser
```

Set `DATABASE_URL` locally for the migration commands. SQLite is only suitable for local development because serverless deployments do not preserve the local database file.
