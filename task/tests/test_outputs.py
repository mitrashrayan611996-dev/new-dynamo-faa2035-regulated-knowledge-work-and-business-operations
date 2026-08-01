"""
Use this file to define pytest tests that verify the outputs of the task.

This file will be copied to /tests/test_outputs.py and run by the /tests/test.sh file
from the working directory.
"""

INPUT_FILE = Path("/app/orders.csv")
OUTPUT_FILE = Path("/app/output.json")


def compute_expected():
    """Compute the expected summary from the input CSV."""
    seen = set()
    input_rows = 0

    with INPUT_FILE.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            input_rows += 1
            seen.add((row["order_id"], row["customer_id"]))

    output_rows = len(seen)

    return {
        "input_rows": input_rows,
        "output_rows": output_rows,
        "duplicates_removed": input_rows - output_rows,
    }


def test_output_file_exists():
    assert OUTPUT_FILE.exists(), "Output file was not created."


def test_output_json():
    expected = compute_expected()

    with OUTPUT_FILE.open("r", encoding="utf-8") as f:
        actual = json.load(f)

    assert actual == expected

if __name__ == "__main__":
    unittest.main()

