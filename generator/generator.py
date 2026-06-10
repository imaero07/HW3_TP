import csv
import random
import os
import sys


NUM_ROWS = 50


COLUMNS = ["name", "price", "description", "price_category"]

def generate_row():
    price = random.randint(100, 15000)
    if price<=1000:
        category = "недорогой"
    elif 1000<price<5000:
        category = "средний"
    elif 5000<price<=15000:
        category = "дорогой"
    return {
        "name": random.choice(["AirPods", "Мастер-класс по теннису", "Духи", "Массаж", "Кроссовки", "Наушники", "Свеча", "Пижама", "Ваза", "Цветы"]),
        "price": price,
        "description": random.choice(["хочу давно", "будет приятно", "очень нужно", "мечта"]),
        "price_category": category,

    }

OUTPUT_DIR = sys.argv[1] if len(sys.argv) > 1 else "/data"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "data.csv")

os.makedirs(OUTPUT_DIR, exist_ok=True)

rows = [generate_row() for _ in range(NUM_ROWS)]

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=COLUMNS)
    writer.writeheader()
    writer.writerows(rows)