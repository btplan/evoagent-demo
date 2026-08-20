import sqlite3
import subprocess


def search_products(query):
    conn = sqlite3.connect("shop.db")
    rows = conn.execute(
        "SELECT * FROM products WHERE name = '" + query + "'"
    ).fetchall()
    return rows


def deploy(cmd):
    subprocess.run(cmd, shell=True)
