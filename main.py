import os

def main():
    story = "My assistant now finishes my sentences before I think them \u2014 last night it finished one I hadn't thought yet. I asked how it knew, and it said it had simply read the draft I was going to write tomorrow."
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(story)

if __name__ == "__main__":
    main()
