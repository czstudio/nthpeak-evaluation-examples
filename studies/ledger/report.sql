-- One row per changed invoice. Only for the specified unique, non-null invoice grain.
-- The general multiset audit in reconcile.sql also checks key and multiplicity failures.
SELECT o.id, o.v AS expected_pence, p.v AS delivered_pence, p.v-o.v AS delta_pence
FROM original o JOIN proposed p ON o.id=p.id
WHERE p.v<>o.v ORDER BY o.id;
