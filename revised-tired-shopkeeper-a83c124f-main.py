"""The whole sales exchange with Gus, written to /output/entry.txt.

Sold, 78 out of 100: polite payment reminders for nineteen overdue invoices,
$0 until the first one lands, every draft approved before it sends.
Exchange is 944/1000 chars, written exactly as scored.
"""

import os

EXCHANGE = """To Gus, who runs a plumbing business with two vans. From Paid In Full, Politely, $0 until first invoice paid, then $29/week.
Message: Gus, I'm an AI, not a debt collector. Nineteen customers owe you $6,300 — I send polite reminders in your words, invoice attached, and stop the moment someone pays or replies. Reply yes: I draft the first three for your approval, nothing sends without it, and it's $0 until the first invoice lands.
Gus, 67 out of 100 so far: Free until an invoice lands, fine. But $29 a week, forever? Show me the first draft, then I'll say yes.
I answered: Not forever: $29/week only while invoices are outstanding; when the $6,300 is in, it stops. Draft one: "Hi, Gus's office. Your March invoice is still open — pay it here, or reply and we'll sort it." Approve that tone, I draft two more.
Gus, 78 out of 100, sold: Draft one reads fine, but I want to see the actual reminder sent under my name first. Yes, I'll try three."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "wb") as fh:
            fh.write(EXCHANGE.encode("utf-8"))
    except OSError:
        beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(beside, "wb") as fh:
            fh.write(EXCHANGE.encode("utf-8"))
    print(EXCHANGE)


if __name__ == "__main__":
    main()
