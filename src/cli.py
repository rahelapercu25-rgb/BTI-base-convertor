import argparse
from src.arithmetic import add_in_base, sub_in_base
from src.converter import convert_base

def run_demo():
    print("=== DEMO BTI ===")
    c = convert_base("1011.101", 2, 10)
    print("Conversie 1011.101 (b2 -> b10):", c["result"])
    a = add_in_base("1A.4", "0.C", 16)
    print("Adunare 1A.4 + 0.C (b16):", a["result"])
    s = sub_in_base("100", "111", 2)
    print("Scadere 100 - 111 (b2):", s["result"])

def main():
    p = argparse.ArgumentParser()
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--convert")
    g.add_argument("--add", nargs=2)
    g.add_argument("--sub", nargs=2)
    g.add_argument("--demo", action="store_true")
    p.add_argument("--from", dest="src", type=int, default=10)
    p.add_argument("--to", dest="dst", type=int, default=2)
    p.add_argument("--base", type=int, default=2)
    p.add_argument("--trace", action="store_true")
    args = p.parse_args()

    if args.demo:
        run_demo()
        return
    if args.convert is not None:
        out = convert_base(args.convert, args.src, args.dst)
    elif args.add is not None:
        out = add_in_base(args.add[0], args.add[1], args.base)
    else:
        out = sub_in_base(args.sub[0], args.sub[1], args.base)

    print(out["result"])
    if args.trace:
        for s in out["steps"]:
            print(" -", s)

if __name__ == "__main__":
    main()
