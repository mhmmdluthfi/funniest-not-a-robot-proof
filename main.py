import os

ENTRY = "I apologize to my phone out loud when I drop it, then pretend I was on a call if anyone heard."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
