---
name: giant-context-client-round-up
description: Checks every Giant Context project a person can reach and gives one line per project on what needs attention, such as a failed publish, a domain that isn't working, chat handoffs waiting for an answer, Mind's queue and visitors against the month before. Use when an agency or a team with several sites asks for a round-up, which client site needs work, or one number for each site. For one project in depth, a monthly report or a launch check fits better.
---

# Round up every client's project

You read the same few things in each project the user can reach, then write one line per project with the most urgent first. This skill changes nothing.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## List the projects

1. `giantcontext:listMyOrganizations`. `memberRole` is the user's role in each.
2. `giantcontext:listProjects` for each organization.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

Show the list of projects by organization. If there are more than ten, ask once which to leave out. Otherwise start, and say the user can name projects to skip next time.

## Set the period

Without dates from the user:

- **What broke:** the last seven days.
- **Visitors:** this month so far, against the same days of last month. A month under way isn't comparable to a whole one, so use the same number of days in both.

Write each time with its time zone, in the user's time zone. Say the dates in the report.

## Read each project

Finish one project before you start the next. If a call is refused, the user's role can't read that part: write it in the project's line and go on. Never fill in a number you didn't read.

1. **Apps.** `giantcontext:listProjectApps`. Skip the steps for apps the project doesn't have, and say so.
2. **Publishes and other runs.** `giantcontext:listWorkflowRuns` with `sort: "createdAt:desc"` and these filters:

```json
[
  { "key": "status", "values": ["failed"] },
  { "key": "createdAt_gte", "values": ["<start, with time zone>"] }
]
```

A failed run followed by a later run with the same title that succeeded was fixed. For one still failing, `giantcontext:getWorkflowRun` names the step and the reason.

3. **Domains.** `giantcontext:listProjectDomains`. `verificationStatus` is `active` when the domain works. `pending_dns`, `verifying_dns`, `provisioning_cert` and `provisioning_map` are on the way. Give the date in `createdAt`, since one that has waited for days usually lacks a DNS record. `failed` is broken, and `verificationError` says why.
4. **Chat handoffs.** For the chat app, `giantcontext:listChatEscalations` with the filter `{ "key": "status", "values": ["submitted"] }`. Each is a visitor who asked for a person and is waiting. Count them and give the oldest one's date. `collecting_contact` and `collecting_summary` are still being filled in by the visitor.
5. **Mind.** `giantcontext:getMindStatus`. `waiting` is how many ideas, plans and drafts wait on a person. When it reaches `queueSize`, Mind holds new proposals, and `held` counts them. `holdReason` says why Mind isn't reading the project. `spentCents` against `budgetCents` is this month's spend.
6. **Visitors.** For a project with a website app, `giantcontext:getAnalyticsReport` with `dimension: "website-visitors"`, its `projectId`, `interval: "month"`, and `startDate` and `endDate` for each period. Send `projectId` each time. Without it the report counts the whole organization.

## Decide what needs attention

Put the projects in this order:

1. **Broken now:** a publish still failing, a domain that failed.
2. **People waiting:** chat handoffs, the oldest first.
3. **Mind stuck:** `waiting` at `queueSize`, a `holdReason`, or spend at the budget.
4. **Domains on the way** for more than a few days.
5. **A large drop in visitors.** Give the counts beside the change. A fall from 8 to 4 is half, and says little.

A project with none of these gets one line: nothing needs attention.

## Write it

| Project | Needs attention | Visitors, this period and the one before | Not read |
| --- | --- | --- | --- |

Under the table, one sentence for each urgent item, with the next step:

- **A failed publish:** the step and the reason from the run.
- **A domain:** the giant-context-domain-check skill has the DNS records to add.
- **Chat handoffs:** a person answers them in the console, in the project's chat app, since no tool replies to a visitor.
- **Mind's queue:** the giant-context-mind-review skill works through what waits.

Count chat handoffs and give dates. Don't copy a visitor's name, address or message into the report, since it may go to a client.

## Hand over

End with the period, how many projects you read, and each project or part you couldn't read and why, such as a role that can't see the runs. No tool adds a project or an app. A person does that in the console.
