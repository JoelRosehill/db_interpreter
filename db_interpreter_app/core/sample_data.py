"""Sample schema and rows for the default study database.

The app is meant to be opened and practised on immediately, so a fresh install
gets a small relational schema that supports joins, aggregates, NULL handling
and constraint practice. Existing databases are never touched.
"""

SAMPLE_SCHEMA = """
PRAGMA foreign_keys = ON;

CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    city TEXT NOT NULL,
    enrolled_on TEXT NOT NULL
);

CREATE TABLE courses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    credits INTEGER NOT NULL CHECK (credits BETWEEN 1 AND 30),
    teacher TEXT NOT NULL
);

CREATE TABLE enrolments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL REFERENCES students(id),
    course_id INTEGER NOT NULL REFERENCES courses(id),
    grade INTEGER CHECK (grade BETWEEN 0 AND 100),
    UNIQUE (student_id, course_id)
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer TEXT NOT NULL,
    ordered_on TEXT NOT NULL,
    total_cents INTEGER NOT NULL CHECK (total_cents >= 0)
);

CREATE TABLE order_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER NOT NULL REFERENCES orders(id),
    product TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_cents INTEGER NOT NULL CHECK (unit_cents >= 0)
);
"""

STUDENTS = [
    ("Anna Berzina", "Riga", "2025-09-01"),
    ("Janis Ozols", "Riga", "2025-09-01"),
    ("Marta Kalnina", "Liepaja", "2025-09-01"),
    ("Karlis Zarins", "Daugavpils", "2025-09-02"),
    ("Elina Ozola", "Riga", "2025-09-02"),
    ("Peteris Lapsa", "Ventspils", "2025-09-03"),
]

COURSES = [
    ("Database Systems", 4, "A. Liepa"),
    ("Web Development", 3, "J. Kalns"),
    ("Algorithms", 5, "I. Ozols"),
    ("Data Visualisation", 2, "M. Berzina"),
]

ENROLMENTS = [
    (1, 1, 88),
    (1, 2, 92),
    (2, 1, 75),
    (2, 3, None),
    (3, 2, 81),
    (3, 4, 95),
    (4, 1, None),
    (4, 3, 64),
    (5, 2, 89),
    (5, 4, 78),
    (6, 3, 71),
]

ORDERS = [
    (1, "Anna Berzina", "2025-10-02", 4590),
    (2, "Janis Ozols", "2025-10-03", 1299),
    (3, "Marta Kalnina", "2025-10-05", 9300),
    (4, "Anna Berzina", "2025-10-07", 2200),
    (5, "Karlis Zarins", "2025-10-08", 599),
    (6, "Elina Ozola", "2025-10-09", 3400),
]

ORDER_ITEMS = [
    (1, "Mechanical Keyboard", 1, 4590),
    (2, "USB Hub", 1, 1299),
    (3, "Monitor Stand", 2, 1900),
    (3, "Cable Pack", 3, 1000),
    (3, "Desk Lamp", 1, 2500),
    (4, "Mouse Pad", 2, 1100),
    (5, "Cable Pack", 1, 599),
    (6, "Webcam", 1, 3400),
]


def ensure_sample_schema(cursor, connection):
    """Create and fill the sample schema when the database has no tables.

    Returns True when the schema was created, False when it already existed.
    """
    cursor.execute(
        "SELECT name FROM sqlite_master "
        "WHERE type = 'table' AND name NOT LIKE 'sqlite_%' LIMIT 1;"
    )
    if cursor.fetchone():
        return False

    cursor.executescript(SAMPLE_SCHEMA)

    cursor.executemany(
        "INSERT INTO students (name, city, enrolled_on) VALUES (?, ?, ?);",
        STUDENTS,
    )
    cursor.executemany(
        "INSERT INTO courses (title, credits, teacher) VALUES (?, ?, ?);",
        COURSES,
    )
    cursor.executemany(
        "INSERT INTO enrolments (student_id, course_id, grade) VALUES (?, ?, ?);",
        ENROLMENTS,
    )
    cursor.executemany(
        "INSERT INTO orders (id, customer, ordered_on, total_cents) VALUES (?, ?, ?, ?);",
        ORDERS,
    )
    cursor.executemany(
        "INSERT INTO order_items (order_id, product, quantity, unit_cents) "
        "VALUES (?, ?, ?, ?);",
        ORDER_ITEMS,
    )

    connection.commit()
    return True
