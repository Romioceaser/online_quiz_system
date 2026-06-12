-- MySQL Database Schema and Seed Data for Online Quiz System
-- Open this file in MySQL Workbench and execute it to set up the database.

CREATE DATABASE IF NOT EXISTS quiz_system;
USE quiz_system;

-- -----------------------------------------------------
-- Table structures
-- -----------------------------------------------------

DROP TABLE IF EXISTS scores;
DROP TABLE IF EXISTS questions;
DROP TABLE IF EXISTS users;

-- 1. Users Table
CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(255) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role VARCHAR(50) NOT NULL,
    security_question VARCHAR(255) DEFAULT NULL,
    security_answer VARCHAR(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 2. Questions Table
CREATE TABLE questions (
    question_id INT AUTO_INCREMENT PRIMARY KEY,
    question_text TEXT NOT NULL,
    option_a VARCHAR(255) NOT NULL,
    option_b VARCHAR(255) NOT NULL,
    option_c VARCHAR(255) NOT NULL,
    option_d VARCHAR(255) NOT NULL,
    correct_option VARCHAR(10) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 3. Scores Table
CREATE TABLE scores (
    score_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    username VARCHAR(255) NOT NULL,
    score INT NOT NULL,
    total_questions INT NOT NULL,
    date_taken VARCHAR(100) NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- -----------------------------------------------------
-- Seed values
-- -----------------------------------------------------

-- Insert Default Accounts (Passwords hashed using Werkzeug scrypt:32768:8:1)
INSERT INTO users (username, password, role, security_question, security_answer) VALUES 
('admin', 'scrypt:32768:8:1$lpidyA5MA41nyzoF$4895d23b0003d2761cc33e9a0b24b716465fd8c5d9adb38dcc923278fec1ec4fda7216e85cefd2ecafca093aef6e29b553161761e397492695731a302305fc02', 'admin', 'In what city were you born?', 'scrypt:32768:8:1$xTYGwhGnnhtyXfyT$85490a17fd03cb95ce0cafee0322c93bf006a5ec8cce05da3ed635ad9adb9352e2ab139c54bca62dd984dbd4100d9e9e15cb1274f05c48db61d3e5a2d7feb147'),
('student', 'scrypt:32768:8:1$cS1hM5gc02HxJOr4$f889f199706f0af88a6f9cb01df7d87a95c83f7992992fcb478e140ac9c7bee502a1187e529b3ace9e99ebf9d919ab1f018ca51caead63b7e4733ffefb202221', 'student', 'In what city were you born?', 'scrypt:32768:8:1$xTYGwhGnnhtyXfyT$85490a17fd03cb95ce0cafee0322c93bf006a5ec8cce05da3ed635ad9adb9352e2ab139c54bca62dd984dbd4100d9e9e15cb1274f05c48db61d3e5a2d7feb147'),
('althaf', 'scrypt:32768:8:1$bUIDXSXDEafN876p$343ba832f92c7d94ae366eb56fd0f211f8af1f0e78582fc86964ee2c0cc1998008762be48d2381ac0600e737fdaadf67ded8d9b73b15f472fe2cc66ef12ba282', 'student', 'In what city were you born?', 'scrypt:32768:8:1$xTYGwhGnnhtyXfyT$85490a17fd03cb95ce0cafee0322c93bf006a5ec8cce05da3ed635ad9adb9352e2ab139c54bca62dd984dbd4100d9e9e15cb1274f05c48db61d3e5a2d7feb147'),
('parvathy', 'scrypt:32768:8:1$bUIDXSXDEafN876p$343ba832f92c7d94ae366eb56fd0f211f8af1f0e78582fc86964ee2c0cc1998008762be48d2381ac0600e737fdaadf67ded8d9b73b15f472fe2cc66ef12ba282', 'student', 'In what city were you born?', 'scrypt:32768:8:1$xTYGwhGnnhtyXfyT$85490a17fd03cb95ce0cafee0322c93bf006a5ec8cce05da3ed635ad9adb9352e2ab139c54bca62dd984dbd4100d9e9e15cb1274f05c48db61d3e5a2d7feb147'),
('romio', 'scrypt:32768:8:1$bUIDXSXDEafN876p$343ba832f92c7d94ae366eb56fd0f211f8af1f0e78582fc86964ee2c0cc1998008762be48d2381ac0600e737fdaadf67ded8d9b73b15f472fe2cc66ef12ba282', 'admin', 'In what city were you born?', 'scrypt:32768:8:1$xTYGwhGnnhtyXfyT$85490a17fd03cb95ce0cafee0322c93bf006a5ec8cce05da3ed635ad9adb9352e2ab139c54bca62dd984dbd4100d9e9e15cb1274f05c48db61d3e5a2d7feb147'),
('SHOBHA', 'scrypt:32768:8:1$bUIDXSXDEafN876p$343ba832f92c7d94ae366eb56fd0f211f8af1f0e78582fc86964ee2c0cc1998008762be48d2381ac0600e737fdaadf67ded8d9b73b15f472fe2cc66ef12ba282', 'student', 'In what city were you born?', 'scrypt:32768:8:1$xTYGwhGnnhtyXfyT$85490a17fd03cb95ce0cafee0322c93bf006a5ec8cce05da3ed635ad9adb9352e2ab139c54bca62dd984dbd4100d9e9e15cb1274f05c48db61d3e5a2d7feb147'),
('SHAHAD', 'scrypt:32768:8:1$bUIDXSXDEafN876p$343ba832f92c7d94ae366eb56fd0f211f8af1f0e78582fc86964ee2c0cc1998008762be48d2381ac0600e737fdaadf67ded8d9b73b15f472fe2cc66ef12ba282', 'student', 'In what city were you born?', 'scrypt:32768:8:1$xTYGwhGnnhtyXfyT$85490a17fd03cb95ce0cafee0322c93bf006a5ec8cce05da3ed635ad9adb9352e2ab139c54bca62dd984dbd4100d9e9e15cb1274f05c48db61d3e5a2d7feb147'),
('AKSHAY', 'scrypt:32768:8:1$bUIDXSXDEafN876p$343ba832f92c7d94ae366eb56fd0f211f8af1f0e78582fc86964ee2c0cc1998008762be48d2381ac0600e737fdaadf67ded8d9b73b15f472fe2cc66ef12ba282', 'student', 'In what city were you born?', 'scrypt:32768:8:1$xTYGwhGnnhtyXfyT$85490a17fd03cb95ce0cafee0322c93bf006a5ec8cce05da3ed635ad9adb9352e2ab139c54bca62dd984dbd4100d9e9e15cb1274f05c48db61d3e5a2d7feb147'),
('BRENT', 'scrypt:32768:8:1$bUIDXSXDEafN876p$343ba832f92c7d94ae366eb56fd0f211f8af1f0e78582fc86964ee2c0cc1998008762be48d2381ac0600e737fdaadf67ded8d9b73b15f472fe2cc66ef12ba282', 'student', 'In what city were you born?', 'scrypt:32768:8:1$xTYGwhGnnhtyXfyT$85490a17fd03cb95ce0cafee0322c93bf006a5ec8cce05da3ed635ad9adb9352e2ab139c54bca62dd984dbd4100d9e9e15cb1274f05c48db61d3e5a2d7feb147'),
('SONALI', 'scrypt:32768:8:1$bUIDXSXDEafN876p$343ba832f92c7d94ae366eb56fd0f211f8af1f0e78582fc86964ee2c0cc1998008762be48d2381ac0600e737fdaadf67ded8d9b73b15f472fe2cc66ef12ba282', 'student', 'In what city were you born?', 'scrypt:32768:8:1$xTYGwhGnnhtyXfyT$85490a17fd03cb95ce0cafee0322c93bf006a5ec8cce05da3ed635ad9adb9352e2ab139c54bca62dd984dbd4100d9e9e15cb1274f05c48db61d3e5a2d7feb147');

-- Insert Pre-seeded Quiz Questions
INSERT INTO questions (question_text, option_a, option_b, option_c, option_d, correct_option) VALUES 
('What is the correct file extension for Python files?', '.pyt', '.py', '.pyw', '.python', 'B'),
('Which database is built-in with Python?', 'MySQL', 'PostgreSQL', 'SQLite', 'Oracle', 'C'),
('What keyword is used to define a function in Python?', 'func', 'define', 'function', 'def', 'D'),
('Which of the following is an immutable data structure in Python?', 'List', 'Dictionary', 'Set', 'Tuple', 'D'),
('What is the correct SQL statement to retrieve all records from a table named \'users\'?', 'SELECT * FROM users;', 'GET * FROM users;', 'QUERY ALL FROM users;', 'RETRIEVE users;', 'A');

-- Insert Pre-seeded Scores (showing names directly in scores table)
INSERT INTO scores (user_id, username, score, total_questions, date_taken) VALUES
(2, 'student', 0, 5, '2026-06-07 18:47:50'),
(3, 'althaf', 2, 5, '2026-06-07 18:48:53'),
(4, 'parvathy', 3, 5, '2026-06-07 18:50:01'),
(6, 'SHOBHA', 5, 6, '2026-06-07 18:54:09'),
(8, 'SHAHAD', 6, 6, '2026-06-07 18:55:01'),
(9, 'AKSHAY', 4, 6, '2026-06-07 18:55:56'),
(10, 'BRENT', 5, 6, '2026-06-07 18:57:02'),
(11, 'SONALI', 1, 6, '2026-06-07 18:57:38');
