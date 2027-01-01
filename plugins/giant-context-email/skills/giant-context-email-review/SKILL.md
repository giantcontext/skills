---
name: giant-context-email-review
description: Reports how the emails a Giant Context project sent performed, such as clicks, opens, bounces and unsubscribes for one email or over a period, and suggests what to try next. Use when someone asks how a newsletter or email did, about open or click rates, which email works best, or whether addresses are bouncing. Changes nothing. Emails still to go out are giant-context-email-queue.
---

# Report how the emails did

You count what happened to the emails that went out, compare them with the project's own earlier emails, and suggest one or two things to try. You change nothing.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Get the `email` app's id from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

## Settle what to report on

- **One email**, such as “last week's newsletter”: `giantcontext:listContents` with `contentType` `email` and the email app's id. Match on the name and subject. If two fit, ask. Leave emails with `requiredByCode` true out unless asked, since the product sends those, such as sign-in links.
- **A period**: take the dates the user gives. Without them, take the last 30 days and say so.

Give every date with its time zone, and say which zone you used.

## Read the numbers for one email

`giantcontext:listEmailSends` with the filter `{ "key": "emailId", "values": ["<email id>"] }` and `sort: "sentAt:desc"`. Read every page. Count only rows with `status` `sent`. Then count:

| Number | From each sent row |
| --- | --- |
| Sent | every row |
| Delivered | `delivered` true |
| Opened | `opens` above 0 |
| Clicked | `clicks` above 0 |
| Bounced | `bounced` true |
| Unsubscribed | `unsubscribed` true |
| Marked as spam | `complained` true |

Divide each by the number sent for its rate. Count people, not events: one person who opens three times is one open.

Rows with `failed` or `cancelled` never reached anyone. Count them apart, and give the most common `error` or `cancelledReason`.

For which links were clicked, call `giantcontext:getEmailSend` on the sends with clicks. Each click event names its link. With more than 50 clicked sends, read 50 and say the split comes from them. Leave out the IP address and the browser the events carry.

## Read the numbers over a period

`giantcontext:getAnalyticsReport` with `projectId`, the email app's id as `appId`, `startDate` and `endDate`, and one `dimension` at a time:

| Question | `dimension` | Notes |
| --- | --- | --- |
| How many went out | `email-sends-over-time` | `interval` defaults to `day` |
| Opens and clicks by day | `email-engagement-over-time` | Rows of `date`, `opened` and `clicked` |
| Open and click rate | `email-rates-over-time` | In percent, by `month` unless you send `interval` |
| Bounce rate | `email-bounce-rate` | One number |
| Bounces by day | `email-bounces-over-time` | |
| Sends per email | `email-by-template` | Groups by `template` unless `field` says otherwise. `value` is the email's slug, which `giantcontext:listContents` matches to a name. `field: "locale"` splits by language |
| Sends by status | `email-sends-by-status` | Ignores the dates |
| Addresses stopped | `email-suppressions-over-time` | Takes `projectId` and no `appId` |

The reports count every email the app sent, the product's own included. For one email, use the sends as above.

To compare one email with the others, count two or three earlier emails the same way, or take `email-rates-over-time` for the months before. Compare only with the project's own emails. Don't quote an industry average.

## Read what the email said

`giantcontext:getContent` with `contentType` `email` gives its subject and preheader under `properties`, and its words in `html`. `giantcontext:getContentText` gives the words in reading order. If it answers 409, read them from `giantcontext:getContent`. `giantcontext:getContentPreview` pictures it as an inbox shows it.

Use it to explain a result: the subject against the open rate, the first button against the clicks, how far down the most clicked link sits.

## Read the numbers with care

- **Lead with clicks.** Opens count only when the tracking pixel judged a person saw the mail, but some mail apps open every message on their own and still slip through. Clicks are the surer sign.
- **Small lists swing.** Under about 100 sent, one person moves a rate by a point or more. Say so, and give counts beside the rates.
- **Bounces.** Say how many and whether the rate rose against earlier emails. Name the addresses only if the user asks. A bounced address is kept from later sends on its own, and those sends show as cancelled.
- **Spam marks and unsubscribes.** Report each count. Two or more spam marks on one email deserve a line of their own.
- **Too soon.** If the email went out in the last day or two, say the numbers will still move.

## Suggest what to try

One or two suggestions, each tied to a number you found and to a page or email it applies to. For example: the button sat below three paragraphs and drew 2 of 40 clicks, so put it under the first one next time.

Don't promise a result. No tool runs a split test, so a change can only be compared with the next send.

## Report

- The email or the period, the dates and the time zone.
- Sent, delivered, opened, clicked, bounced, unsubscribed and spam marks, as counts and rates.
- How that compares with the project's earlier emails.
- The most clicked links.
- One or two things to try.

Leave out names and email addresses. The report may be passed on.
