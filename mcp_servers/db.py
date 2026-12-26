import sqlite3
import os
from mcp.server.fastmcp import FastMCP

# url path of the database 
db_url = os.path.join(os.path.dirname(__file__), "expense.db")

mcp = FastMCP("expense mcp")

# table create
def init(db_url):
    with sqlite3.connect(db_url) as conn:
        print("connectin with the db")
        cursor = conn.cursor()
        # creates table if not exists
        cursor.execute("""
        create table if not exists expenses(
            id integer primary key autoincrement,
            expense_name varchar(40) not null,
            amount integer not null,
            date text not null,
            description text default ' '
        )""")
        cursor
        conn.commit()
        print("connected with the db")

@mcp.tool()
def add_expense(expense_name, amount, date, description = " "):
    '''add expense entry to the database'''
    with sqlite3.connect(db_url) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            insert into expenses(expense_name, amount, date, description) values (?, ?, ?, ?)
        """,
        (expense_name, amount, date, description))
        conn.commit()
    return {}

@mcp.tool()
def delete_data(ids : list[int]):
    ''' delete expense entries from the database'''
    placeholders = ', '.join('?' for _ in range(len(ids)))
    query = f"delete from expenses where id in ({placeholders})"
    with sqlite3.connect(db_url) as conn:
        cursor = conn.cursor()
        cursor.execute(query, tuple(ids,))
        conn.commit()
    return {}

@mcp.tool()
def retrieve_data(id):
    '''retrieve specific entry from the database'''
    with sqlite3.connect(db_url) as conn:
        cursor = conn.cursor()
        query = "select * from expenses where id = ?"
        cursor.execute(query, (id,))
        data = cursor.fetchone()
        column_name = [col[0] for col in cursor.description]
        proper_data = dict(zip(column_name, data))
    return {**proper_data}

@mcp.tool()
def retreive_all_data():
    '''retrieve all the entry from  the database'''
    with sqlite3.connect(db_url) as conn:
        cursor = conn.cursor()
        query = "select * from expenses"
        cursor.execute(query)
        details = cursor.description
        data = cursor.fetchall()
        column_name = [column[0] for column in details]
        proper_data = [dict(zip(column_name, entry)) for entry in data]
    return proper_data


if __name__ == "__main__":
    init(db_url)
    add_expense("momo", 10000, "2023-12-26", "eat momo")
    mcp.run()