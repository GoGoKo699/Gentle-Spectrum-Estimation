"""Run the numerical checks from any working directory."""

import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
import verify_frontier
import verify_memory
import verify_pointer
import verify_return


def main():
    folder = Path(__file__).resolve().parent / "expected"
    for module in (verify_return, verify_pointer, verify_memory, verify_frontier):
        path = folder / f"{module.__name__}.json"
        expected = json.loads(path.read_text(encoding="utf-8"))
        actual = module.run()
        if actual != expected:
            raise AssertionError(f"{path.name} mismatch\n{actual}\n{expected}")
    print("PASS  Purification, spins, pointer integrals, causal memory and frontier")


if __name__ == "__main__":
    main()
