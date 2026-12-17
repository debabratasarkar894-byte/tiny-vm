import unittest
from tinyvm import VMError, run


class TinyVMTest(unittest.TestCase):
    def test_factorial(self):
        out = []
        with open("examples/factorial.tac") as f:
            run(f.read(), out.append)
        self.assertEqual(out, [120])

    def test_negative_division(self):
        self.assertEqual(run("x = -7 / 2\ny = -7 % 2"), {"x": -3, "y": -1})

    def test_errors(self):
        for bad in ["print x", "goto nowhere", "x = 1 / 0", "jump"]:
            with self.assertRaises(VMError):
                run(bad)


if __name__ == "__main__":
    unittest.main()
