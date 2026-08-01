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



A reporting process requires a summary of duplicate order records.

The source data is available in `/app/orders.csv`. Review the file and produce `/app/output.json` containing the following metrics:

- `input_rows`: total records found in the input file.
- `output_rows`: records remaining after removing duplicates.
- `duplicates_removed`: number of duplicate records removed from the total count.

Duplicate records are those sharing the same `order_id` and `customer_id`.

The input CSV must remain exactly as provided.

You have 120 seconds to complete the task. Do not consult online material or external hints written for this specific exercise.
