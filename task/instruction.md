<!--
  This file is the PROMPT handed verbatim to the model that will attempt your task.
  Replace everything in this comment with your task instruction, then delete the comment.

  Guidelines:
  - Write it yourself, as a domain expert. Do NOT generate it with an LLM.
  - It's a prompt, not a document — no title, no section headers, no excessive Markdown.
  - Write it the way you'd brief a skilled colleague.
  - Use absolute paths (e.g. /app/output.txt), never relative paths.
  - Be explicit about every expected output file and its exact format/schema.
  - Include everything the agent needs to solve the task — and nothing more (don't
    hint at or reveal your solution).
  - Keep it concise (<= 1500 tokens). State the goal and required outputs; skip
    backstory, roleplay, and filler.
-->



The file /app/orders.csv contains a list of order records. Your task is to generate a new file named /app/output.json based on the data in this CSV.

The output JSON must contain the following fields:

input_rows: The total number of data rows present in /app/orders.csv.
output_rows: The total number of unique records after removing duplicates. Two records are considered duplicates if they share the same combination of order_id and customer_id.
duplicates_removed: The number of duplicate records removed. This value should be calculated as the difference between input_rows and output_rows.

Do not make any changes to the original /app/orders.csv file.

You have 120 seconds to complete the task. Do not use online solutions or any external resources that are specifically intended to solve this task.
