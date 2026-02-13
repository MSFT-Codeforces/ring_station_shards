
import sys

def bad():
    print("False")
    sys.exit(0)

def check_line_format(line: str) -> bool:
    # Strict:
    # - no empty lines
    # - no leading/trailing spaces
    # - tokens separated by single spaces only
    # - no tabs
    if line == "":
        return False
    if line != line.strip():
        return False
    if "\t" in line:
        return False
    if "  " in line:
        return False
    return True

def parse_int(tok: str) -> int:
    # Strict integer token (optional leading '-'), no '+' sign
    if tok == "":
        raise ValueError
    if tok[0] == "+":
        raise ValueError
    if tok[0] == "-":
        if len(tok) == 1 or not tok[1:].isdigit():
            raise ValueError
    else:
        if not tok.isdigit():
            raise ValueError
    return int(tok)

def validate_case(n: int, T: int, p_line: str, f_line: str) -> bool:
    if not (1 <= n <= 2 * 10**5):
        return False
    if not (1 <= T <= 10**18):
        return False

    p_toks = p_line.split(" ")
    f_toks = f_line.split(" ")
    if len(p_toks) != n or len(f_toks) != n:
        return False

    for tok in p_toks:
        try:
            v = parse_int(tok)
        except ValueError:
            return False
        if not (1 <= v <= 10**9):
            return False

    for tok in f_toks:
        try:
            v = parse_int(tok)
        except ValueError:
            return False
        if not (1 <= v <= 10**9):
            return False

    return True

def main():
    data = sys.stdin.read()
    if data == "":
        bad()

    lines = data.splitlines()
    if len(lines) == 0:
        bad()

    for ln in lines:
        if not check_line_format(ln):
            bad()

    first = lines[0].split(" ")
    try:
        first_ints = [parse_int(x) for x in first]
    except ValueError:
        bad()

    if len(first_ints) == 1:
        # Multi-test format: t, then t blocks of 3 lines each
        t = first_ints[0]
        if t <= 0:
            bad()
        expected_lines = 1 + 3 * t
        if len(lines) != expected_lines:
            bad()

        idx = 1
        for _ in range(t):
            if idx + 2 >= len(lines):
                bad()

            l1 = lines[idx].split(" ")
            if len(l1) != 2:
                bad()
            try:
                n = parse_int(l1[0])
                T = parse_int(l1[1])
            except ValueError:
                bad()

            if not validate_case(n, T, lines[idx + 1], lines[idx + 2]):
                bad()
            idx += 3

        if idx != len(lines):
            bad()
        print("True")
        return

    elif len(first_ints) == 2:
        # Single test format: exactly 3 lines
        if len(lines) != 3:
            bad()
        n, T = first_ints
        if not validate_case(n, T, lines[1], lines[2]):
            bad()
        print("True")
        return

    else:
        bad()

if __name__ == "__main__":
    main()
