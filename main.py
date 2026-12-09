import os

ENTRY = "I apologize out loud to my phone when I drop it, then immediately check if anyone heard me apologize to my phone."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
