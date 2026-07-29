Deduplicate the order records in /app/orders.csv.
In the deduplicated file, the rows should be present with the same schema structure as that of the parent csv file. After that, write /app/output.json with the
keys "input_rows", "output_rows", and "duplicates_removed". 
Two records can be considered as duplicates when they share the same (order_id, customer_id). Do not modify /app/orders.csv.
The deduplicated file should contain the results for the number of input rows that have been copied from the source along with the reduced number of rows which are basically unique along with the list of the duplicated entries.



You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
