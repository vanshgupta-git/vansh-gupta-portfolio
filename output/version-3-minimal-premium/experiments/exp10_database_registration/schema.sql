-- Database schema for Experiment 10
-- Raj Kumar Goel Institute of Technology, Ghaziabad

CREATE DATABASE user_database;
USE user_database;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    password VARCHAR(255) NOT NULL,
    email_id VARCHAR(100) UNIQUE NOT NULL,
    phone_number VARCHAR(15) NOT NULL
);
