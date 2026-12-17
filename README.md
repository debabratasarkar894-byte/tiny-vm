# tvm

A tiny stack-based virtual machine in Python, with a text assembler and a command line tool.

![CI](https://github.com/debabratasarkar894-byte/tvm/actions/workflows/ci.yml/badge.svg)

## Install

```
pip install -e .
```

## Usage

```
tvm run examples/factorial.tvm
tvm run examples/fibonacci.tvm --trace
tvm dis examples/subroutine.tvm
```

Or from Python:

```python
from tvm import run_source

run_source("""
    push 2
    push 3
    add
    print
""")
```

## Language

Labels are written as `name:`, comments start with `#`, and one instruction goes on each line.

| Group | Instructions |
|-------|--------------|
| Stack | `PUSH n`, `POP`, `DUP`, `SWAP`, `OVER` |
| Math | `ADD`, `SUB`, `MUL`, `DIV`, `MOD`, `NEG` |
| Compare | `LT`, `GT`, `EQ` (push 1 or 0) |
| Variables | `LOAD name`, `STORE name` |
| Control | `JMP label`, `JZ label` (jump if zero), `CALL label`, `RET` |
| Other | `PRINT`, `HALT` |

Integers accept decimal, `0x` hex and `0b` binary. `DIV` is floor division.

## Layout

```
src/tvm/assembler.py   text -> instructions
src/tvm/vm.py          the interpreter
src/tvm/cli.py         `tvm` command
examples/              sample programs
tests/                 unit tests
```

## Test

```
python -m unittest discover -s tests -v
```

## License

MIT
