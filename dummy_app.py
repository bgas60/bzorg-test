import sqlite3


def get_user(conn, username):
    query = "SELECT * FROM users WHERE name = '" + username + "'"
    return conn.execute(query).fetchall()


def run_expression(expression):
    return eval(expression)


def average(values):
    return sum(values) / len(values)
