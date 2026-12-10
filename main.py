"""Entry program for the One Line, One Whole Story bounty.

The program emits a single line of flash fiction: a midwife delivers
her husband's lover's baby at 3 a.m., hears the whispered claim on
Daniel, and answers it by writing a false father's name on the birth
form and signing her own name beneath it. Setup, turn and landing
all happen inside the one line, and the closing signature re-reads
the opening refusal to name names.
"""

from pathlib import Path

OPENING = "At 3 a.m. I delivered my husband's lover's baby and named no names; "
WHISPER = "she whispered, 'Tell Daniel he's the father,' "
ANSWER = "and I wrote the other man's name on the birth form "
LANDING = "and signed my name under his."

STORY = OPENING + WHISPER + ANSWER + LANDING

MIN_CHARS = 1
MAX_CHARS = 240


def check_length(text):
    size = len(text)
    assert MIN_CHARS <= size <= MAX_CHARS, f"entry length {size} outside 1..240"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must stay on one line"
    return text


def emit(text):
    payload = check_length(text) + "\n"
    candidates = [Path("/output/entry.txt"), Path("output/entry.txt")]
    last_error = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(payload, encoding="utf-8")
            return target
        except OSError as error:
            last_error = error
    raise last_error


def main():
    emit(STORY)


if __name__ == "__main__":
    main()
