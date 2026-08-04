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

You are working as a data analyst for a microfinance organization. Your task is to analyze the datasets available in the /app directory and produce the required output based only on the information provided.

Read every input file carefully before starting. The data may contain missing values, duplicate records, inconsistent borrower information, multiple loan cycles, or repayment anomalies. Do not make assumptions that are not supported by the data.

Follow the business rules described in this task exactly. Where multiple datasets are provided, combine the information appropriately before performing your analysis.

Write the final result to the required output file(s) in the specified format. The output schema, field names, ordering, and data types must match the task requirements exactly, as they will be validated automatically.

Do not modify, rename, or overwrite any of the original input files. All processing should leave the source data unchanged.

Your solution must be deterministic. Running the same solution multiple times on the same inputs should always produce identical results.

The execution environment is self-contained and has no internet access. Use only the files and software available inside the container.

Before completing the task, verify that:

Every required output file has been created.
The output follows the required schema exactly.
All calculations comply with the specified business rules.
The original datasets remain unchanged.

Only the generated outputs will be evaluated during verification.
