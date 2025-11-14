import streamlit as st
from operation import add_book, get_books,search_book,delete_book,update_book
from db import get_connection

st.title("📚 Library Management System")

menu = ["Add Book", "View Books", "Search Book", "Delete Book","Update Book"]
choice = st.sidebar.selectbox("Menu", menu)


if choice == "Add Book":
    st.header("➕ Add New Book")
    title = st.text_input("Book Title")
    author = st.text_input("Author Name")
    qty = st.number_input("Quantity", min_value=1)

    if st.button("Add Book"):
        add_book(title, author, qty)
        st.success("Book added successfully!")

elif choice == "View Books":
    st.header("📖 All Books")
    st.dataframe(get_books())
elif choice == "Search Book":
    st.header("🔍 Search Book")
    title = st.text_input("Enter book title to search")

    if st.button("Search"):
        results = search_book(title)
        if results.empty:
            st.warning("No books found!")
        else:
            st.dataframe(results)
elif choice == "Delete Book":
    st.header("❌ Delete Book")

    book_id = st.number_input("Enter Book ID to delete", min_value=1)

    if st.button("Delete"):
        if delete_book(book_id):
            st.success("Book deleted successfully!")
        else:
            st.error("Error deleting book!")


# ================================
# ✏️ UPDATE BOOK
# ================================
elif choice == "Update Book":
    st.header("✏️ Update Book")

    book_id = st.number_input("Enter Book ID to update", min_value=1)

    if st.button("Fetch Book Details"):
        con = get_connection()
        cursor = con.cursor()
        cursor.execute("SELECT * FROM books WHERE book_id = %s", (book_id,))
        book = cursor.fetchone()
        con.close()

        if book:
            # Store book details in session_state
            st.session_state["book_data"] = book
        else:
            st.error("Book ID not found!")


    # If data exists, show update form
    if "book_data" in st.session_state:
        book = st.session_state["book_data"]

        new_title = st.text_input("Title", value=book[1], key="utitle")
        new_author = st.text_input("Author", value=book[2], key="uauthor")
        new_qty = st.number_input("Quantity", min_value=1, value=book[3], key="uqty")

        if st.button("Update Book"):
            update_book(book_id, new_title, new_author, new_qty)
            st.success("Book updated successfully!")

            # Refresh
            del st.session_state["book_data"]
