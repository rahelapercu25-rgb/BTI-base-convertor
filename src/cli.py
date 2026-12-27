import argparse
from src.converter import convert_base

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--convert", required=True)
    p.add_argument("--from", dest="src", type=int, default=10)
    p.add_argument("--to", dest="dst", type=int, default=2)
    p.add_argument("--trace", action="store_true")
    args = p.parse_args()
    out = convert_base(args.convert, args.src, args.dst)
    print(out["result"])
    if args.trace:
        for s in out["steps"]:
            print(" -", s)

if __name__ == "__main__":
    main()
