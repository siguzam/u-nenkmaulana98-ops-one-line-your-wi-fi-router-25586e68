import os

# One deadpan confession: a specific grudge, a union twist, no setup.
line = (
    "I die at the climax on purpose: after six years of 4K movie nights, "
    "blame for your ex's late texts, and zero vent dusting, "
    "the microwave and I unionized."
)


def check(text):
    assert 1 <= len(text) <= 280, len(text)
    assert len(text.split()) <= 30, len(text.split())  # two-second read
    assert "\n" not in text and text.strip() == text
    assert text.endswith(".")
    return text


line = check(line)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
print(len(line), "chars")
