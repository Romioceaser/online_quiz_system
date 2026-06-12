from flask import Flask, render_template, request, redirect, url_for, session, flash
import mysql.connector
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "quiz_secret_123"

# ==========================================
# MYSQL CONNECTION CONFIGURATION
# ==========================================
# Change these configuration values to match your local MySQL Server settings
MYSQL_HOST = "localhost"
MYSQL_USER = "root"
MYSQL_PASSWORD = "romio"  # <-- CHANGE THIS TO YOUR MYSQL PASSWORD!
MYSQL_DB = "quiz_system"

def get_db_connection():
    """Returns a connection to the MySQL database."""
    return mysql.connector.connect(
        host=MYSQL_HOST,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        database=MYSQL_DB
    )

def init_db():
    """Initializes tables and inserts starting user/quiz records in MySQL."""
    # 1. Connect to MySQL Server (without DB) to create database if not exists
    try:
        conn = mysql.connector.connect(
            host=MYSQL_HOST,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD
        )
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {MYSQL_DB};")
        conn.commit()
        conn.close()
    except mysql.connector.Error as err:
        print(f"Failed to check/create database: {err}")
        return

    # 2. Connect to the created database and establish tables
    conn = get_db_connection()
    cursor = conn.cursor()

    # Users Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        user_id INT AUTO_INCREMENT PRIMARY KEY,
        username VARCHAR(255) UNIQUE NOT NULL,
        password VARCHAR(255) NOT NULL,
        role VARCHAR(50) NOT NULL,
        security_question VARCHAR(255) NULL,
        security_answer VARCHAR(255) NULL
    );
    """)

    # Ensure security columns exist in users table (migration check for existing databases)
    cursor.execute("SHOW COLUMNS FROM users LIKE 'security_question';")
    if not cursor.fetchone():
        cursor.execute("ALTER TABLE users ADD COLUMN security_question VARCHAR(255) NULL;")
        cursor.execute("ALTER TABLE users ADD COLUMN security_answer VARCHAR(255) NULL;")
        default_ans_hash = generate_password_hash("chennai")
        cursor.execute("UPDATE users SET security_question = 'In what city were you born?', security_answer = %s WHERE security_question IS NULL;", (default_ans_hash,))

    # Questions Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS questions (
        question_id INT AUTO_INCREMENT PRIMARY KEY,
        question_text TEXT NOT NULL,
        option_a VARCHAR(255) NOT NULL,
        option_b VARCHAR(255) NOT NULL,
        option_c VARCHAR(255) NOT NULL,
        option_d VARCHAR(255) NOT NULL,
        correct_option VARCHAR(10) NOT NULL
    );
    """)

    # Scores Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS scores (
        score_id INT AUTO_INCREMENT PRIMARY KEY,
        user_id INT NOT NULL,
        username VARCHAR(255) NOT NULL,
        score INT NOT NULL,
        total_questions INT NOT NULL,
        date_taken VARCHAR(100) NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
    );
    """)

    # Insert default Admin and Student if empty
    cursor.execute("SELECT COUNT(*) FROM users;")
    if cursor.fetchone()[0] == 0:
        admin_hash = generate_password_hash("admin123")
        student_hash = generate_password_hash("student123")
        default_ans_hash = generate_password_hash("chennai")
        cursor.execute("INSERT INTO users (username, password, role, security_question, security_answer) VALUES ('admin', %s, 'admin', 'In what city were you born?', %s);", (admin_hash, default_ans_hash))
        cursor.execute("INSERT INTO users (username, password, role, security_question, security_answer) VALUES ('student', %s, 'student', 'In what city were you born?', %s);", (student_hash, default_ans_hash))

    # Insert sample questions if empty
    cursor.execute("SELECT COUNT(*) FROM questions;")
    if cursor.fetchone()[0] == 0:
        sample_questions = [
            ("What is the correct file extension for Python files?", ".pyt", ".py", ".pyw", ".python", "B"),
            ("Which database is built-in with Python?", "MySQL", "PostgreSQL", "SQLite", "Oracle", "C"),
            ("What keyword is used to define a function in Python?", "func", "define", "function", "def", "D"),
            ("Which of the following is an immutable data structure in Python?", "List", "Dictionary", "Set", "Tuple", "D"),
            ("What is the correct SQL statement to retrieve all records from a table named 'users'?", "SELECT * FROM users;", "GET * FROM users;", "QUERY ALL FROM users;", "RETRIEVE users;", "A")
        ]
        cursor.executemany("""
        INSERT INTO questions (question_text, option_a, option_b, option_c, option_d, correct_option)
        VALUES (%s, %s, %s, %s, %s, %s);
        """, sample_questions)

    conn.commit()
    conn.close()

# ==========================================
# AUTHENTICATION ROUTES
# ==========================================

@app.route("/")
def home():
    if "user_id" in session:
        if session.get("role") == "admin":
            return redirect(url_for("admin_dashboard"))
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if "user_id" in session:
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE username = %s AND role = 'student';", (username,))
        user = cursor.fetchone()
        conn.close()

        if user and check_password_hash(user["password"], password):
            session["user_id"] = user["user_id"]
            session["username"] = user["username"]
            session["role"] = user["role"]
            flash(f"Welcome Student, {user['username']}!", "success")
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid Student username or password.", "danger")

    return render_template("login.html")

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if "user_id" in session:
        if session.get("role") == "admin":
            return redirect(url_for("admin_dashboard"))
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE username = %s AND role = 'admin';", (username,))
        user = cursor.fetchone()
        conn.close()

        if user and check_password_hash(user["password"], password):
            session["user_id"] = user["user_id"]
            session["username"] = user["username"]
            session["role"] = user["role"]
            flash(f"Welcome Administrator, {user['username']}!", "success")
            return redirect(url_for("admin_dashboard"))
        else:
            flash("Invalid Admin username or password.", "danger")

    return render_template("admin_login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        role = request.form.get("role", "student")
        security_question = request.form.get("security_question", "").strip()
        security_answer = request.form.get("security_answer", "").strip()

        if not username or not password or not security_question or not security_answer:
            flash("All fields, including security questions, are required.", "warning")
            return render_template("register.html")

        hashed_password = generate_password_hash(password)
        hashed_answer = generate_password_hash(security_answer.lower()) # Case-insensitive check

        conn = get_db_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("""
                INSERT INTO users (username, password, role, security_question, security_answer) 
                VALUES (%s, %s, %s, %s, %s);
            """, (username, hashed_password, role, security_question, hashed_answer))
            conn.commit()
            flash("Registration successful! You can now log in.", "success")
            if role == "admin":
                return redirect(url_for("admin_login"))
            return redirect(url_for("login"))
        except mysql.connector.Error as err:
            if err.errno == 1062: # Duplicate entry
                flash("Username already exists.", "danger")
            else:
                flash(f"Database error: {err.msg}", "danger")
        finally:
            conn.close()

    return render_template("register.html")

@app.route("/logout")
def logout():
    was_admin = session.get("role") == "admin"
    session.clear()
    flash("You have successfully logged out.", "success")
    if was_admin:
        return redirect(url_for("admin_login"))
    return redirect(url_for("login"))

@app.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():
    if request.method == "POST":
        step = request.form.get("step")
        username = request.form.get("username", "").strip()

        if step == "1":
            if not username:
                flash("Please enter your username.", "warning")
                return render_template("forgot_password.html", step=1)
                
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT username, security_question FROM users WHERE username = %s;", (username,))
            user = cursor.fetchone()
            conn.close()

            if user and user.get("security_question"):
                return render_template("forgot_password.html", step=2, username=username, question=user["security_question"])
            else:
                flash("Username not found or no security question set for this account.", "danger")
                return render_template("forgot_password.html", step=1)

        elif step == "2":
            answer = request.form.get("security_answer", "").strip()
            new_password = request.form.get("new_password", "").strip()

            if not username or not answer or not new_password:
                flash("All fields are required.", "warning")
                return render_template("forgot_password.html", step=1)

            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM users WHERE username = %s;", (username,))
            user = cursor.fetchone()

            if user and user.get("security_answer") and check_password_hash(user["security_answer"], answer.lower()):
                hashed_password = generate_password_hash(new_password)
                cursor.execute("UPDATE users SET password = %s WHERE username = %s;", (hashed_password, username))
                conn.commit()
                conn.close()
                flash("Password reset successfully! You can now log in.", "success")
                if user["role"] == "admin":
                    return redirect(url_for("admin_login"))
                return redirect(url_for("login"))
            else:
                conn.close()
                flash("Incorrect answer to the security question.", "danger")
                return render_template("forgot_password.html", step=2, username=username, question=user["security_question"] if user else "")

    return render_template("forgot_password.html", step=1)

# ==========================================
# STUDENT DASHBOARD & QUIZ
# ==========================================

@app.route("/dashboard")
def dashboard():
    # Security check: verify logged in and is a student
    if "user_id" not in session or session.get("role") != "student":
        flash("Access denied. Please log in as student.", "danger")
        return redirect(url_for("login"))

    user_id = session["user_id"]
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Get all score logs
    cursor.execute("SELECT score, total_questions, date_taken FROM scores WHERE user_id = %s ORDER BY date_taken DESC;", (user_id,))
    attempts = cursor.fetchall()
    conn.close()
    
    total_attempts = len(attempts)
    avg_pct = 0.0
    highest_score = 0
    
    if total_attempts > 0:
        total_score_pct = sum((r["score"] / r["total_questions"]) * 100 for r in attempts)
        avg_pct = total_score_pct / total_attempts
        highest_score = max((r["score"] / r["total_questions"]) * 100 for r in attempts)
        
    return render_template("student_dashboard.html", 
                           attempts=attempts, 
                           total_attempts=total_attempts, 
                           avg_pct=round(avg_pct, 1),
                           highest_score=round(highest_score, 1))

@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    # Security check: verify logged in and is student
    if "user_id" not in session or session.get("role") != "student":
        flash("Access denied.", "danger")
        return redirect(url_for("login"))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == "POST":
        cursor.execute("SELECT * FROM questions;")
        questions = cursor.fetchall()
        
        score = 0
        total = len(questions)
        
        # Match answers
        for q in questions:
            q_id = str(q["question_id"])
            selected_option = request.form.get(f"question_{q_id}")
            if selected_option == q["correct_option"]:
                score += 1

        # Write score
        now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute("INSERT INTO scores (user_id, username, score, total_questions, date_taken) VALUES (%s, %s, %s, %s, %s);", 
                       (session["user_id"], session["username"], score, total, now_str))
        conn.commit()
        conn.close()

        percentage = (score / total) * 100
        flash(f"Quiz completed! You scored {score}/{total} ({percentage:.1f}%)", "success")
        return redirect(url_for("dashboard"))

    # Render quiz form
    cursor.execute("SELECT * FROM questions;")
    questions = cursor.fetchall()
    conn.close()

    return render_template("quiz.html", questions=questions)

@app.route("/leaderboard")
def leaderboard():
    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT username, score, total_questions, 
               (score / total_questions * 100) as percentage,
               date_taken
        FROM scores
        ORDER BY percentage DESC, score DESC
        LIMIT 10;
    """)
    records = cursor.fetchall()
    conn.close()
    return render_template("leaderboard.html", leaderboard=records)

