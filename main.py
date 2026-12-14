"""domog: compact text utility for unicode confuse (python)"""
import sys

def run(args: list[str]) -> int:
    print("domog: unicode-confuse ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
