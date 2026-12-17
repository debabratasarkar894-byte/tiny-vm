import io
import unittest
from pathlib import Path

from tvm import AssemblerError, VM, VMError, assemble, run_source

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


def output(src, **kw):
    buf = io.StringIO()
    run_source(src, out=buf, **kw)
    return buf.getvalue().split()


class TestAssembler(unittest.TestCase):
    def test_comments_and_labels(self):
        prog = assemble("start:  # label\n push 1 # c\n jmp start")
        self.assertEqual([i.op for i in prog], ["PUSH", "JMP"])
        self.assertEqual(prog[1].arg, 0)

    def test_hex_literal(self):
        self.assertEqual(assemble("push 0x10")[0].arg, 16)

    def test_errors(self):
        for bad in ["bogus", "push", "push x", "jmp nowhere", "add 1",
                    "a:\na:\nhalt", "load 1x"]:
            with self.assertRaises(AssemblerError, msg=bad):
                assemble(bad)


class TestVM(unittest.TestCase):
    def test_arithmetic(self):
        self.assertEqual(output("push 2\npush 3\nadd\nprint"), ["5"])
        self.assertEqual(output("push 10\npush 3\nsub\nprint"), ["7"])
        self.assertEqual(output("push 7\npush 2\ndiv\nprint"), ["3"])
        self.assertEqual(output("push 7\npush 2\nmod\nprint"), ["1"])
        self.assertEqual(output("push 4\nneg\nprint"), ["-4"])

    def test_comparisons(self):
        self.assertEqual(output("push 1\npush 2\nlt\nprint"), ["1"])
        self.assertEqual(output("push 1\npush 2\ngt\nprint"), ["0"])
        self.assertEqual(output("push 2\npush 2\neq\nprint"), ["1"])

    def test_stack_ops(self):
        self.assertEqual(output("push 1\npush 2\nswap\nprint\nprint"), ["1", "2"])
        self.assertEqual(output("push 1\npush 2\nover\nprint\nprint\nprint"),
                         ["1", "2", "1"])

    def test_runtime_errors(self):
        with self.assertRaises(VMError):
            run_source("add")
        with self.assertRaises(VMError):
            run_source("push 1\npush 0\ndiv")
        with self.assertRaises(VMError):
            run_source("load x")
        with self.assertRaises(VMError):
            run_source("ret")

    def test_step_limit(self):
        with self.assertRaises(VMError):
            run_source("l:\njmp l", max_steps=100)

    def test_halt_stops_execution(self):
        self.assertEqual(output("push 1\nprint\nhalt\npush 2\nprint"), ["1"])


class TestExamples(unittest.TestCase):
    def run_example(self, name):
        buf = io.StringIO()
        VM(out=buf).run(assemble((EXAMPLES / name).read_text()))
        return buf.getvalue().split()

    def test_factorial(self):
        self.assertEqual(self.run_example("factorial.tvm"), ["120"])

    def test_fibonacci(self):
        self.assertEqual(self.run_example("fibonacci.tvm"),
                         "0 1 1 2 3 5 8 13 21 34".split())

    def test_subroutine(self):
        self.assertEqual(self.run_example("subroutine.tvm"), ["49"])


if __name__ == "__main__":
    unittest.main()
