
import os
import re
from typing import Tuple


def within_range(v: int, lo: int, hi: int) -> bool:
    return lo <= v <= hi


def _parse_input_single_case(input_text: str) -> Tuple[int, int]:
    """
    Problem statement specifies a single test case:
      line1: n T
      line2: n integers p_i
      line3: n integers f_i
    We only need T for a basic upper bound check on the output.
    """
    toks = input_text.split()
    if len(toks) < 2:
        raise ValueError("Input parsing failed: expected at least 2 integers (n and T).")
    try:
        n = int(toks[0])
        T = int(toks[1])
    except Exception as e:
        raise ValueError(f"Input parsing failed: n and T must be integers. ({e})")

    if not within_range(n, 1, 2 * 10**5):
        raise ValueError(f"Input parsing failed: n={n} out of constraints [1..200000].")
    if not within_range(T, 1, 10**18):
        raise ValueError(f"Input parsing failed: T={T} out of constraints [1..1e18].")

    # Minimal shape sanity check: ensure p and f arrays exist.
    need = 2 + 2 * n
    if len(toks) < need:
        raise ValueError(
            f"Input parsing failed: expected at least {need} integers total "
            f"(n,T + {n} prices + {n} fees), got {len(toks)}."
        )
    return n, T


def _remove_one_trailing_newline_strict(s: str) -> str:
    """
    Allow at most one trailing newline at EOF. Accept '\n', '\r\n', or '\r'.
    Remove exactly one such newline sequence if present.
    """
    if s.endswith("\n"):
        s = s[:-1]
        if s.endswith("\r"):  # handle Windows CRLF
            s = s[:-1]
        return s
    if s.endswith("\r"):
        return s[:-1]
    return s


def check(input_text: str, output_text: str) -> Tuple[bool, str]:
    """
    Validates contestant output format per statement:
      - exactly one integer printed
    Strictness rules (per prompt requirements):
      - allow a single trailing newline at EOF
      - otherwise no extra whitespace/tokens/lines
    Also validates a trivial bound: 0 <= answer <= T.
    Does NOT verify the computed value (would require solving).
    """
    try:
        _, T = _parse_input_single_case(input_text)
    except ValueError as e:
        return False, str(e)

    s = _remove_one_trailing_newline_strict(output_text)

    if s == "":
        return False, "Output is empty: expected exactly one integer."

    # Must be exactly one line: no embedded newlines/CRs remain
    if "\n" in s or "\r" in s:
        return False, "Output must contain exactly one line (found multiple lines)."

    # Strict: no other whitespace at all (spaces/tabs etc.)
    if any(ch.isspace() for ch in s):
        return False, "Output must be exactly one integer token with no extra whitespace."

    # Strict integer token: non-negative digits only
    if not re.fullmatch(r"[0-9]+", s):
        return False, f"Output is not a valid non-negative integer token: got {output_text!r}"

    try:
        ans = int(s)
    except Exception as e:
        return False, f"Failed to parse output integer: {e}"

    # Trivially valid bounds from statement/constraints:
    # - cannot be negative (already enforced)
    # - cannot exceed T since each shard costs at least 1 credit (p_i >= 1) and no income exists
    if ans > T:
        return (
            False,
            f"Output value {ans} exceeds T={T}; impossible since each shard costs >= 1 credit.",
        )

    return True, "OK"


if __name__ == "__main__":
    in_path = os.environ.get("INPUT_PATH")
    out_path = os.environ.get("OUTPUT_PATH")
    if not in_path or not out_path:
        print("False")
    else:
        with open(in_path, "r", encoding="utf-8") as f:
            itxt = f.read()
        with open(out_path, "r", encoding="utf-8") as f:
            otxt = f.read()
        ok, _ = check(itxt, otxt)
        print("True" if ok else "False")
