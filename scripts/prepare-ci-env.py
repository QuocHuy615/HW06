"""Create temporary demo identities for the isolated EShop CI database."""

from contextlib import closing
import json
from pathlib import Path
import secrets
import sqlite3
import sys
import time
from urllib.request import urlopen


def wait_for_seed(database):
    for _ in range(60):
        try:
            with closing(sqlite3.connect(database.as_uri() + "?mode=rw", uri=True)) as conn:
                seeded = conn.execute("SELECT 1 FROM products WHERE id = 1").fetchone()
            if seeded:
                with urlopen("http://127.0.0.1:3000/api/products/1", timeout=1) as response:
                    if json.load(response).get("id") == 1:
                        return
        except (sqlite3.OperationalError, OSError, ValueError):
            pass
        time.sleep(0.25)
    raise SystemExit("EShop fixture did not become ready")


def main():
    database = Path(sys.argv[1]).resolve()
    output = Path(sys.argv[2])
    wait_for_seed(database)
    variables = {"baseUrl": "http://127.0.0.1:3000", "studentId": "23120272"}
    with sqlite3.connect(database) as conn:
        for prefix, role in (("customer", "user"), ("admin", "admin")):
            email = f"ci-{secrets.token_hex(8)}@example.test"
            password = secrets.token_hex(24)
            conn.execute(
                "INSERT INTO users (name, email, password, role) VALUES (?, ?, ?, ?)",
                ("Newman CI fixture", email, password, role),
            )
            variables[prefix + "Email"] = email
            variables[prefix + "Password"] = password
    output.write_text(json.dumps({"name": "HW06 smoke", "values": [
        {"key": key, "value": value, "enabled": True}
        for key, value in variables.items()
    ]}), encoding="utf-8")


if __name__ == "__main__":
    main()
