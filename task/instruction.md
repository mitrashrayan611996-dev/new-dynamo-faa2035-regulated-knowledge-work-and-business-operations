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



You are given a CSV file located at `/app/orders.csv` containing order information.

Your objective is to examine the dataset, determine how many records remain after duplicate entries are eliminated, and save the summary to `/app/output.json`.

The JSON output must contain the following values:

- `input_rows`: total number of rows in the input CSV.
- `output_rows`: count of unique records after deduplication.
- `duplicates_removed`: the difference between `input_rows` and `output_rows`.

Two rows should be treated as duplicates when they have the same `order_id` and `customer_id`.

Do not edit or overwrite `/app/orders.csv`.

You have 120 seconds to finish the task. Avoid using external references or solutions that directly address this problem.
