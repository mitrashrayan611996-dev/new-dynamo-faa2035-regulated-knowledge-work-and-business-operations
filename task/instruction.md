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



We have the order records stored in the csv file /app/orders.csv. The user is to deduplicate the csv file into the destination file /app/output.json. 
The destination file should not contain the duplicate entries, which are to be figured out from the 
customer_id and the order_id values in the rows. A log is to be mentioned about the count of the number of rows in the source and the number of rows in the destination output json file, along with the log of the deleted entries. There should not be any changes made in the source csv file.
