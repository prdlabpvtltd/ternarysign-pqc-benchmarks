import argparse, requests

API = "https://pqc.polygonal.in/api/bench/sign"

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--iterations", type=int, default=500)
    args = p.parse_args()
    r = requests.post(API, json={"iterations": args.iterations}, timeout=30)
    r.raise_for_status()
    print(r.json())

if __name__ == "__main__":
    main()
