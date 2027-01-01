import os
from datetime import UTC, datetime

import psycopg
from dotenv import load_dotenv

from fetch_status import extract_statuses, fetch_status

load_dotenv()

INSERT_SQL = """
    INSERT INTO line_status (checked_at, line_id, line_name, severity, description, category, reason)
    VALUES (%(checked_at)s, %(line_id)s, %(line_name)s, %(severity)s, %(description)s, %(category)s, %(reason)s)
"""


def save_statuses(rows, checked_at):
    with psycopg.connect(
        host="localhost",
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
    ) as conn, conn.cursor() as cur:
        for row in rows:
            cur.execute(INSERT_SQL, {**row, "checked_at": checked_at})


if __name__ == "__main__":
    rows = extract_statuses(fetch_status())
    checked_at = datetime.now(UTC)
    save_statuses(rows, checked_at)