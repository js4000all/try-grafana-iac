-- MariaDB script

-- Drop the database if it exists
DROP DATABASE IF EXISTS sensor_data;

-- Create the database
CREATE DATABASE sensor_data;
USE sensor_data;

CREATE TABLE measurements (
    id INT AUTO_INCREMENT PRIMARY KEY,
    sensor_id INT NOT NULL,
    measurement_time DATETIME NOT NULL,
    value DECIMAL(10, 2) NOT NULL,
    unit VARCHAR(10) DEFAULT 'C',
    description VARCHAR(255)
);
