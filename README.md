Edublix (Django Educational SaaS)

Edublix is a Django-based educational SaaS to learn programming languages with storyline courses, step-by-step modules, YouTube-embedded lessons, and AI‑validated code challenges. It supports dark/light mode with Tailwind, secure authentication, teacher and student dashboards, and PagSeguro payment integration stubs.

Key features
- Courses with storyline → Modules with YouTube video + challenge
- Code submission evaluated by OpenAI API (with mock fallback)
- Immediate feedback and optional AI‑generated hint
- Auto‑advance to next module on success
- Student dashboard: progress, history, remaining activities
- Teacher dashboard: course management, student tracking
- PagSeguro integration (stubs) with webhook to unlock enrollments
- Tailwind UI with dark/light mode, custom color palette

Quick start
1) Create a virtual environment and install dependencies:
   - Python 3.10+
   - `pip install -r requirements.txt`

2) Create `.env` from `.env.example` and adjust settings:
   - `SECRET_KEY`, `DEBUG`, database, `OPENAI_API_KEY`, PagSeguro vars.

3) Run initial setup:
   - `python manage.py migrate`
   - `python manage.py createsuperuser`

4) Start the server:
   - `python manage.py runserver`

5) Log in to Django admin to create courses/modules/challenges or use the teacher dashboard.

Notes
- OpenAI: Without `OPENAI_API_KEY`, the app uses a mock evaluator for local testing.
- Tailwind: Uses CDN for rapid development. For production, prefer building Tailwind assets.
- Email confirmation: Uses console email backend by default. Configure SMTP for real emails.
- 2FA: Optional TOTP fields are present; enable when `pyotp` is installed and configured.
- PagSeguro: Service and webhook are stubbed; wire your credentials and endpoints in production.

