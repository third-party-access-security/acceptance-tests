# First hour

A way to get something useful from this draft in about an hour, before you
commit to a full assessment. You need one person who knows how an outside
party reaches one of your systems. You do not need to install anything.

## 1. Pick one access path (10 minutes)

Choose one real case: one supplier, one system they reach, one route they
use. Write down three things.

- Who connects: the supplier, and whether it is named people, a shared team
  login or an automated tool.
- What they reach: the system, and whether it is IT or OT.
- How they get in: the route, from their device to the target.

A narrow, concrete path is more useful than "all vendor access".

## 2. Ask the ten questions (20 minutes)

Go through the ten questions in [TOP10.md](TOP10.md) for that one path.
Answer each one of three ways.

| Answer | Meaning |
| --- | --- |
| Yes, and here is the evidence | You can point to a record, a configuration or a test result |
| No | You know the control is missing |
| Don't know | Nobody in the room can say |

Count "Don't know" as a finding. A "Yes" without evidence is a "Don't know".
If no AI agent acts on that path, mark TPA-10 as not applicable.

These answers are not test results and must not be presented as such.

## 3. Read the tests for one weak item (20 minutes)

Pick one item you answered "No" or "Don't know". Under that item, TOP10.md
lists its two core tests: what to try, and what must happen for a pass.

Decide whether you could run one of them safely.

- Use a test system or a harmless marker, never a change that matters.
- In OT, read OT-7 in [OT_OVERLAY.md](OT_OVERLAY.md) first. A case that could
  affect a physical process runs on a representative test system or in an
  approved maintenance window, with local operations involved.
- If you cannot run it safely today, write down what you would need.

Do not run a test against a system you do not own or operate without the
owner's written agreement.

## 4. Write down what you found (10 minutes)

Record the path, your ten answers with the evidence behind each "Yes", the
item you looked at, and what you tried or would need. The fields in
[results/template.md](results/template.md) show what a full record holds. To
run the core tests, start from the blank checklist on the site
([Excel](https://thirdpartyaccess.org/checklist.xlsx),
[PDF](https://thirdpartyaccess.org/checklist.pdf)).

## What you have after an hour

- A list of what you cannot currently prove about one access path.
- One item where you know what a test would look like.

## What you do not have

- An assessment. One path and ten answers say nothing about the rest.
- A claim. "Passed", "compliant" and similar words need the evidence and the
  wording set out in the labeling rules in [GOVERNANCE.md](GOVERNANCE.md).

## Next

- Run the core tests for your profile: two per item, 20 in all, plus 2 where
  the OT overlay applies. [README.md](README.md) describes the workflow.
- Tell us where this guide or a test was wrong or unclear. See
  [CONTRIBUTING.md](CONTRIBUTING.md).
