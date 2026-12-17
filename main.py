"""Final entry: a reusable cold email formula any sales team can send."""

import os

ENTRY = """FILL IN 30 SECONDS: [Name] [Company] [Trigger: hire/launch/post] [Pain] [Product] [Result] [Proof]

SUBJECT — pick one:
1. [Name], one idea for [Company]'s [pain]
2. Saw [trigger] — fixing [pain] yet?
3. How [similar company] cut [pain] by [X%]

EMAIL:
Hi [Name] — saw [Company] [trigger, e.g. just hired three reps]. Teams at that stage usually lose [pain, e.g. five hours a week chasing follow-ups by hand].

[Product] fixes that by [mechanism, e.g. auto-sending the right nudge at the right time], so you get [result, e.g. replies without the busywork]. [Proof, e.g. Acme cut response time 40% in 30 days.]

Open to a 15-minute look Thursday? If not, reply "no" and I'll close the loop.

— [Your name]

No trigger handy? Swap in: "noticed [Company] is growing fast."

FOLLOW-UP (day 3, reply in the same thread):
Hi [Name], floating this up once. If [pain] isn't a priority, a quick "not now" is fine — or I can send the 2-minute teardown we did for [similar company]. Which is easier?"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
