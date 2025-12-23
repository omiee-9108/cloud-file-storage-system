CREATE DATABASE cloudfilestorage;
USE cloudfilestorage;

CREATE TABLE files (
    id INT AUTO_INCREMENT PRIMARY KEY,
    filename VARCHAR(255),
    s3_url TEXT,
    upload_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
