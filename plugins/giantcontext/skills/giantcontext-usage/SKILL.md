---
name: giantcontext-usage
description: Shows what a Giant Context organization's balance went to over a period, by project and by the bill's lines, such as Mind's drafts, reading uploads, translation and chat answers, and explains a jump in usage by the switch that would turn it down. Use when someone asks about usage, spending, tokens or their balance, which project uses the most, or why spending went up. How a site did with visitors and leads belongs to the monthly report skill.
---

# Read where the balance goes

Giant Context counts work in tokens and takes them from the organization's prepaid balance, which pays for all of its projects. You read the token reports for a period, split them by project and by the bill's lines, and explain what moved and which switch turns it down. This skill changes nothing.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and tell the user this skill needs the Giant Context connector or the `giantcontext` plugin.

## Find the organization

1. `giantcontext:listMyOrganizations`. Usage belongs to the organization. If the user has several, ask which one, or report each apart.
2. `giantcontext:listProjects` for that organization, with `pageSize: 100` and every page. The reports name projects by id, and this gives their names.

Look the ids up each time.

## Set the period

Take the last full calendar month, unless the user names a period. Send `startDate` and `endDate` as timestamps with a time zone. The bill counts UTC days, so use UTC for the bill's own reports and say so.

To explain a jump on one day, read that day and the seven before it, so there is a normal day to compare with.

## Get the numbers

Call `giantcontext:getAnalyticsReport` with the organization's id and one `dimension` per call. Leave `projectId` out for the whole organization, or send it for one project.

| Question | Dimension | What comes back |
| --- | --- | --- |
| What the bill counted, by line | `spend-by-part` | Rows of `value`, the bill's line, and `units`, its tokens |
| The bill's total over time | `billed-units-over-time`, with `interval` | Tokens per day, week or month |
| Which project used the most | `tokens-by-project` | Rows of `value`, a project id, and `tokens` |
| Tokens as they happened | `billable-tokens-over-time`, with `interval: "day"` | Tokens per day, up to now |
| What the tokens went to | `tokens-by-action`, `tokens-by-model`, `tokens-by-operation`, `tokens-by-category` | Tokens by the work, the model or the operation that used them |

For Mind, call `giantcontext:getMindStatus` with each project's id. `spentCents` is what Mind and its drafting spent on the project this calendar month, and `budgetCents` is what it may spend on its own. Both are in cents and cover the current month only.

Write each line in the console's words. [The bill's lines](reference/parts.md) gives the console's name for each `value`, the switch that turns it down and what it covers. Your own calls through the MCP server count too, as `connected-ai`.

If a call fails or comes back empty, say so and leave that number out. Never fill one in.

## Check before you write

1. The lines from `spend-by-part` add up to the total from `billed-units-over-time` for the same dates. If they don't, give both and say so.
2. The bill's reports, `spend-by-part` and `billed-units-over-time`, are built once a night for each finished UTC day. Today isn't in them yet. `billable-tokens-over-time` and the `tokens-by-*` reports read the event log, which is live, so they run a little ahead. Keep each total to one source.
3. `tokens-by-project` leaves out usage that belongs to no project, so its rows can add up to less than the total. A project id that `giantcontext:listProjects` doesn't return is a deleted project. Call it that.
4. Give counts beside percentages. A rise from 2,000 to 4,000 tokens is "up 100%" and still small.

To put a price on tokens, use the rate on the console's Billing and usage page, or one the user gives you. Don't use a rate from memory. That page also shows credits given back, such as for a failed run, which these reports don't include.

## Explain a jump

1. `billable-tokens-over-time` by day around the date. Confirm the jump and its size against a normal day.
2. `tokens-by-project` for that day and for a normal day. Find the project that grew.
3. `tokens-by-action`, `tokens-by-model` and `tokens-by-operation` for that project, on both days. Find the work that grew.
4. `giantcontext:listWorkflowRuns` for that project, with `createdAt_gte` and `createdAt_lt` filters around the day, shows imports, translations and publishes that ran. A large import or translation is a common cause.
5. Name the cause only when the numbers point to it. Otherwise say the cause is unknown and give what you found.

## Write it

Keep it short, for someone who has two minutes:

```markdown
# Usage, <period>

<Two sentences: the total, the biggest line and the biggest project, and the change from the period before.>

| Line | Tokens | Share |
| --- | --- | --- |

| Project | Tokens |
| --- | --- |

## Mind this month
| Project | Spent | Budget |
| --- | --- | --- |

## About these numbers
<Dates in UTC, today not yet counted, credits not shown, anything missing.>
```

Read it once more against the numbers. Each figure in the text must match a table.

For a client report, leave out other clients' projects.

## What needs the console

No tool here adds funds or changes a budget. Tell the user where:

- The balance, a top-up and auto-recharge: the Billing and usage page, from the account menu.
- Mind's monthly budget: the project's Mind settings, under Mind > Settings.
