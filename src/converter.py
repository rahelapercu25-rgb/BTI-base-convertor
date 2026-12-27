DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def validate_base(base):
    if not isinstance(base, int) or isinstance(base, bool) or not (2 <= base <= 36):
        raise ValueError("Baza trebuie sa fie intre 2 si 36.")

def to_decimal(value, base):
    validate_base(base)
    s = value.strip().upper()
    sign = -1 if s.startswith("-") else 1
    if s[0:1] in "+-":
        s = s[1:]
    if "." in s:
        int_s, frac_s = s.split(".", 1)
    else:
        int_s, frac_s = s, ""
    int_s = int_s or "0"
    steps = []
    total_int = 0
    for ch in int_s:
        if ch not in DIGITS or DIGITS.index(ch) >= base:
            raise ValueError(f"Cifra invalida '{ch}' pentru baza {base}.")
        total_int = total_int * base + DIGITS.index(ch)
        steps.append(f"Intreg: {ch} -> total {total_int}")
    total_frac = 0.0
    power = base
    for ch in frac_s:
        if ch not in DIGITS or DIGITS.index(ch) >= base:
            raise ValueError(f"Cifra invalida '{ch}' pentru baza {base}.")
        total_frac += DIGITS.index(ch) / power
        steps.append(f"Fractie: {ch}/baza^{power} -> {total_frac:.6f}")
        power *= base
    return sign * (total_int + total_frac), steps

def convert_base(value, from_base, to_base, precision=6):
    validate_base(to_base)
    dec_val, steps = to_decimal(value, from_base)
    sign = "-" if dec_val < 0 else ""
    val = abs(dec_val)
    int_part = int(val)
    frac_part = val - int_part

    if int_part == 0:
        int_str = "0"
    else:
        chars = []
        n = int_part
        while n > 0:
            n, r = divmod(n, to_base)
            chars.append(DIGITS[r])
            steps.append(f"Impartire la {to_base}: rest {DIGITS[r]}, cat {n}")
        int_str = "".join(reversed(chars))

    frac_chars = []
    f = frac_part
    for _ in range(precision):
        if f == 0:
            break
        f *= to_base
        d = int(f)
        frac_chars.append(DIGITS[d])
        steps.append(f"Inmultire cu {to_base}: cifra {DIGITS[d]}")
        f -= d

    res = f"{int_str}.{''.join(frac_chars)}" if frac_chars else int_str
    return {"result": f"{sign}{res}" if res != "0" else "0", "decimal": dec_val, "steps": steps}
