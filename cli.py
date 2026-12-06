import argparse
from .checker import inspect_repository

def main(argv=None):
    parser = argparse.ArgumentParser(description="Check basic repository hygiene files.")
    parser.add_argument("path")
    args = parser.parse_args(argv)
    try:
        results = inspect_repository(args.path)
    except OSError as exc:
        parser.error(str(exc))
    for result in results:
        status = "OK" if result["present"] else "MISSING"
        print(f"[{status:7}] {result['item']} ({result['path']})")
    present = sum(item["present"] for item in results)
    print(f"\n{present}/{len(results)} checks present")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
