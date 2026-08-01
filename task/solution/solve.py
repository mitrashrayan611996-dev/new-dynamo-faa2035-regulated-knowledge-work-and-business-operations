#!/usr/bin/env python
# coding: utf-8

# In[1]:


import csv


# In[2]:


import json


# In[3]:


from pathlib import Path


# In[1]:


def main():
    input_path = Path("/app/orders.csv")
    output_path = Path("/app/output.json")

    if not input_path.exists():
        raise FileNotFoundError(f"Source file missing: {input_path}")

    seen = set()
    total_rows = 0

    with open(input_path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            total_rows += 1
            seen.add((row["order_id"], row["customer_id"]))

    result = {
        "input_rows": total_rows,
        "output_rows": len(seen),
        "duplicates_removed": total_rows - len(seen),
    }

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=4)

if __name__ == "__main__":
    main()


# In[ ]:





# In[ ]:




