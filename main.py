import os

ENTRY = "Whisk white miso into foaming brown butter, swirl it through the broth, and the packet noodles turn nutty, silky, and unmistakably restaurant-grade."

def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
