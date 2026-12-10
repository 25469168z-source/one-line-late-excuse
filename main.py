# Funniest One-Line Excuse for Being Late - original excuse for being late
# Short, unexpected and worth repeating: the GPS gives up before you do.
import os

EXCUSE = "Traffic was so bad my GPS started suggesting I just move closer to the office."
OUTPUT_PATH = "/output/entry.txt"

def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE)

if __name__ == "__main__":
    main()
