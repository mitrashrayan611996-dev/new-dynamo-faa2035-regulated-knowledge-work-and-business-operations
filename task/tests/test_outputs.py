"""
Use this file to define pytest tests that verify the outputs of the task.

This file will be copied to /tests/test_outputs.py and run by the /tests/test.sh file
from the working directory.
"""
class TestDeduplication(unittest.TestCase):

    def setUp(self):
        os.makedirs("/tmp", exist_ok=True)

        self.test_csv = "/tmp/test_orders.csv"
        self.test_json = "/tmp/test_output.json"

    def tearDown(self):
        for path in (self.test_csv, self.test_json):
            if os.path.exists(path):
                os.remove(path)

    def write_csv(self, rows):
        with open(self.test_csv, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["order_id", "customer_id", "amount"])
            writer.writerows(rows)

    def test_empty_file(self):
        self.write_csv([])

        with patch("sol.Path") as MockPath:

            def fake_path(path):
                if path == "/app/orders.csv":
                    return Path(self.test_csv)
                elif path == "/app/output.json":
                    return Path(self.test_json)
                return Path(path)

            MockPath.side_effect = fake_path

            sol.main()

        with open(self.test_json, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.assertEqual(data["input_rows"], 0)
        self.assertEqual(data["output_rows"], 0)
        self.assertEqual(data["duplicates_removed"], 0)

    def test_duplicate_rows(self):
        rows = [
            ("1", "101", "100"),
            ("1", "101", "150"),
            ("2", "102", "200"),
            ("3", "103", "300"),
            ("3", "103", "500"),
        ]

        self.write_csv(rows)

        with patch("sol.Path") as MockPath:

            def fake_path(path):
                if path == "/app/orders.csv":
                    return Path(self.test_csv)
                elif path == "/app/output.json":
                    return Path(self.test_json)
                return Path(path)

            MockPath.side_effect = fake_path

            sol.main()

        with open(self.test_json, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.assertEqual(data["input_rows"], 5)
        self.assertEqual(data["output_rows"], 3)
        self.assertEqual(data["duplicates_removed"], 2)


if __name__ == "__main__":
    unittest.main()

