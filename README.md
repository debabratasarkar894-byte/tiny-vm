# TinyVM

A tiny virtual machine that executes three-address intermediate code.
Needs Python 3.10 or newer.

## Run

    python tinyvm.py examples/factorial.tac
    python -m unittest

## Instructions

| Form | Meaning |
|---|---|
| `x = a` | copy |
| `x = a op b` | `+ - * / % < <= > >= == !=` |
| `name:` | label |
| `goto name` | jump |
| `if x goto name` | jump if x is not 0 |
| `print x` | output |
| `halt` | stop |

Values are integers. `#` starts a comment.
