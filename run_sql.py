
import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent

CLEAN_SALES = ROOT / "out" / "clean_sales.csv"
PRODUCTS = ROOT / "data" / "products.csv"
QUERY_FILE = ROOT / "queries.sql"
DB_FILE = ROOT / "croma.db"

NUMERIC_COLUMNS = {
    "week", "qty", "unit_price_inr",
    "discount_inr", "gross_inr", "net_inr"
}


def load_csv(connection, table_name, path):
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        headers = reader.fieldnames
        rows = list(reader)

    if not headers:
        raise ValueError(f"No headers found in {path}")

    columns_sql = ", ".join(f'"{h}" TEXT' for h in headers)
    connection.execute(f'DROP TABLE IF EXISTS "{table_name}"')
    connection.execute(f'CREATE TABLE "{table_name}" ({columns_sql})')

    placeholders = ", ".join("?" for _ in headers)
    insert_sql = (
        f'INSERT INTO "{table_name}" '
        f'({", ".join(f"{h!r}" for h in headers)}) '
        f"VALUES ({placeholders})"
    )

    values = []
    for row in rows:
        record = []
        for header in headers:
            value = row.get(header, "")
            if value == "":
                value = None
            elif header in NUMERIC_COLUMNS:
                number = float(value)
                value = int(number) if number.is_integer() else number
            elif header == "active":
                value = int(str(value).strip() in {"1", "true", "True"})
            record.append(value)
        values.append(tuple(record))

    connection.executemany(insert_sql, values)
    print(f"Loaded {len(rows):,} rows into {table_name}")


def main():
    for path in (CLEAN_SALES, PRODUCTS, QUERY_FILE):
        if not path.exists():
            raise FileNotFoundError(f"Required file missing: {path}")

    with sqlite3.connect(DB_FILE) as connection:
        load_csv(connection, "clean_sales", CLEAN_SALES)
        load_csv(connection, "products", PRODUCTS)

        sql_text = QUERY_FILE.read_text(encoding="utf-8")
        statements = [
            statement.strip()
            for statement in sql_text.split(";")
            if statement.strip()
        ]

        for number, statement in enumerate(statements, start=1):
            if statement.startswith("--"):
                # Remove leading SQL comment lines.
                lines = [
                    line for line in statement.splitlines()
                    if not line.strip().startswith("--")
                ]
                statement = "\n".join(lines).strip()

            if not statement:
                continue

            cursor = connection.execute(statement)
            if cursor.description:
                columns = [item[0] for item in cursor.description]
                print(f"\n--- Query {number} ---")
                print(" | ".join(columns))
                for row in cursor.fetchall():
                    print(" | ".join(str(value) for value in row))

    print(f"\nSQL analysis completed. Database: {DB_FILE.name}")


if __name__ == "__main__":
    main()
