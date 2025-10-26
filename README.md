
# Кабінет перепусток — Django (Варіант 28)
Автор: Марцинюк Костянтин / Martsyniuk Kostiantyn

## Швидкий старт
```
python -m venv .venv
# Windows:
.\.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py initdata
python manage.py runserver
```
Логін: **admin/admin** або **user/user**

## Роутинг
- `/login`, `/logout`
- `/passes` — список + CRUD (тільки admin)
- `/employees` — список + додавання (admin)
- `/logs` — журнал подій
- `/api/passes`, `/api/passes/search?q=...`
