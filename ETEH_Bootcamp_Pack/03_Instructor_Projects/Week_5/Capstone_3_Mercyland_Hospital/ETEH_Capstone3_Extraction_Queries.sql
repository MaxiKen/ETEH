-- Mercyland Hospital - Capstone 3 extraction queries (SQLite; run against Data/Mercyland_Hospital.db in this folder)
-- Week 3 SQL only. Every query below was executed during the build; row counts are recorded on sheet 2 of the solution workbook.
-- After loading, Power Query adds month and year (Add Column > Date) and age_band (Conditional Column).

-- Q1 FY2023 control totals (agree these with Health Records and Finance before any analysis)
SELECT COUNT(*)             AS admissions,
       SUM(bill_amount_ngn) AS billing_ngn,
       AVG(los_days)        AS alos
FROM admissions
WHERE admit_date LIKE '2023%';

-- Q2 FY2023 readmission control (Yes / No counts)
SELECT readmitted_30d, COUNT(*) AS admissions
FROM admissions
WHERE admit_date LIKE '2023%'
GROUP BY readmitted_30d;

-- Q3 FY2023 admissions extract for Excel - NO names or patient numbers (data minimisation)
SELECT a.episode_id, a.admit_date, w.ward, a.department,
       a.admission_route, a.age, a.diagnosis_group,
       a.los_days, a.hmo, a.bill_amount_ngn, a.readmitted_30d
FROM admissions a
JOIN wards w ON w.ward_code = a.ward_code
WHERE a.admit_date LIKE '2023%'
ORDER BY a.admit_date, a.episode_id;

-- Q4 Daily bed census (whole history, for capacity trends)
SELECT census_date, inpatients, open_beds, occupancy_pct
FROM bed_census
ORDER BY census_date;

-- Q5 Cross-check for the Excel safety table: FY2023 readmissions per department
SELECT department, COUNT(*) AS readmissions
FROM admissions
WHERE admit_date LIKE '2023%'
  AND readmitted_30d = 'Yes'
GROUP BY department
ORDER BY readmissions DESC;