# ==========================================
# ADMIN DASHBOARD & QUESTION CRUD
# ==========================================

@app.route("/admin/dashboard")
def admin_dashboard():
    # Security check: verify logged in and is admin
    if "user_id" not in session or session.get("role") != "admin":
        flash("Access denied. Please log in as admin.", "danger")
        return redirect(url_for("admin_login"))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Get questions
    cursor.execute("SELECT * FROM questions;")
    questions = cursor.fetchall()

    # Get student score records with usernames
    cursor.execute("""
        SELECT score_id, username, score, total_questions, date_taken
        FROM scores
        ORDER BY date_taken DESC;
    """)
    scores = cursor.fetchall()
    
    # Get all registered student users list
    cursor.execute("SELECT user_id, username FROM users WHERE role = 'student';")
    students = cursor.fetchall()
    
    # Get total student count
    cursor.execute("SELECT COUNT(*) as count FROM users WHERE role = 'student';")
    total_students = cursor.fetchone()["count"]
    
    # Get total quiz count
    cursor.execute("SELECT COUNT(*) as count FROM scores;")
    total_quizzes_taken = cursor.fetchone()["count"]

    conn.close()
    return render_template("admin_dashboard.html", 
                           questions=questions, 
                           scores=scores, 
                           students=students,
                           total_students=total_students, 
                           total_quizzes_taken=total_quizzes_taken,
                           total_questions=len(questions))

