"""Мок розницы. Seed фиксирован, наружу таблицы не пишутся."""
import re
import numpy as np
import pandas as pd
from faker import Faker

CITIES = ["Кемерово", "Новокузнецк", "Прокопьевск", "Междуреченск", "Ленинск-Кузнецкий", "Киселёвск", "Юрга", "Белово"]


def build(n_customers=800, seed=67247):
    rng = np.random.default_rng(seed)
    fake = Faker("ru_RU")
    Faker.seed(seed)
    rows = []
    for i in range(n_customers):
        digits = re.sub(r"\D", "", fake.phone_number())
        if len(digits) < 10:
            digits = f"{9000000000 + i}"
        core = digits[-10:]
        phone = f"+7 ({core[:3]}) {core[3:6]}-{core[6:8]}-{core[8:10]}"
        snils = f"{i % 1000:03d}-{100 + (i % 800):03d}-{(i * 7) % 1000:03d} {(i * 3) % 100:02d}"
        rows.append({
            "customer_id": i,
            "fio": fake.name(),
            "phone": phone,
            "snils": snils,
            "birth_year": int(rng.integers(1960, 2004)),
            "city": CITIES[int(rng.integers(0, len(CITIES)))],
            "gender": "ж" if i % 2 == 0 else "м",
        })
    customers = pd.DataFrame(rows)
    checks = []
    for row in customers.itertuples(index=False):
        for k in range(6):
            price = float(rng.uniform(50, 500))
            promo = int(rng.random() < 0.25)
            dow = int(rng.integers(0, 7))
            score = promo * 1.4 + float(price < 180) + float(dow >= 5) * 0.8 + float(rng.normal(0, 0.35))
            checks.append({
                "customer_id": int(row.customer_id),
                "city": row.city,
                "birth_year": int(row.birth_year),
                "gender": row.gender,
                "dow": dow,
                "promo": promo,
                "price": price,
                "qty": float(rng.integers(1, 8)),
                "high_demand": int(score > 1.2),
                "comment": row.phone if k == 0 else "",
            })
    return customers, pd.DataFrame(checks)
