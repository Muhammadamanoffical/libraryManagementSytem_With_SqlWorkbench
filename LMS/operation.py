from db import get_connection

# Add a Book
def add_book(title, author, qty):
    con = get_connection()
    cursor = con.cursor()
    cursor.execute("INSERT INTO books (title, author, qty) VALUES (%s, %s, %s)",
                   (title, author, qty))
    con.commit()
    con.close()
# View all Books
import pandas as pd

def get_books():
    con = get_connection()
    df = pd.read_sql("SELECT * FROM books", con)
    con.close()
    return df

# Search Book by Title
def search_book(title):
    con = get_connection()
    query = "SELECT * FROM books WHERE title LIKE %s"
    df = pd.read_sql(query, con, params=(f"%{title}%",))
    con.close()
    return df

# ❌ Delete Book by ID
def delete_book(book_id):
    con = get_connection()
    cursor = con.cursor()
    cursor.execute("DELETE FROM books WHERE book_id = %s", (book_id,))
    con.commit()
    con.close()
    return True
# update function
def update_book(book_id, title, author, qty):
    con = get_connection()
    cursor = con.cursor()
    cursor.execute(
        "UPDATE books SET title=%s, author=%s, qty=%s WHERE book_id=%s",
        (title, author, qty, book_id)
    )
    con.commit()
    con.close()



