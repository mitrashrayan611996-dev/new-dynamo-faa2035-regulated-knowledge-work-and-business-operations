INPUT_FILE = Path("/app/orders.csv")
OUTPUT_FILE = Path("/app/output.json")


def compute_expected_output():
    """
    Compute the expected output by reading the input CSV.
    """

    seen = set()
    input_rows = 0

    with INPUT_FILE.open("r", encoding="utf-8", newline="") as csv_file:
        reader = csv.DictReader(csv_file)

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
    """
    Verify that the solution created /app/output.json.
    """
    assert OUTPUT_FILE.exists(), "Expected /app/output.json to be created."


def test_output_is_valid_json():
    """
    Verify that the output file contains valid JSON.
    """
    with OUTPUT_FILE.open("r", encoding="utf-8") as json_file:
        data = json.load(json_file)

    assert isinstance(data, dict), "Output must be a JSON object."


def test_output_schema():
    """
    Verify that only the required keys are present.
    """
    with OUTPUT_FILE.open("r", encoding="utf-8") as json_file:
        data = json.load(json_file)

    expected_keys = {
        "input_rows",
        "output_rows",
        "duplicates_removed",
    }

    assert set(data.keys()) == expected_keys


def test_output_values():
    """
    Verify that the values match the expected result.
    """
    expected = compute_expected_output()

    with OUTPUT_FILE.open("r", encoding="utf-8") as json_file:
        actual = json.load(json_file)

    assert actual["input_rows"] == expected["input_rows"]
    assert actual["output_rows"] == expected["output_rows"]
    assert actual["duplicates_removed"] == expected["duplicates_removed"]
