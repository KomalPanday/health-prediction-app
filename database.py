import sqlite3

def get_connection():
    return sqlite3.connect("patients.db")


def create_table():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        dob TEXT,
        email TEXT,
        glucose REAL,
        haemoglobin REAL,
        cholesterol REAL,
        remarks TEXT
    )
    """)

    conn.commit()
    conn.close()


def add_patient(name, dob, email, glucose,
                haemoglobin, cholesterol, remarks):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO patients
    (name,dob,email,glucose,haemoglobin,cholesterol,remarks)
    VALUES (?,?,?,?,?,?,?)
    """,
    (
        name,
        dob,
        email,
        glucose,
        haemoglobin,
        cholesterol,
        remarks
    ))

    conn.commit()
    conn.close()


def get_patients():

    conn = get_connection()

    data = conn.execute(
        "SELECT * FROM patients"
    ).fetchall()

    conn.close()

    return data


def update_patient(patient_id, name, email):

    conn = get_connection()

    conn.execute(
        """
        UPDATE patients
        SET name=?, email=?
        WHERE id=?
        """,
        (name, email, patient_id)
    )

    conn.commit()
    conn.close()


def delete_patient(patient_id):

    conn = get_connection()

    conn.execute(
        "DELETE FROM patients WHERE id=?",
        (patient_id,)
    )

    conn.commit()
    conn.close()