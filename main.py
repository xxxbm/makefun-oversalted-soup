"""Save the Oversalted Soup entry: a rescue plan in at most 120 words.

The plan is stored as numbered steps so the word count the brief
imposes can be checked exactly before anything is written out.
Only ordinary kitchen staples are used, no brands, no links.
"""
from pathlib import Path

STEPS = [
    "Ladle out and keep 2 cups of the salty broth; set it aside.",
    "Add 4 cups of hot water and 2 peeled potatoes cut in chunks; "
    "simmer 12 minutes, then lift the potatoes out.",
    "Stir in 1 cup of cooked rice or small pasta and simmer 5 more "
    "minutes to soak up seasoned liquid.",
    "Add 1 teaspoon of lemon juice or vinegar and a pinch of sugar; "
    "taste before adding any broth back, a splash at a time.",
    "Serve with plain bread and a spoon of yogurt on each bowl.",
]
WHY = ("Why it works: dilution lowers the salt in every spoonful, "
       "and the starch and acid make what remains taste balanced.")
WORD_LIMIT = 120


def build_plan() -> str:
    lines = [f"{i}. {step}" for i, step in enumerate(STEPS, 1)]
    lines.append(WHY)
    text = "\n".join(lines)
    words = len(text.split())
    if words > WORD_LIMIT:
        raise ValueError(f"plan is {words} words, limit {WORD_LIMIT}")
    return text


def deliver(text: str) -> Path:
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("no writable output folder for the soup plan")


if __name__ == "__main__":
    plan = build_plan()
    print(deliver(plan))
    print(plan)
    print(f"({len(plan.split())} words)")
