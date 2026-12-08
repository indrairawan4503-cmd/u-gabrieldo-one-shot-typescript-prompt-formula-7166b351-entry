#!/usr/bin/env python3
"""Write the Variant B prompt formula (a tight build contract) to /output/entry.txt."""

FORMULA = (
    "BUILD CONTRACT - {app}: {feature} ({stack})\n"
    "Role: senior engineer shipping production TypeScript in one pass. Fill every placeholder; ask nothing.\n"
    "HARD RULES - breaking one means stop and fix, never ship:\n"
    "1. strict mode on, explicit return types. No `any`, `as`, @ts-ignore, or non-null `!`.\n"
    "2. Every failure path returns a typed Result or throws a named Error. No silent catch, no console.log in shipped code.\n"
    "3. Every exported function has a unit test; every bug fix starts with a failing regression test.\n"
    "4. No new dependency without a one-line reason; no dead code, no TODOs.\n"
    "VERIFY - run the main happy path once and re-read your diff before the gate; fix what you find.\n"
    "SHIP GATE - run `npm run build`, `npx tsc --noEmit`, `npm run lint`, `npm test`. All green, zero warnings - else not shipped. Paste the last 10 lines of each log as proof before saying shipped.\n"
    "PARAMS: STRICTNESS=strict|pragmatic, SCOPE=full|fix-only. Pragmatic relaxes tests to critical paths only - never typing."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(FORMULA)
    except OSError:
        pass


if __name__ == "__main__":
    main()
