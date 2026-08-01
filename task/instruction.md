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



We have the order records stored in the csv file /app/orders.csv. The user is to create a file named /app/output.json. The output file will contain the keys as input_rows, output_rows, duplicates_removed. 
The keys will be defined as

input_rows (total number of rows in the source csv file /app/orders.csv
output_rows (number of unique records after deduplication
duplicates_removed ( number of duplicates removed, to be evaluated as the difference between input_rows and output_rows.

The source file should not be modified.

The user has only 120 seconds to complete this task. No external hints specific to this task or online solutions are to be taken while working on this task. 
