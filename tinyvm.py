#!/usr/bin/env python3
"""TinyVM: runs three-address intermediate code."""
import operator
import shlex
import sys


def int_div(a, b):
    """Integer division that truncates toward zero, as in C."""
    q = abs(a) // abs(b)
    return q if (a < 0) == (b < 0) else -q


OPS = {
    "+": operator.add, "-": operator.sub, "*": operator.mul,
    "/": int_div, "%": lambda a, b: a - b * int_div(a, b),
    "<": operator.lt, "<=": operator.le, ">": operator.gt,
    ">=": operator.ge, "==": operator.eq, "!=": operator.ne,
}


class VMError(Exception):
    pass


def load(source):
    """Split source into instructions and record label positions."""
    code, labels = [], {}
    for number, line in enumerate(source.splitlines(), 1):
        try:
            parts = shlex.split(line, comments=True)
        except ValueError as e:
            raise VMError(f"line {number}: {e}")
        if not parts:
            continue
        if len(parts) == 1 and parts[0].endswith(":"):
            name = parts[0][:-1]
            if name in labels:
                raise VMError(f"line {number}: duplicate label {name}")
            labels[name] = len(code)
        else:
            code.append((number, parts))
    return code, labels


def run(source, out=print, max_steps=1_000_000):
    code, labels = load(source)
    memory, pc, steps = {}, 0, 0

    def value(token):
        try:
            return int(token)
        except ValueError:
            if token not in memory:
                raise VMError(f"undefined variable {token}")
            return memory[token]

    def target(label):
        if label not in labels:
            raise VMError(f"unknown label {label}")
        return labels[label]

    while pc < len(code):
        number, p = code[pc]
        pc += 1
        steps += 1
        try:
            if steps > max_steps:
                raise VMError("step limit reached (infinite loop?)")
            match p:
                case [dest, "=", a]:
                    memory[dest] = value(a)
                case [dest, "=", a, op, b] if op in OPS:
                    memory[dest] = int(OPS[op](value(a), value(b)))
                case ["goto", label]:
                    pc = target(label)
                case ["if", cond, "goto", label]:
                    if value(cond):
                        pc = target(label)
                case ["print", a]:
                    out(value(a))
                case ["halt"]:
                    break
                case _:
                    raise VMError(f"bad instruction: {' '.join(p)}")
        except ZeroDivisionError:
            raise VMError(f"line {number}: division by zero")
        except VMError as e:
            raise VMError(f"line {number}: {e}")
    return memory


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python tinyvm.py <file.tac>")
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            run(f.read())
    except (OSError, VMError) as e:
        sys.exit(f"error: {e}")


if __name__ == "__main__":
    main()
