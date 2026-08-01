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



An order dataset has been provided in the file `/app/orders.csv`.

Prepare a JSON file named `/app/output.json` that summarizes the result of removing duplicate records. A duplicate is identified by the combination of `order_id` and `customer_id`.

The JSON file must include:

- `input_rows` – the total number of records in `/app/orders.csv` (excluding the header).
- `output_rows` – the number of unique records remaining after duplicates are removed.
- `duplicates_removed` – the number of duplicate records, calculated as `input_rows - output_rows`.

Leave the original CSV file unchanged.

The task must be completed within 120 seconds. Do not rely on online resources or solutions written specifically for this exercise.
