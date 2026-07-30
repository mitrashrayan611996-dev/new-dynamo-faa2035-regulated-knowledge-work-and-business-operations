#!/usr/bin/env python
# coding: utf-8

# In[1]:


import csv


# In[2]:


import json


# In[3]:


from pathlib import Path


# In[13]:


def main():
    input_path = Path("/app/orders.csv")
    output_path = Path("/app/output.json")
    if not input_path.exists():
        raise FileNotFoundError(f"Source file missing: {input_path}")
        
    seen = set()
    total_rows = 0
    with open(input_path, mode = "r", encoding = "utf-8") as f:
        reader = csv.DictReader(f)
    for row in reader:
        total_rows +=1
        key = (row["order_id"],row["customer_id"])
        seen.add(key)
    unique_count = len(seen)
    
    status = { "input_rows": total_rows,
             "output_rows": unique_count,
             "duplicates_removed": total_rows - unique_count,
             }
    with open(output_path, mode="w", encoding="utf-8") as f:
        json.dump(stats,fm,indent=4)
        
if __name__ == "__main__":
    main()
        


# In[ ]:





# In[ ]:




