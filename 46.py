import sqlite3


def main() -> None:
    # Use an in-memory SQLite database so no leftover files are created
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row  # Access columns by name

    with conn:
        conn.execute(
            """
            CREATE TABLE books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                price REAL NOT NULL,
                stock INTEGER NOT NULL
            )
            """
        )

        # Parameterized batch insert (prevents SQL injection)
        sample_books = [
            ("Fluent Python", "Luciano Ramalho", 45.50, 12),
            ("Effective Python", "Brett Slatkin", 38.00, 7),
            ("Clean Code", "Robert C. Martin", 42.00, 0),
            ("Python Cookbook", "David Beazley", 49.99, 5),
        ]
        conn.executemany(
            "INSERT INTO books (title, author, price, stock) VALUES (?, ?, ?, ?)",
            sample_books,
        )

        # Update stock inside transaction
        conn.execute(
            "UPDATE books SET stock = stock + 4 WHERE title = ?",
            ("Clean Code",),
        )

    print("--- In-Stock Books Sorted by Price ---")
    cursor = conn.execute(
        "SELECT id, title, author, price, stock FROM books WHERE stock > 0 ORDER BY price DESC"
    )
    for row in cursor.fetchall():
        print(
            f"  #{row['id']} | {row['title']} by {row['author']} "
            f"- ${row['price']:.2f} ({row['stock']} left)"
        )

    # Aggregation query
    summary = conn.execute(
        "SELECT COUNT(*) AS total_titles, SUM(stock) AS total_units, ROUND(AVG(price), 2) AS avg_price FROM books"
    ).fetchone()
    print("\n--- Inventory Summary ---")
    print(
        f"Titles: {summary['total_titles']}, "
        f"Total Units: {summary['total_units']}, "
        f"Avg Price: ${summary['avg_price']}"
    )

    conn.close()


if __name__ == "__main__":
    main()