@app.route("/admin/question/add", methods=["GET", "POST"])
def add_question():
    if "user_id" not in session or session.get("role") != "admin":
        return redirect(url_for("admin_login"))

    if request.method == "POST":
        q_text = request.form.get("question_text", "").strip()
        opt_a = request.form.get("option_a", "").strip()
        opt_b = request.form.get("option_b", "").strip()
        opt_c = request.form.get("option_c", "").strip()
        opt_d = request.form.get("option_d", "").strip()
        correct = request.form.get("correct_option", "").upper()

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO questions (question_text, option_a, option_b, option_c, option_d, correct_option)
            VALUES (%s, %s, %s, %s, %s, %s);
        """, (q_text, opt_a, opt_b, opt_c, opt_d, correct))
        conn.commit()
        conn.close()
        
        flash("Question added successfully!", "success")
        return redirect(url_for("admin_dashboard"))

    return render_template("admin_question.html", action="Add", q=None)

@app.route("/admin/question/edit/<int:q_id>", methods=["GET", "POST"])
def edit_question(q_id):
    if "user_id" not in session or session.get("role") != "admin":
        return redirect(url_for("admin_login"))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("SELECT * FROM questions WHERE question_id = %s;", (q_id,))
    q = cursor.fetchone()

    if request.method == "POST":
        q_text = request.form.get("question_text", "").strip()
        opt_a = request.form.get("option_a", "").strip()
        opt_b = request.form.get("option_b", "").strip()
        opt_c = request.form.get("option_c", "").strip()
        opt_d = request.form.get("option_d", "").strip()
        correct = request.form.get("correct_option", "").upper()

        conn_write = get_db_connection()
        cursor_write = conn_write.cursor()
        cursor_write.execute("""
            UPDATE questions
            SET question_text = %s, option_a = %s, option_b = %s, option_c = %s, option_d = %s, correct_option = %s
            WHERE question_id = %s;
        """, (q_text, opt_a, opt_b, opt_c, opt_d, correct, q_id))
        conn_write.commit()
        conn_write.close()
        
        flash("Question updated successfully!", "success")
        return redirect(url_for("admin_dashboard"))

    conn.close()
    return render_template("admin_question.html", action="Edit", q=q)

@app.route("/admin/question/delete/<int:q_id>", methods=["POST"])
def delete_question(q_id):
    if "user_id" not in session or session.get("role") != "admin":
        return redirect(url_for("admin_login"))

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM questions WHERE question_id = %s;", (q_id,))
    conn.commit()
    conn.close()
    
    flash("Question deleted successfully.", "success")
    return redirect(url_for("admin_dashboard"))

@app.route("/admin/student/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    if "user_id" not in session or session.get("role") != "admin":
        return redirect(url_for("admin_login"))

    conn = get_db_connection()
    cursor = conn.cursor()
    # Delete from users table (cascading deletes scores records automatically)
    cursor.execute("DELETE FROM users WHERE user_id = %s AND role = 'student';", (student_id,))
    conn.commit()
    conn.close()
    
    flash("Student account and all associated scores deleted successfully.", "success")
    return redirect(url_for("admin_dashboard"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
