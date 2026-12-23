import os
ENTRY = 'I ate 1 pink sock after your 3rd Heavy Duty load of steel-toed boots made my drum jump, so I hid it in my seal to bite back.'
def main():
    output = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output, exist_ok=True)
    with open(os.path.join(output, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY + "\n")
if __name__ == "__main__":
    main()
