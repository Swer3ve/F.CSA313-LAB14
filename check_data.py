
#!/usr/bin/env python3
import csv
import re
import sys

FIELDS = ["name", "email", "age", "country", "role"]


def main(path):
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(enumerate(csv.DictReader(f), start=2))

    problems = 0
    print(f"Мөрийн тоо: {len(rows)}")

    if len(rows) != 20:
        print("Анхааруулга: Мөрийн тоо 20 биш")
        problems += 1

    seen = {}

    for n, r in rows:
        for field in FIELDS:
            if not r[field] or not r[field].strip():
                print(f"Мөр {n}: {field} хоосон")
                problems += 1

        email = (r["email"] or "").strip()

        if email:
            if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
                print(f"Мөр {n}: email={email} — формат буруу")
                problems += 1

            key = email.lower()
            seen.setdefault(key, []).append(n)

        age = (r["age"] or "").strip()

        if age:
            try:
                age = int(age)
                if not (0 < age < 120):
                    print(f"Мөр {n}: age={age} — мужаас гадуур")
                    problems += 1
            except ValueError:
                print(f"Мөр {n}: age={r['age']} — тоо биш")
                problems += 1

    for email, numbers in seen.items():
        if len(numbers) >= 2:
            print(f"Мөр {', '.join(map(str, numbers))}: {email} давхардсан")
            problems += 1

    print(f"Нийт асуудал: {problems}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Хэрэглээ: python3 check_data.py users.csv")
    main(sys.argv[1])
