"""The page of the day desk: who arrives where? python arrivals.py [--own]

It keeps its list in a small database and shows it on http://localhost:8440.
--own   a port and a database for this folder only
"""
import sqlite3
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from zlib import crc32

from connectors import gale_cottages, oakley_cottages, rushby_lets
from stayline import world

FOLDER = Path(__file__).parent.resolve()
COLUMNS = ("booking", "guest", "home", "first_night")
PORT, DATABASE = 8440, Path.home() / "arrivals.db"
if "--own" in sys.argv:
    PORT, DATABASE = 8500 + crc32(FOLDER.name.encode()) % 500, FOLDER / "arrivals.db"


def fill():
    """Read the bookings through the connectors and write them into the database."""
    data = sqlite3.connect(DATABASE)
    data.execute(f"CREATE TABLE IF NOT EXISTS arrivals ({', '.join(COLUMNS)})")
    data.execute("DELETE FROM arrivals")
    for connector in (gale_cottages, oakley_cottages, rushby_lets):
        for booking, found in world.BOOKINGS.items():
            if found["home"] in connector.CODES.values():
                row = connector.get_booking(booking)
                data.execute(f"INSERT INTO arrivals ({', '.join(COLUMNS)}) VALUES "
                             f"({', '.join('?' * len(COLUMNS))})",
                             [row[column] for column in COLUMNS])
    data.commit()
    return data


def page(data):
    rows = data.execute(f"SELECT {', '.join(COLUMNS)} FROM arrivals").fetchall()
    return "\n".join("  ".join(f"{value}" for value in row) for row in rows)


class Page(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(f"from {FOLDER.name}\n{page(DATA)}\n".encode("utf-8"))

    def log_message(self, *_):
        pass


if __name__ == "__main__":
    DATA = fill()
    server = HTTPServer(("localhost", PORT), Page)
    print(f"arrivals from {FOLDER.name}: http://localhost:{PORT}", flush=True)
    server.serve_forever()
