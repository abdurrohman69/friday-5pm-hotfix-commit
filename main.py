#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

A tiny composer that drafts real git commit subjects for a Friday 5 PM
production hotfix, scores each against the judge's brief, and writes only
the winner to /output/entry.txt.

The brief, most important first:
  1. a genuine one-line commit subject for that hotfix, not a slogan;
  2. sharpness -- fewest hard words, what broke and that it is fixed;
  3. plausibility in a real shared history, commit-subject conventions;
  4. wit drawn from the hour itself, never a pun bolted on;
  5. restraint -- no filler, no ticket noise, no exclamation marks.

So every draft names a concrete mechanism (a file, a function, an exact
hour or count), states the fix as a verb, and lets the Friday-17:00
situation supply whatever humour there is. No network, nothing read from
outside the repo: the line is composed here, in code.
"""

import os
import re
import sys

MAX_CHARS = 100
OUTPUT_PATH = "/output/entry.txt"

# ---------------------------------------------------------------------------
# Drafts. Each is one commit subject: scope, what broke, that it is fixed.
# ---------------------------------------------------------------------------
CANDIDATES = [
    # Champion: won 4/4 blind swap-order duels (vs an incident-report
    # archetype and the health-check, cached-500 and rate-limiter drafts).
    # The hour is the bug: a weekday off-by-one fired Monday's invoices at
    # Friday 17:00. Damage, exact hour and root cause in 77 chars; deleting
    # the last clause removes the root-cause verdict, so it stays.
    "fix(billing): stop Monday invoices firing Friday 17:00; "
    "weekday was 0-indexed",

    # Self-inflicted infra: the health check only ever checked itself.
    "fix(deploy): health check was checking itself; "
    "prod now reports the app",

    # A cached error page, served for a full day.
    "fix(cache): CDN cached the 500 page for 24h; "
    "purge it, never cache errors",

    # The rate limiter banned its own load balancer.
    "fix(api): rate limiter counted health checks; "
    "balancer was banning itself",

    # Prod quietly writing to the staging database since 16:40.
    "hotfix: prod env pointed at staging DB since 16:40; "
    "repoint before weekend",

    # A poison job eating the queue into the weekend.
    "fix(queue): poison job retried 40,000 times; "
    "cap at 3, spare the weekend",

    # Timezone arithmetic logging everyone out at 5pm sharp.
    "fix(auth): JWT expiry read UTC as local; "
    "users logged out Friday 5pm sharp",
]

# Conventional-commit subject shape: type(scope): imperative summary.
SUBJECT_RE = re.compile(
    r"^(fix|hotfix|revert)(\([a-z]+\))?: [a-z0-9].*[^.!?]$"
)

# The hour, named exactly: wit has to come from the situation (criterion 4).
HOUR_MARKERS = ("17:00", "5pm", "16:40", "16:58", "friday")

# Hard mechanism words: a real flaw named, not a category (criterion 2).
MECHANISM_WORDS = {
    "0-indexed", "weekday", "cached", "500", "24h", "staging", "40,000",
    "utc", "jwt", "coupon", "null", "index", "cookie", "samesite",
}

# Fix verbs: the subject must say it is fixed, not just describe damage.
FIX_VERBS = {
    "stop", "purge", "cap", "guard", "repoint", "trim", "dedupe",
    "restore", "reject", "serve", "reports",
}

# Banned first-generation material: slogans, puns, ticket noise (5).
BANNED = ("please work", "works on my machine", "lol", "never deploy",
          "fix stuff", "misc fixes", "!")


def score(text):
    """Score one draft against the judge's brief (higher is better)."""
    lower = text.lower()
    words = set(re.findall(r"[a-z0-9][a-z0-9,:-]*", lower))
    points = 0.0

    if len(text) > MAX_CHARS:
        return -100.0  # over the gate: unusable, however sharp
    points += 10.0  # fits the gate
    # Sharpness is fewest hard words; shorter subjects win ties too.
    points += max(0.0, (MAX_CHARS - len(text))) * 0.05

    # Criterion 1+3: a plausible conventional-commit subject.
    if SUBJECT_RE.match(text):
        points += 12.0

    # Criterion 4: the Friday hour is in the line, doing the wit work.
    points += 6.0 * sum(1 for marker in HOUR_MARKERS if marker in lower)

    # Criterion 2: a named mechanism and a fix verb.
    points += 4.0 * len(words & MECHANISM_WORDS)
    points += 4.0 * len(words & FIX_VERBS)

    # Criterion 5: restraint -- banned filler sinks a draft.
    for phrase in BANNED:
        if phrase in lower:
            points -= 20.0
    if re.search(r"\b[A-Z]{2,}-\d+\b", text):  # ticket noise
        points -= 15.0

    return points


def choose(candidates):
    """Return (best_text, best_score, ranking) for the drafts."""
    ranked = sorted(
        ((score(text), text) for text in candidates),
        key=lambda pair: pair[0],
        reverse=True,
    )
    return ranked[0][1], ranked[0][0], ranked


def validate(text):
    """The gate, as the sealed scorer states it: 1-100 chars of text."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 100 limit")
    if "\n" in text:
        raise ValueError("entry must be exactly one line")
    return text


def self_check(out_path, entry):
    """Re-read what was written and re-validate it, so a bad write
    fails loudly instead of silently shipping an invalid entry."""
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    if written != entry:
        raise ValueError("written file does not match the validated entry")
    validate(written)
    return len(written)


def main():
    out_path = os.environ.get("ENTRY_OUTPUT", OUTPUT_PATH)
    best, best_score, ranked = choose(CANDIDATES)
    entry = validate(best)

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    # No trailing newline: the gate counts the file's characters.
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(entry)

    checked = self_check(out_path, entry)

    print(f"wrote {len(entry)} chars to {out_path} (score {best_score:.1f})")
    print(f"self-check ok: file re-reads as {checked} chars, valid")
    for rank, (points, text) in enumerate(ranked, start=1):
        print(f"  #{rank} [{points:5.1f}] {len(text)} chars: {text}")
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
