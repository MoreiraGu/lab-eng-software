from src.ledger import Entry


class PostgresEntryRepository:
    def __init__(self, connection):
        self.connection = connection
        with self.connection.cursor() as cur:
            cur.execute(
                "CREATE TABLE IF NOT EXISTS entries ("
                "id SERIAL PRIMARY KEY, amount NUMERIC NOT NULL, "
                "description TEXT, day DATE NOT NULL, cashback NUMERIC NOT NULL)"
            )
        self.connection.commit()

    def save(self, entry):
        with self.connection.cursor() as cur:
            cur.execute(
                "INSERT INTO entries (amount, description, day, cashback) VALUES (%s, %s, %s, %s)",
                (entry.amount, entry.description, entry.day, entry.cashback),
            )
        self.connection.commit()

    def list_by_month(self, year, month):
        with self.connection.cursor() as cur:
            cur.execute(
                "SELECT amount, description, day, cashback FROM entries "
                "WHERE EXTRACT(YEAR FROM day) = %s AND EXTRACT(MONTH FROM day) = %s",
                (year, month),
            )
            return [Entry(float(a), d, dt, float(c)) for a, d, dt, c in cur.fetchall()]
