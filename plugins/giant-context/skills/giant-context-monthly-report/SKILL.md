---
name: giant-context-monthly-report
description: Writes a plain-language monthly report for a Giant Context project, covering traffic, popular pages, broken addresses, leads, email, chat and what was published, compared with the month before. Use when someone asks how their site did, or for a monthly, weekly or client report.
---

# Write a monthly report

You read the numbers for one period and the one before it, and write what changed and what to do about it. This skill changes nothing in the project.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Note its `defaultLocale`, `enabledLocales` and `namesNeverTranslated`. Get the app ids you need from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

## Set the period

Take the last full calendar month and compare it with the month before, unless the user asks for something else. Use the same start and end times for every report, in the user's time zone:

- `startDate`: the first day at 00:00:00, with the time zone
- `endDate`: the last day at 23:59:59, with the time zone

A month still under way isn't comparable to a full one. Use the same number of days in both, and say so.

## Get the numbers

[Reports](reference/reports.md) lists each number, the call that gives it and what can mislead. Read it, then run `giantcontext:getAnalyticsReport` once per dimension and period.

- Send `projectId` each time. Without it the report counts the whole organization.
- An empty answer means no records. Write “none recorded”, since the feature may be off.
- `APP_REQUIRED` means the report needs an `appId`. Get it from `giantcontext:listProjectApps`.
- If a call fails, leave that number out and say so. Never fill one in.

Leave out the parts the project doesn't use. A site with no email app needs no line about email.

## Check before you write

1. Do the daily or weekly numbers add up to the month's total? Visitors don't: one person can count on several days. Take visitors with `interval` set to `month`.
2. Is a jump real? A spike from one country, one page or one referrer can be a bot or the team's own work.
3. Look for the cause of each large change: a post that went live, an email that went out, a page that broke. `giantcontext:listContents` gives dates for what was published. If you find no cause, say the cause is unknown.
4. Give counts beside percentages. “Up 100%” from 2 to 4 says little.

## Write it

Write for someone who has two minutes and doesn't work in marketing. Keep it to one page:

```markdown
# <Project>, <month>

<Two or three sentences: the result, the main reason, the one thing to do next.>

## The numbers

| | <month> | <month before> | Change |
| --- | --- | --- | --- |
| Visitors | | | |
| Form entries | | | |

## What worked
<One or two items, each with its number and its likely cause.>

## What needs work
<One or two items, each with a number.>

## Do next
1. <An action, the page or email it applies to, and what you expect from it.>

## About these numbers
<Dates, time zone, anything missing or estimated.>
```

- Say “visitors” and “visits”, and explain any other term once.
- Leave out names and email addresses. The report may be passed on.
- For a client, leave out balance and token costs unless the user asks.

Then read it once more against the numbers. Each figure in the text must match the table.

Give the report in the chat, or save it as a file if the user wants one. Don't publish it on the site.
