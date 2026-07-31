"""
Use this file to define pytest tests that verify the outputs of the task.

This file will be copied to /tests/test_outputs.py and run by the /tests/test.sh file
from the working directory.
"""
class TestDeduplication(unittest.TestCase):
    def setUp(self):
        self.test_csv = "/temp/test_orders.csv"
        self.test_json = "/temp/test_output.json"
    def tearDown(self):
        for path in (self.test_csv, self.test_json):
            if os.path.exists(path):
                os.remove(path)
def write_csv(self, rows):
    with open(self.test_csv, "w",encoding = "utf-8") as f:
        f.write("order_id, customer_id,amount\n")
        for row in rows:
            f.write(f"{row[0]},{row[1]},{row[2]}\n")

@patch("sol.INPUT_FILE","/temp/test_orders.csv")
@patch("sol.OUTPUT_FILE","/tmp/test_output.json")

def test_empty_file(self):
    self.write_csv([])

sol.process_orders()

with open(self.test_json,"r") as f:
    data = json.load(f)

self.assertEqual(data["input_rows"],0)
self.assertEqual(data["duplicates_removed"],0)

def test_outputs():
    """Test that the outputs are correct."""
    pass

if __name-- =="__main__":
    unittest.main()

