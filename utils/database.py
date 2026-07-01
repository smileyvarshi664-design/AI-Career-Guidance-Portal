import sqlite3
import os

# =====================================
# Database Path
# =====================================

DB_FOLDER = "database"
DB_NAME = os.path.join(DB_FOLDER, "career_portal.db")

os.makedirs(DB_FOLDER, exist_ok=True)


# =====================================
# Database Connection
# =====================================

def get_connection():
    return sqlite3.connect(DB_NAME)


# =====================================
# Create Tables
# =====================================

def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    # -------------------------------
    # Users
    # -------------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT,

        email TEXT UNIQUE,

        password TEXT,

        role TEXT DEFAULT 'Student'

    )
    """)

    # -------------------------------
    # Resume Upload
    # -------------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS resumes(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_email TEXT,

        file_name TEXT,

        upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)

    # -------------------------------
    # Resume Analysis
    # -------------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS analysis(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_email TEXT,

        resume_score INTEGER,

        ats_score INTEGER,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)

    # -------------------------------
    # Mock Interview
    # -------------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS interviews(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_email TEXT,

        interview_score INTEGER,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)

    # -------------------------------
    # Certificate Verification
    # -------------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS certificates(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_email TEXT,

        certificate_name TEXT,

        verified TEXT,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)

    conn.commit()
    conn.close()


# =====================================
# Register User
# =====================================

def register_user(name, email, password):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute(

            "INSERT INTO users(name,email,password) VALUES(?,?,?)",

            (name, email, password)

        )

        conn.commit()

        return True

    except sqlite3.IntegrityError:

        return False

    finally:

        conn.close()


# =====================================
# Login User
# =====================================

def login_user(email, password):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(

        "SELECT * FROM users WHERE email=? AND password=?",

        (email, password)

    )

    user = cursor.fetchone()

    conn.close()

    return user


# =====================================
# Save Resume Upload
# =====================================

def save_resume(user_email, file_name):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(

        "INSERT INTO resumes(user_email,file_name) VALUES(?,?)",

        (user_email, file_name)

    )

    conn.commit()

    conn.close()


# =====================================
# Save Resume Analysis
# =====================================

def save_analysis(user_email, resume_score, ats_score):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(

        """
        INSERT INTO analysis(
        user_email,
        resume_score,
        ats_score
        )

        VALUES(?,?,?)

        """,

        (

            user_email,

            resume_score,

            ats_score

        )

    )

    conn.commit()

    conn.close()


# =====================================
# Save Interview Score
# =====================================

def save_interview(user_email, interview_score):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(

        """
        INSERT INTO interviews(
        user_email,
        interview_score
        )

        VALUES(?,?)

        """,

        (

            user_email,

            interview_score

        )

    )

    conn.commit()

    conn.close()


# =====================================
# Save Certificate
# =====================================

def save_certificate(user_email, certificate_name, verified):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(

        """
        INSERT INTO certificates(
        user_email,
        certificate_name,
        verified
        )

        VALUES(?,?,?)

        """,

        (

            user_email,

            certificate_name,

            verified

        )

    )

    conn.commit()

    conn.close()


# =====================================
# Dashboard Statistics
# =====================================

def total_users():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM users")

    count = cursor.fetchone()[0]

    conn.close()

    return count


def total_resumes():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM resumes")

    count = cursor.fetchone()[0]

    conn.close()

    return count


def total_interviews():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM interviews")

    count = cursor.fetchone()[0]

    conn.close()

    return count


def average_resume_score():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT AVG(resume_score) FROM analysis")

    score = cursor.fetchone()[0]

    conn.close()

    return round(score, 2) if score else 0


def average_ats_score():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT AVG(ats_score) FROM analysis")

    score = cursor.fetchone()[0]

    conn.close()

    return round(score, 2) if score else 0


def average_interview_score():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT AVG(interview_score) FROM interviews")

    score = cursor.fetchone()[0]

    conn.close()

    return round(score, 2) if score else 0