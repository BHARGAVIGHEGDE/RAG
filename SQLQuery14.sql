-- Create database
CREATE DATABASE RAGDB;
GO

USE RAGDB;
GO

-- Create table for patient notes
CREATE TABLE PatientNotes (
    PatientID INT PRIMARY KEY,
    Notes NVARCHAR(MAX)
);

-- Insert sample data with duplicates
INSERT INTO PatientNotes (PatientID, Notes) VALUES
(101, 'Patient has mild asthma, prescribed inhaler.'),
(102, 'Diagnosed with Type 2 Diabetes.'),
(103, 'Reports chest pain, ECG recommended.'),
(104, 'History of hypertension, prescribed medication.'),
(105, 'Patient has mild asthma, prescribed inhaler.'); -- duplicate

-- Check data
SELECT * FROM PatientNotes;