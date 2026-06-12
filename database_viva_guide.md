# MYSQL WORKBENCH PRESENTATION GUIDE
## (How to show the database in MySQL Workbench to your faculty)

We have successfully migrated the database to **MySQL**. Follow these simple instructions to open and showcase the database to your examiner.

---

## 1. Match Your Password in Code First
Before running the app, make sure Python has your correct MySQL password!
1. Open **`app.py`** in your editor.
2. Locate the configuration variables at the top:
   ```python
   MYSQL_HOST = "localhost"
   MYSQL_USER = "root"
   MYSQL_PASSWORD = "your_actual_mysql_password"  # <-- Edit this!
   MYSQL_DB = "quiz_system"
   ```
3. Save the file. When you run `python app.py`, it will automatically connect, create the `quiz_system` database, and seed the tables.

---

## 2. Step-by-Step Workbench Demonstration Guide

### Step 1: Open MySQL Workbench
* Launch **MySQL Workbench** on your machine.
* Double-click on your connection card (typically named **"Local Instance 3306"** or **"root@localhost"**).
* Enter your password to log in.

### Step 2: Open the Schema
* On the left sidebar under the **"Schemas"** tab, look for **`quiz_system`**.
* If you don't see it, click the **Refresh Icon** (circular arrow) next to the word "SCHEMAS".
* Double-click on **`quiz_system`** to select it (the text will turn bold).

### Step 3: Browse Tables & View Data
* Expand the "Tables" dropdown list. You will see three tables: `users`, `questions`, and `scores`.
* Hover your mouse cursor over the `users` table. Click the Table Grid Icon (the far-right table icon that appears) to view all registered student accounts.
* Hover your mouse cursor over the **`scores`** table. Click its Table Grid Icon. MySQL Workbench will automatically run:
  ```sql
  SELECT * FROM quiz_system.scores;
  ```
  And display all quiz attempts. You will see the **`username`** column directly inside the result grid, displaying the name of the student who completed the quiz!

---

## 3. Impress Your Faculty (Expected SQL Queries to Run Live)
If the examiner says: **"Write a query in Workbench to show student performance,"** click the **SQL File+ Icon** (top left, create new query tab) and run these queries:

### Query 1: Join users and scores (Show relational database knowledge)
> *"This joins the scores and users table to show the username of each student alongside their quiz score."*
```sql
SELECT u.username, s.score, s.total_questions, s.date_taken 
FROM quiz_system.scores s
JOIN quiz_system.users u ON s.user_id = u.user_id;
```

### Query 2: Show the Leaderboard
> *"This calculates the percentage score in SQL and sorts the students with the highest percentage at the top."*
```sql
SELECT u.username, s.score, s.total_questions, 
       (s.score / s.total_questions * 100) AS percentage 
FROM quiz_system.scores s
JOIN quiz_system.users u ON s.user_id = u.user_id
ORDER BY percentage DESC;
```
