CREATE DATABASE healthcare;
USE healthcare;
CREATE TABLE diabetes (
    id INT PRIMARY KEY,
    glucose INT,
    bmi FLOAT,
    age INT
);
CREATE TABLE alert_table (
    alert_id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT,
    message VARCHAR(100),
    status VARCHAR(20) DEFAULT 'pending'
);
DELIMITER $$

CREATE TRIGGER risk_alert
AFTER INSERT ON diabetes
FOR EACH ROW
BEGIN
   IF NEW.glucose > 140 THEN
      INSERT INTO alert_table(patient_id,message)
      VALUES(NEW.id,'High glucose risk detected');
   END IF;
END$$

DELIMITER ;
INSERT INTO diabetes VALUES(1,160,32,50);
SELECT * FROM alert_table;
