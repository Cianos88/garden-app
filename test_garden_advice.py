"""Check the prompts and output of the gardening advice program."""

from io import StringIO
import unittest
from unittest.mock import patch

from garden_advice import main


class GardenPromptTests(unittest.TestCase):
    """Check how the program handles answers at the terminal."""

    def run_session(self, answers):
        """Run one session with the supplied answers and capture its output."""
        with patch("builtins.input", side_effect=answers):
            with patch("sys.stdout", new_callable=StringIO) as output:
                main()
        return output.getvalue().splitlines()

    def test_original_example(self):
        """Preserve both original summer flower tips."""
        self.assertEqual(self.run_session(["summer", "flower"]), [
            "Water your plants regularly and provide some shade.",
            "Use fertiliser to encourage blooms.",
        ])

    def test_case_and_spaces(self):
        """Allow capital letters and surrounding whitespace."""
        self.assertEqual(self.run_session([" WiNtEr ", " VEGETABLE "]), [
            "Protect your plants from frost with covers.",
            "Keep an eye out for pests!",
        ])

    def test_retry_invalid_choices(self):
        """Retry each invalid answer without losing the previous valid one."""
        lines = self.run_session(["", "snow", "winter", "tree", "flower"])
        self.assertEqual(len(lines), 5)
        for line in lines[:3]:
            self.assertIn("Please choose", line)
        self.assertIn("frost", lines[3])
        self.assertIn("blooms", lines[4])


if __name__ == "__main__":
    unittest.main()
