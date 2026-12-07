##  Query 1: Devices shared by three or more customers in seven days 
MATCH (c:Customer)-[r:USED_DEVICE]->(d:Device)

WHERE r.last_used >=
      datetime() - duration({days: 7})

WITH d, collect(DISTINCT c.customer_id) AS customers

WHERE size(customers) >= 3

RETURN
    d.device_id AS Device,
    size(customers) AS Customer_Count,
    customers AS Customers

ORDER BY Customer_Count DESC

Query 2: Customers within two hops of a fraud-labelled payment

MATCH (fraudCustomer:Customer)
      -[p:PAID]->(m:Merchant)

WHERE p.fraud_label = true

MATCH (fraudCustomer)-[:USED_DEVICE]-
      (d:Device)-[:USED_DEVICE]-
      (otherCustomer:Customer)

RETURN DISTINCT
    fraudCustomer.customer_id AS Fraud_Customer,
    d.device_id AS Shared_Device,
    otherCustomer.customer_id AS Connected_Customer,
    m.merchant_id AS Merchant,
    p.amount AS Fraud_Amount

ORDER BY Fraud_Amount DESC


Query 3: Merchants most often paid from shared devices

MATCH (c1:Customer)-[:USED_DEVICE]-
      (d:Device)-[:USED_DEVICE]-
      (c2:Customer)-[p:PAID]->(m:Merchant)

WHERE c1 <> c2

WITH DISTINCT d, m, p

RETURN
    m.merchant_id AS Merchant,
    count(p) AS Payment_Count,
    count(DISTINCT d) AS Shared_Devices

ORDER BY Payment_Count DESC
LIMIT 10