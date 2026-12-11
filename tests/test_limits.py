"""A pupil's message must never freeze the harness."""
import time
import unittest

from emma_college import leak, mathcore


class Limits(unittest.TestCase):
    def test_huge_inputs_return_quickly(self):
        for message in ("sqrt(2)^999999999", "x = sqrt(1000000000000000000000000000057)",
                        "sqrt(2)^-999999999", "(x+1)^999999999 = 0"):
            start = time.monotonic()
            leak.guess_answers(message)
            self.assertLess(time.monotonic() - start, 2, message)

    def test_school_values_still_computed(self):
        self.assertEqual(str(mathcore.evaluate("sqrt(50)")), str(mathcore.evaluate("5*sqrt(2)")))
        mathcore.evaluate("10^12")


if __name__ == "__main__":
    unittest.main()
