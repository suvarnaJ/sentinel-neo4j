import os
import pandas as pd

from database import driver, DATABASE, verify_connection

def create_constraints(tx):

    queries = [
        """
        CREATE CONSTRAINT customer_id_unique IF NOT EXISTS
        FOR (c:Customer)
        REQUIRE c.customer_id IS UNIQUE
        """,
        """
        CREATE CONSTRAINT device_id_unique IF NOT EXISTS
        FOR (d:Device)
        REQUIRE d.device_id IS UNIQUE
        """,
        """
        CREATE CONSTRAINT merchant_id_unique IF NOT EXISTS
        FOR (m:Merchant)
        REQUIRE m.merchant_id IS UNIQUE
        """
    ]

    for query in queries:
        tx.run(query)


with driver.session(database=DATABASE) as session:
    verify_connection()
    session.execute_write(create_constraints)

print("Uniqueness constraints created!")

