# Smart Internship Management System (DTI412 Lab 05)

Complete Django project implementing Parts 1–7 and Advanced Practical Challenges (A–D).

## Quick Setup
1. `python -m venv venv`
2. Activate venv (`venv\Scripts\activate` on Windows or `source venv/bin/activate` on macOS/Linux)
3. `pip install -r requirements.txt`
4. Copy `.env.example` to `.env`
5. `python manage.py makemigrations`
6. `python manage.py migrate`
7. `python manage.py shell -c "from django.contrib.auth.models import Group; [Group.objects.get_or_create(name=r) for r in ['Student', 'Lecturer', 'Admin']]"`
8. `python manage.py createsuperuser`
9. `python manage.py runserver`
