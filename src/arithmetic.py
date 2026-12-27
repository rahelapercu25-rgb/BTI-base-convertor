from src.converter import DIGITS, validate_base

def _val(ch, base):
    ch = ch.upper()
    if ch not in DIGITS or DIGITS.index(ch) >= base:
        raise ValueError(f"Cifra invalida '{ch}' pentru baza {base}.")
    return DIGITS.index(ch)

def _split(num, base):
    s = num.strip()
    sign = -1 if s.startswith("-") else 1
    if s[0:1] in "+-":
        s = s[1:]
    if "." in s:
        i, f = s.split(".", 1)
    else:
        i, f = s, ""
    i = i.lstrip("0") or "0"
    for ch in i + f:
        _val(ch, base)
    return sign, i, f

def _cmp_abs(ai, af, bi, bf, base):
    if len(ai) != len(bi):
        return 1 if len(ai) > len(bi) else -1
    if ai != bi:
        return 1 if ai > bi else -1
    m = max(len(af), len(bf))
    af = af.ljust(m, "0")
    bf = bf.ljust(m, "0")
    for ca, cb in zip(af, bf):
        va, vb = _val(ca, base), _val(cb, base)
        if va != vb:
            return 1 if va > vb else -1
    return 0

def _add_unsigned(ai, af, bi, bf, base):
    steps = []
    m = max(len(af), len(bf))
    af, bf = af.ljust(m, "0"), bf.ljust(m, "0")
    carry = 0
    frac = []
    for k in range(m - 1, -1, -1):
        s = _val(af[k], base) + _val(bf[k], base) + carry
        carry, r = divmod(s, base)
        frac.append(DIGITS[r])
        steps.append(f"Frac col {k+1}: carry={carry}, cifra={DIGITS[r]}")

    n = max(len(ai), len(bi))
    ai, bi = ai.zfill(n), bi.zfill(n)
    integer = []
    for k in range(n - 1, -1, -1):
        s = _val(ai[k], base) + _val(bi[k], base) + carry
        carry, r = divmod(s, base)
        integer.append(DIGITS[r])
        steps.append(f"Int col {n-k}: carry={carry}, cifra={DIGITS[r]}")
    if carry:
        integer.append(DIGITS[carry])
        steps.append(f"Carry final: {DIGITS[carry]}")

    i_str = "".join(reversed(integer)).lstrip("0") or "0"
    f_str = "".join(reversed(frac)).rstrip("0")
    return (f"{i_str}.{f_str}" if f_str else i_str), steps

def _sub_unsigned(ai, af, bi, bf, base):
    steps = []
    m = max(len(af), len(bf))
    af, bf = list(af.ljust(m, "0")), list(bf.ljust(m, "0"))
    borrow = 0
    frac = []
    for k in range(m - 1, -1, -1):
        va = _val(af[k], base) - borrow
        vb = _val(bf[k], base)
        if va < vb:
            va += base
            borrow = 1
        else:
            borrow = 0
        frac.append(DIGITS[va - vb])
        steps.append(f"Frac col {k+1}: borrow={borrow}, cifra={DIGITS[va - vb]}")

    n = max(len(ai), len(bi))
    ai, bi = list(ai.zfill(n)), list(bi.zfill(n))
    integer = []
    for k in range(n - 1, -1, -1):
        va = _val(ai[k], base) - borrow
        vb = _val(bi[k], base)
        if va < vb:
            va += base
            borrow = 1
        else:
            borrow = 0
        integer.append(DIGITS[va - vb])
        steps.append(f"Int col {n-k}: borrow={borrow}, cifra={DIGITS[va - vb]}")

    i_str = "".join(reversed(integer)).lstrip("0") or "0"
    f_str = "".join(reversed(frac)).rstrip("0")
    return (f"{i_str}.{f_str}" if f_str else i_str), steps

def add_in_base(a, b, base):
    validate_base(base)
    sa, ai, af = _split(a, base)
    sb, bi, bf = _split(b, base)
    if sa == sb:
        res, steps = _add_unsigned(ai, af, bi, bf, base)
        sign = "-" if sa < 0 and res != "0" else ""
        return {"result": f"{sign}{res}", "steps": steps}
    cmp = _cmp_abs(ai, af, bi, bf, base)
    if cmp == 0:
        return {"result": "0", "steps": ["Termeni opusi -> 0"]}
    if cmp > 0:
        res, steps = _sub_unsigned(ai, af, bi, bf, base)
        sign = "-" if sa < 0 else ""
    else:
        res, steps = _sub_unsigned(bi, bf, ai, af, base)
        sign = "-" if sb < 0 else ""
    return {"result": f"{sign}{res}", "steps": steps}

def sub_in_base(a, b, base):
    validate_base(base)
    b = b.strip()
    neg_b = b[1:] if b.startswith("-") else ("-" + b.lstrip("+"))
    return add_in_base(a, neg_b, base)
