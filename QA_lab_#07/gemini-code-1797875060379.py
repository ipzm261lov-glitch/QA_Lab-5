import json
import random
import uuid
from datetime import date

REF_DATE = date(2026, 12, 21)

def years_ago(years: int) -> str:
    return REF_DATE.replace(year=REF_DATE.year - years).isoformat()

NAMES = [
    ("Олександр", "Коваленко", "oleksandr.kovalenko"),
    ("Марія", "Шевченко", "maria.shevchenko"),
    ("Андрій", "Бондаренко", "andrii.bondarenko"),
    ("Олена", "Мельник", "olena.melnyk"),
    ("Дмитро", "Ткаченко", "dmytro.tkachenko"),
    ("Ірина", "Кравченко", "iryna.kravchenko"),
    ("Сергій", "Поліщук", "serhii.polishchuk"),
    ("Наталія", "Олійник", "nataliia.oliinyk"),
    ("Максим", "Мороз", "maksym.moroz"),
    ("Тетяна", "Савченко", "tetiana.savchenko"),
]

# Перші два записи гарантують межові значення віку й балансу
ages = [18, 65, 31, 38, 26, 52, 35, 44, 22, 58]
balances = [0.00, 10000.00, 2450.75, 5120.00, 15.50, 8999.99, 320.40, 7640.10, 1250.25, 4300.80]
statuses = ["Active", "Pending", "Blocked", "Active", "Active", "Pending", "Active", "Blocked", "Active", "Pending"]

users = []
for (first, last, slug), age, balance, status in zip(NAMES, ages, balances, statuses):
    users.append({
        "userId": str(uuid.uuid4()),
        "fullName": f"{first} {last}",
        "email": f"{slug}@example-test.com",
        "dateOfBirth": years_ago(age),
        "accountBalance": round(float(balance), 2),
        "status": status,
    })

with open("users.json", "w", encoding="utf-8") as f:
    json.dump(users, f, ensure_ascii=False, indent=2)

# Локальна валідація вимог
assert len(users) == 10
assert len({u["userId"] for u in users}) == 10
assert all(u["email"].endswith("@example-test.com") for u in users)
assert {u["status"] for u in users} == {"Active", "Pending", "Blocked"}
print("OK: users.json згенеровано та перевірено")