-- SQLite. Both inputs must contain non-null d,c,l,id,v at the same grain.
-- Counting first retains multiplicity even in engines without EXCEPT ALL.
WITH a AS (SELECT d,c,l,id,v,count(*) AS copies FROM original GROUP BY d,c,l,id,v),
     b AS (SELECT d,c,l,id,v,count(*) AS copies FROM proposed GROUP BY d,c,l,id,v),
     missing AS (SELECT * FROM a EXCEPT SELECT * FROM b),
     extra AS (SELECT * FROM b EXCEPT SELECT * FROM a)
SELECT 'expected' AS side,* FROM missing
UNION ALL SELECT 'delivered',* FROM extra
ORDER BY id,side;
