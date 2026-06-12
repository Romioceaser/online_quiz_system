import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import sys

def set_cell_background(cell, fill_hex):
    """Sets background color of a table cell."""
    tcPr = cell._element.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def create_report():
    doc = docx.Document()

    # Page Setup - Margins (1 inch)
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Style Formatting Helper
    def set_font(run, font_name="Times New Roman", size_pt=12, bold=False, italic=False, color_rgb=None):
        run.font.name = font_name
        run.font.size = Pt(size_pt)
        run.bold = bold
        run.italic = italic
        if color_rgb:
            run.font.color.rgb = color_rgb

    def add_para(text="", align=WD_ALIGN_PARAGRAPH.LEFT, space_after=12, line_spacing=1.5):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = line_spacing
        if text:
            run = p.add_run(text)
            set_font(run)
        return p

    def add_para_styled(text="", align=WD_ALIGN_PARAGRAPH.LEFT, space_after=12, line_spacing=1.5, bold=False, italic=False):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = line_spacing
        if text:
            run = p.add_run(text)
            set_font(run, bold=bold, italic=italic)
        return p

    def add_heading_1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        set_font(run, size_pt=16, bold=True, color_rgb=RGBColor(0, 0, 0))
        return p

    def add_heading_2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        set_font(run, size_pt=14, bold=True, color_rgb=RGBColor(0, 0, 0))
        return p

    # ---------------------------------------------------------------------------
    # COVER PAGE
    # ---------------------------------------------------------------------------
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(18)
    run = p.add_run("ACADEMIC MINI PROJECT REPORT")
    set_font(run, size_pt=18, bold=True)

    # Space
    for _ in range(3):
        add_para(align=WD_ALIGN_PARAGRAPH.CENTER)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("WEB-BASED ONLINE QUIZ SYSTEM USING PYTHON, FLASK AND MYSQL")
    set_font(run, size_pt=16, bold=True)

    for _ in range(4):
        add_para(align=WD_ALIGN_PARAGRAPH.CENTER)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Submitted in partial fulfillment of the requirements for the award of degree of")
    set_font(run, italic=True)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("BACHELOR OF COMPUTER APPLICATIONS / COMPUTER SCIENCE")
    set_font(run, bold=True)

    for _ in range(3):
        add_para(align=WD_ALIGN_PARAGRAPH.CENTER)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("DEVELOPED BY:")
    set_font(run, bold=True)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("[STUDENT NAME]\nRegister Number: [REGISTER NUMBER]")
    set_font(run, size_pt=13, bold=True)

    for _ in range(4):
        add_para(align=WD_ALIGN_PARAGRAPH.CENTER)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("DEPARTMENT OF COMPUTER SCIENCE\n[UNIVERSITY/COLLEGE NAME]\nACADEMIC YEAR: 2025 - 2026")
    set_font(run, bold=True)

    doc.add_page_break()

    # ---------------------------------------------------------------------------
    # TABLE OF CONTENTS
    # ---------------------------------------------------------------------------
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("TABLE OF CONTENTS")
    set_font(run, size_pt=16, bold=True)
    doc.add_paragraph().paragraph_format.space_after = Pt(24)

    toc_items = [
        ("1. About Python", "3"),
        ("2. About SQL", "5"),
        ("3. Abstract", "7"),
        ("4. Objective", "8"),
        ("5. About the Project", "9"),
        ("6. System Requirements", "11"),
        ("7. Implementation", "12"),
        ("8. Output / Screenshots", "15"),
        ("9. Conclusion", "19"),
        ("10. References", "20")
    ]

    for item, page in toc_items:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(8)
        run1 = p.add_run(item.ljust(60, '.'))
        set_font(run1)
        run2 = p.add_run(page)
        set_font(run2)

    doc.add_page_break()

    # ---------------------------------------------------------------------------
    # 1. ABOUT PYTHON
    # ---------------------------------------------------------------------------
    add_heading_1("1. About Python")
    
    add_para(
        "Python is a high-level, interpreted, general-purpose programming language that has gained massive "
        "popularity worldwide due to its clear syntax, readability, and versatile features. Originally "
        "created by Guido van Rossum and released in 1991, Python's design philosophy emphasizes code readability, "
        "which allows programmers to express concepts in fewer lines of code compared to other programming languages like "
        "Java or C++. It supports multiple programming paradigms, including structured, object-oriented, and "
        "functional programming. Because it is interpreted, Python runs code line-by-line, which simplifies debugging "
        "and rapid prototyping, making it an excellent learning environment for students and a productive tool for developers."
    )

    add_heading_2("Features of Python")

    features = [
        ("Simple and Easy to Learn: ", "Python's syntax is highly readable and resembles plain English. This eliminates brackets, complex semicolons, and syntax boilerplate, lowering the barrier to entry."),
        ("Interpreted Language: ", "Python code is executed line-by-line by an interpreter. This means there is no separate compilation step, making testing, code tracing, and execution straightforward."),
        ("Platform Independent (Portable): ", "Python runs on various operating systems including Windows, macOS, Linux, and Unix without needing source modifications, ensuring code portability."),
        ("Rich Library Support: ", "Python boasts a massive ecosystem of standard and third-party libraries (e.g., Flask, Django, Pandas, NumPy, Matplotlib) that allow developers to complete complex projects without writing everything from scratch."),
        ("Dynamically Typed: ", "Variable data types do not need to be declared explicitly. The interpreter automatically binds variable types during runtime, accelerating the drafting process."),
        ("Extensible and Integrable: ", "Python can easily invoke libraries written in C, C++, or Java, allowing developers to integrate legacy code modules or improve CPU-heavy operations.")
    ]

    for title, desc in features:
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(8)
        run_title = p.add_run(title)
        set_font(run_title, bold=True)
        run_desc = p.add_run(desc)
        set_font(run_desc)

    add_heading_2("Applications of Python")
    
    add_para(
        "Python is used across diverse sectors and industries. Some of its most prominent applications include:\n"
        "• Web Development: Using frameworks like Flask, Django, and FastAPI to construct robust, database-driven web portals.\n"
        "• Data Analytics & Science: Analyzing datasets using libraries like Pandas, NumPy, and SciPy.\n"
        "• Machine Learning & AI: Building artificial intelligence models using TensorFlow, PyTorch, and Scikit-Learn.\n"
        "• Automation & Scripting: Automating system tasks, file operations, web scraping, and database migrations.\n"
        "• Software Testing: Conducting automated test suites using frameworks like PyTest and Selenium."
    )

    doc.add_page_break()

    # ---------------------------------------------------------------------------
    # 2. ABOUT SQL
    # ---------------------------------------------------------------------------
    add_heading_1("2. About SQL")

    add_para(
        "SQL (Structured Query Language) is the standard programming language designed specifically for managing, "
        "querying, and manipulating data stored within Relational Database Management Systems (RDBMS). Originally "
        "developed at IBM in the 1970s, SQL has become the global standard for database operations. A relational database "
        "organizes data in structured rows and columns (known as tables) and maintains relationships between these tables using "
        "primary and foreign keys. MySQL is one of the most widely used open-source relational database engines, known "
        "for its speed, reliability, and security. In this project, MySQL acts as the persistent storage layer."
    )

    add_heading_2("Common SQL Command Categories")

    add_para(
        "SQL commands are categorized into different language subsets based on their operational scope:\n"
        "1. DDL (Data Definition Language): Used to define or alter database schema structures. Examples include CREATE TABLE, ALTER TABLE, and DROP TABLE.\n"
        "2. DML (Data Manipulation Language): Used to manipulate data records. Examples include INSERT, UPDATE, and DELETE.\n"
        "3. DQL (Data Query Language): Used to fetch and display records. The SELECT statement is the primary query tool.\n"
        "4. DCL (Data Control Language): Used to manage access permissions. Examples include GRANT and REVOKE."
    )

    add_heading_2("The Role of MySQL in this Project")
    add_para(
        "In our Online Quiz System, MySQL serves as the central data storage engine. Whenever a student logs in, "
        "completes a quiz, or when an administrator edits questions, the Python Flask backend establishes a database connection, "
        "constructs a query, and executes the transaction against MySQL. Using MySQL allows the system to permanently record "
        "user profiles, score sheets, and quiz questions, ensuring that data is persisted even after the Python application is closed."
    )

    doc.add_page_break()

    # ---------------------------------------------------------------------------
    # 3. ABSTRACT
    # ---------------------------------------------------------------------------
    add_heading_1("3. Abstract")

    add_para(
        "The Web-Based Online Quiz System is an interactive, database-driven application developed to automate and "
        "simplify student academic evaluations. Using a Python Flask backend paired with a local MySQL server, the application "
        "creates a structured platform for role-based evaluations. \n\n"
        "The system separates user access into two portals: the Student Portal, which allows students to attempt quizzes, "
        "view their score histories, and check their ranks on a dynamic leaderboard; and the Admin Portal, which provides "
        "administrators with tools to manage quiz questions (Create, Read, Update, Delete) and audit student score reports. "
        "The database is structured to enforce data integrity constraints, such as cascading deletions to clear score reports "
        "if a user profile is deleted. The front-end interface is built using clean HTML5 templates and a custom styling sheet "
        "to deliver a user-friendly, responsive experience that fits standard academic laboratory guidelines."
    )

    doc.add_page_break()

    # ---------------------------------------------------------------------------
    # 4. OBJECTIVE
    # ---------------------------------------------------------------------------
    add_heading_1("4. Objective")

    objectives = [
        ("Learning Web Development with Python: ", "To understand the Model-View-Controller (MVC) design pattern using the Flask web framework, coordinating server routing, variables, and HTML rendering."),
        ("Understanding Database Connectivity: ", "To master Python database connectivity by implementing driver connection scripts using `mysql.connector` to run SQL commands programmatically."),
        ("Implementing SQL CRUD Operations: ", "To develop practical experience executing standard SQL statements, including inserting new questions, reading student scores, updating question details, and deleting records."),
        ("Enforcing Relational Integrity: ", "To understand relational schemas by creating multiple linked tables (users, questions, scores) using foreign key relationships and cascade rules."),
        ("Developing User Authorization: ", "To construct secure session-based portals that identify user roles (Admin vs. Student) and restrict page routes accordingly.")
    ]

    for title, desc in objectives:
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(8)
        run_title = p.add_run(title)
        set_font(run_title, bold=True)
        run_desc = p.add_run(desc)
        set_font(run_desc)

    doc.add_page_break()

    # ---------------------------------------------------------------------------
    # 5. ABOUT THE PROJECT
    # ---------------------------------------------------------------------------
    add_heading_1("5. About the Project")

    add_para("Project Name: Web-Based Online Quiz System")

    add_heading_2("Problem Statement")
    add_para(
        "Traditional classroom assessments require significant administrative effort, including formatting paper question "
        "sheets, manual grading, and manual record keeping. These manual processes can introduce errors, delay feedback to "
        "students, and make performance tracking over time difficult. "
        "This project addresses these challenges by automating the evaluation process. It provides students with "
        "immediate feedback and provides administrators with a centralized dashboard to manage questions and audit records."
    )

    add_heading_2("Project Modules")
    add_para(
        "The system is divided into three primary modules:\n\n"
        "1. Authentication Module: Manages student registration and separates student and admin logins. Students "
        "are validated against users with the 'student' role, while admins are validated against users with the 'admin' role.\n\n"
        "2. Student Dashboard: Allows students to attempt evaluations. When a student submits a quiz, the system automatically "
        "grades their responses, logs the score to the database, and updates the public leaderboard.\n\n"
        "3. Admin Management Panel: Provides tools for database CRUD operations. Admins can view, add, edit, and delete questions "
        "in the database pool, and audit all student score reports."
    )

    doc.add_page_break()

    # ---------------------------------------------------------------------------
    # 6. SYSTEM REQUIREMENTS
    # ---------------------------------------------------------------------------
    add_heading_1("6. System Requirements")

    add_heading_2("Hardware Requirements")
    hardware = [
        ("Processor: ", "Intel Core i3 / AMD Ryzen 3 or higher"),
        ("RAM: ", "4 GB minimum"),
        ("Hard Disk: ", "100 MB free space (minimal application footprint)")
    ]
    for key, val in hardware:
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(8)
        r1 = p.add_run(key)
        set_font(r1, bold=True)
        r2 = p.add_run(val)
        set_font(r2)

    add_heading_2("Software Requirements")
    software = [
        ("Operating System: ", "Windows 10/11, macOS, or Linux"),
        ("Programming Language: ", "Python 3.x"),
        ("Database Server: ", "MySQL Server (v8.0 or higher)"),
        ("Database Client GUI: ", "MySQL Workbench"),
        ("Web Framework: ", "Flask (Python library)"),
        ("Database Connector: ", "mysql-connector-python"),
        ("Development IDE: ", "Visual Studio Code / PyCharm")
    ]
    for key, val in software:
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(8)
        r1 = p.add_run(key)
        set_font(r1, bold=True)
        r2 = p.add_run(val)
        set_font(r2)

    doc.add_page_break()

    # ---------------------------------------------------------------------------
    # 7. IMPLEMENTATION
    # ---------------------------------------------------------------------------
    add_heading_1("7. Implementation")

    add_heading_2("Database Design")
    add_para(
        "The relational database schema is named 'quiz_system'. It consists of three normalized tables. "
        "Below is the structure of each table:"
    )

    # Tables Info
    tables_data = [
        ("users Table (Stores user profile metadata)", [
            ("user_id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique identifier"),
            ("username", "VARCHAR(255)", "UNIQUE, NOT NULL", "Unique login credential"),
            ("password", "VARCHAR(255)", "NOT NULL", "Password"),
            ("role", "VARCHAR(50)", "NOT NULL", "Role (admin or student)"),
            ("security_question", "VARCHAR(255)", "NULL", "Password recovery question"),
            ("security_answer", "VARCHAR(255)", "NULL", "Hashed password recovery answer")
        ]),
        ("questions Table (Stores active questions)", [
            ("question_id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique identifier"),
            ("question_text", "TEXT", "NOT NULL", "The question text"),
            ("option_a", "VARCHAR(255)", "NOT NULL", "Option A"),
            ("option_b", "VARCHAR(255)", "NOT NULL", "Option B"),
            ("option_c", "VARCHAR(255)", "NOT NULL", "Option C"),
            ("option_d", "VARCHAR(255)", "NOT NULL", "Option D"),
            ("correct_option", "VARCHAR(10)", "NOT NULL", "Correct Option (A, B, C, or D)")
        ]),
        ("scores Table (Stores student test outcomes)", [
            ("score_id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique identifier"),
            ("user_id", "INT", "FOREIGN KEY REFERENCES users(user_id)", "Student reference ID"),
            ("username", "VARCHAR(255)", "NOT NULL", "Student name/username"),
            ("score", "INT", "NOT NULL", "Obtained score"),
            ("total_questions", "INT", "NOT NULL", "Total question count"),
            ("date_taken", "VARCHAR(100)", "NOT NULL", "Timestamp")
        ])
    ]

    for title, fields in tables_data:
        add_heading_2(title)
        table = doc.add_table(rows=1, cols=4)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        
        # Format Header Row
        hdr_cells = table.rows[0].cells
        headers = ["Column Name", "Data Type", "Constraints", "Description"]
        for idx, text in enumerate(headers):
            hdr_cells[idx].text = text
            set_font(hdr_cells[idx].paragraphs[0].runs[0], bold=True)
            set_cell_background(hdr_cells[idx], "E2E3E5")

        # Insert Data Rows
        for col_name, dtype, const, desc in fields:
            row_cells = table.add_row().cells
            row_cells[0].text = col_name
            row_cells[1].text = dtype
            row_cells[2].text = const
            row_cells[3].text = desc
            for cell in row_cells:
                set_font(cell.paragraphs[0].runs[0])

        add_para(space_after=18)

    doc.add_page_break()

    add_heading_2("Key Program Code Listings")
    add_para(
        "Below are the core minimized code blocks of the project backend, demonstrating "
        "database connectivity, database table setup, student login verification, and quiz score tracking."
    )

    code_text = """# ===========================================================================
# MINIMIZED SAMPLE SOURCE CODE (app.py)
# ===========================================================================

import mysql.connector
from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
MYSQL_HOST = "localhost"
MYSQL_USER = "root"
MYSQL_PASSWORD = "your_mysql_password"
MYSQL_DB = "quiz_system"

# 1. DATABASE CONNECTIVITY
def get_db_connection():
    return mysql.connector.connect(
        host=MYSQL_HOST,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        database=MYSQL_DB
    )

# 2. AUTOMATIC SCHEMA CREATION AND SEEDING
def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Create Users Table with security question columns
    cursor.execute(\"\"\"
    CREATE TABLE IF NOT EXISTS users (
        user_id INT AUTO_INCREMENT PRIMARY KEY,
        username VARCHAR(255) UNIQUE NOT NULL,
        password VARCHAR(255) NOT NULL,
        role VARCHAR(50) NOT NULL,
        security_question VARCHAR(255) NULL,
        security_answer VARCHAR(255) NULL
    );
    \"\"\")
    
    # Create Questions Table
    cursor.execute(\"\"\"
    CREATE TABLE IF NOT EXISTS questions (
        question_id INT AUTO_INCREMENT PRIMARY KEY,
        question_text TEXT NOT NULL,
        correct_option VARCHAR(10) NOT NULL
    );
    \"\"\")
    
    # Create Scores Table
    cursor.execute(\"\"\"
    CREATE TABLE IF NOT EXISTS scores (
        score_id INT AUTO_INCREMENT PRIMARY KEY,
        user_id INT NOT NULL,
        username VARCHAR(255) NOT NULL,
        score INT NOT NULL,
        total_questions INT NOT NULL,
        date_taken VARCHAR(100) NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
    );
    \"\"\")
    conn.commit()
    conn.close()

# 3. SECURED ROLE-BASED LOGIN CHECK
@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE username = %s AND role = 'student';", (username,))
    user = cursor.fetchone()
    conn.close()
    
    if user and check_password_hash(user["password"], password):
        session["user_id"] = user["user_id"]
        session["username"] = user["username"]
        session["role"] = "student"
        return redirect(url_for("dashboard"))

# 4. FORGOT PASSWORD RECOVERY ROUTE
@app.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():
    if request.method == "POST":
        step = request.form.get("step")
        username = request.form.get("username", "").strip()

        if step == "1":
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT username, security_question FROM users WHERE username = %s;", (username,))
            user = cursor.fetchone()
            conn.close()
            if user and user.get("security_question"):
                return render_template("forgot_password.html", step=2, username=username, question=user["security_question"])
            else:
                return render_template("forgot_password.html", step=1)

        elif step == "2":
            answer = request.form.get("security_answer", "").strip()
            new_password = request.form.get("new_password", "").strip()
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM users WHERE username = %s;", (username,))
            user = cursor.fetchone()

            if user and user.get("security_answer") and check_password_hash(user["security_answer"], answer.lower()):
                hashed_password = generate_password_hash(new_password)
                cursor.execute("UPDATE users SET password = %s WHERE username = %s;", (hashed_password, username))
                conn.commit()
                conn.close()
                return redirect(url_for("login"))
            else:
                conn.close()
                return render_template("forgot_password.html", step=2, username=username, question=user["security_question"] if user else "")
    return render_template("forgot_password.html", step=1)

# 5. QUIZ SUBMISSION AND SCORE CALCULATION
@app.route("/quiz", methods=["POST"])
def quiz():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM questions;")
    questions = cursor.fetchall()
    
    score = 0
    for q in questions:
        q_id = str(q["question_id"])
        selected = request.form.get(f"question_{q_id}")
        if selected == q["correct_option"]:
            score += 1
            
    cursor.execute(\"\"\"
        INSERT INTO scores (user_id, username, score, total_questions) 
        VALUES (%s, %s, %s, %s);
    \"\"\", (session["user_id"], session["username"], score, len(questions)))
    conn.commit()
    conn.close()
    return redirect(url_for("dashboard"))
"""

    # Split code to make it look like a formatted code block in Times New Roman v10
    code_p = doc.add_paragraph()
    code_p.paragraph_format.line_spacing = 1.0
    code_p.paragraph_format.space_after = Pt(6)
    run_code = code_p.add_run(code_text)
    set_font(run_code, font_name="Consolas", size_pt=9.5)

    doc.add_page_break()

    # ---------------------------------------------------------------------------
    # 8. OUTPUT / SCREENSHOTS
    # ---------------------------------------------------------------------------
    add_heading_1("8. Output / Screenshots")

    add_para(
        "This section features screenshots demonstrating the working screens and tables of the Online Quiz System. "
        "Screenshots have been programmatically captured directly from the local running browser server."
    )

    screenshots = [
        ("Figure 8.1: Student Login Page", "static/screenshot_login_student.png", "Displays the Student Login Portal. Students log in here using their registered credentials. If an administrator tries to log in here, the system will reject the request."),
        ("Figure 8.2: Administrator Login Page", "static/screenshot_login_admin.png", "Displays the Admin Login Portal. This dedicated portal restricts access to the management dashboard to authorized administrative users."),
        ("Figure 8.3: Student Dashboard Portal", "static/screenshot_dashboard_student.png", "Shows the Student Dashboard containing statistics cards (total attempts, average accuracy, highest score) and a history table of past attempts."),
        ("Figure 8.4: Live Interactive Quiz Form", "static/screenshot_quiz.png", "Shows the active quiz taking interface. Questions are displayed with options using standard radio selectors."),
        ("Figure 8.5: System Leaderboard Page", "static/screenshot_leaderboard.png", "Shows the top 10 scoring players with a visual ranking podium (1st, 2nd, and 3rd place)."),
        ("Figure 8.6: Admin Management Console", "static/screenshot_admin_dashboard.png", "Shows the Admin Dashboard containing counters, the question pool list (with Edit/Delete buttons), and a log of all student score records."),
        ("Figure 8.7: MySQL Workbench Tables", "static/screenshot_workbench.png", "Shows the database schema, table lists, and SQL query results inside MySQL Workbench.")
    ]

    for title, img_path, desc in screenshots:
        add_heading_2(title)
        
        # Add visual screenshot image
        try:
            doc.add_picture(img_path, width=Inches(5.2))
            # Align image to center
            doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        except Exception as e:
            # Fallback text if image cannot load
            add_para(f"[ Image missing: {img_path} ]", align=WD_ALIGN_PARAGRAPH.CENTER)

        add_para_styled(desc, italic=True)
        add_para(space_after=12)

    doc.add_page_break()

    # ---------------------------------------------------------------------------
    # 9. CONCLUSION
    # ---------------------------------------------------------------------------
    add_heading_1("9. Conclusion")

    add_para(
        "The Web-Based Online Quiz System was successfully designed, developed, and deployed. By combining a "
        "Python Flask backend with a local MySQL server, the system provides a robust platform for digital testing. "
        "Key takeaways from this project include:\n\n"
        "• Real-world experience building web applications using Python and the MVC architecture.\n"
        "• Practical knowledge of relational database design, including normalization, table structures, and constraints.\n"
        "• Hands-on experience executing SQL CRUD statements from python scripts.\n"
        "• An understanding of user roles and session-based access control.\n\n"
        "Future enhancements could include adding features like timed quiz options, support for multiple choice question categories, "
        "and automated email reports for students."
    )

    doc.add_page_break()

    # ---------------------------------------------------------------------------
    # 10. REFERENCES
    # ---------------------------------------------------------------------------
    add_heading_1("10. References")

    references = [
        "1. Official Python Documentation: https://www.python.org",
        "2. MySQL Database Server and Workbench Manuals: https://www.mysql.com",
        "3. Flask Web Framework Documentation: https://flask.palletsprojects.com/",
        "4. W3Schools Python Tutorial: https://www.w3schools.com/python/",
        "5. TutorialsPoint SQL Basics: https://www.tutorialspoint.com/sql/",
        "6. Connect Python to MySQL using mysql-connector tutorial: https://dev.mysql.com/doc/connector-python/en/"
    ]

    for ref in references:
        add_para(ref, space_after=10)

    # Save document
    filename = "RegisterNumber_ProjectTitle.docx"
    try:
        doc.save(filename)
        print(f"Report successfully saved to {filename}")
    except PermissionError:
        print("ERROR: Permission Denied! Please close RegisterNumber_ProjectTitle.docx if it is open in MS Word and try again.", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    create_report()
