#!/usr/bin/env python
# coding: utf-8

# In[1]:


get_ipython().run_line_magic('pip', 'install pandas matplotlib')


# In[2]:


import sqlite3

conn = sqlite3.connect("sales_data.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS sales (
    product TEXT,
    quantity INTEGER,
    price REAL
);
""")

rows = [
    ("Product A", 10, 15.0),
    ("Product B", 5, 25.0),
    ("Product A", 3, 15.0),
    ("Product C", 8, 12.5),
    ("Product B", 2, 25.0),
    ("Product D", 6, 30.0)
]

cur.executemany("INSERT INTO sales (product, quantity, price) VALUES (?, ?, ?);", rows)
conn.commit()
conn.close()

print("Database created and sample data inserted ✅")


# In[3]:


import sqlite3
import pandas as pd

conn = sqlite3.connect("sales_data.db")
df_check = pd.read_sql_query("SELECT * FROM sales;", conn)
conn.close()

df_check


# In[4]:


import sqlite3
import pandas as pd

conn = sqlite3.connect("sales_data.db")

query = """
SELECT
  product,
  SUM(quantity) AS total_qty,
  SUM(quantity * price) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC;
"""

summary_df = pd.read_sql_query(query, conn)
conn.close()

print("Sales summary:")
print(summary_df)
summary_df


# In[5]:


import matplotlib.pyplot as plt

ax = summary_df.plot(kind="bar", x="product", y="revenue", legend=False)
ax.set_xlabel("Product")
ax.set_ylabel("Revenue")
ax.set_title("Sales Revenue by Product")
plt.tight_layout()
plt.savefig("sales_chart.png", dpi=120)
plt.show()

print("Chart saved as sales_chart.png ✅")


# In[6]:


totals = {
    "total_quantity_all_products": int(summary_df["total_qty"].sum()),
    "total_revenue_all_products": float(summary_df["revenue"].sum())
}
totals


# In[ ]:




