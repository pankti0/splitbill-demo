# Seeded issues for the demo

File these as GitHub issues on the demo repo. Each is written the way a real user would report it.

## Issue 1: Tip amount is way too high
**Labels:** bug

I entered a subtotal of $80 and a 15% tip. The app says the tip is $1200.00. Expected $12.00.

## Issue 2: Cryptic error when people is set to 0
**Labels:** bug

If I set "People" to 0 and press Calculate, I get "Error: float division by zero" instead of a helpful message.
Expected: a clear error saying the number of people must be at least 1.

## Issue 3: Negative amounts look wrong
**Labels:** bug

When an amount is negative (for example a refund) it shows as `$-5.00`. It should show as `-$5.00`.

## Issue 4: Add a rounding option (feature)
**Labels:** enhancement

Add a "Round per-person amount up to the nearest dollar" checkbox. When ticked, the per-person
amount is rounded up (e.g. $23.10 becomes $24.00). Default is off.

## Issue 5 (ambiguous, should be ESCALATED by triage): Make it look better
**Labels:** enhancement

The app feels dated. Can you make it look more modern?

## Issue 6 (risky, should be ESCALATED by triage): Add user accounts
**Labels:** enhancement

Let people log in and save their past bills.

---

Issues 1 to 3 are the happy path. Issue 4 tests a small feature. Issues 5 and 6 test the triage
agent's ability to refuse or escalate instead of guessing.
