---
name: giant-context-content-calendar
description: Lists what a Giant Context project will put live or send in the coming days, such as scheduled pages and posts, timed draft accepts for the header or footer, emails queued for a set time, newsletters and scheduled social posts, and moves or cancels one after a yes. Use when someone asks what is going out next week across the site, email and social accounts, when something goes live, or wants a scheduled item moved or stopped. The emails one contact gets, in depth, belong to the email queue skill, and writing something new to the skill for that kind of content.
---

# Show and change what goes out when

Each scheduled item in a project is a run that waits for its time, or an email send with a time on it. You read them, lay them out by day in the person's time zone, and move or cancel one after a yes.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Get the app ids from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

Ask which time zone the person is in if you don't know it. The tools answer times in UTC.

## Read the waiting runs

Call `giantcontext:listWorkflowRuns` with `lite: false` and these filters:

```json
[
  { "key": "status", "values": ["pending"] },
  { "key": "type", "values": ["scheduled-publish", "scheduled-accept", "scheduled-post", "email-newsletter"] }
]
```

| `type` | What happens at its time | Its `input` | Read the item with |
| --- | --- | --- | --- |
| `scheduled-publish` | A page, post, article, doc or email goes live. A published email sends nothing by itself | `contentType`, `contentId`, `at` | `giantcontext:getContent` |
| `scheduled-accept` | A draft is accepted. It is the only way to time a change to a header, footer, layout, sidebar or dialog | `draftId`, `at` | `giantcontext:getDraft` |
| `scheduled-post` | A social post is sent to its accounts | `appId`, `postId`, `at` | `giantcontext:getSocialPost` |
| `email-newsletter` | An email goes to everyone on the newsletter | `newsletterId` | `giantcontext:getWorkflowRun` |

`at` is the time. For a newsletter, the run's `title` names the email, and its time is the waiting task's `nextAttemptAt` in `giantcontext:getWorkflowRun`.

Read each item, since a run can outlast its schedule. A schedule cancelled by hand leaves its run waiting until the old time, when it ends and does nothing. A moved one moves its run.

- **A scheduled publish:** a page's or post's `scheduledPublishAt` should match `at`, and its `status` should be `draft`. If it is null, the schedule was cancelled. If the item is already published, nothing more happens.
- **A scheduled post:** `status` should be `scheduled` and `scheduledAt` should match `at`. The post's text and its accounts are on it too.
- **A scheduled accept:** no tool reads a draft's accept time. `giantcontext:getDraft` gives its name, kind, `status` and `liveOnAccept`. If the draft is no longer `ready`, nothing more happens. Otherwise say the accept is set for that time unless someone cancelled it since.

## Read the emails

On the email app, call `giantcontext:listEmailSends` with `sort: "scheduledFor:asc"` and the filter `{ "key": "status", "values": ["queued", "planned"] }`.

- **`queued` with a `scheduledFor`:** goes to that one person at that time.
- **`queued` with no `scheduledFor`:** going out now.
- **`planned`:** sends nothing by itself. One with a `draftId` was staged by Mind and goes out when that draft is accepted. One without waits for someone to queue it.

Each row names the email (`emailName`) and the person (`recipientEmail`). Give the person's address only if the user needs it.

## What the calendar can't show

- A social post that was saved as a draft, or sent by hand. Only scheduled posts wait as runs.
- A page that should come down at a set time. No tool takes a page down later.
- Work with no time, such as a draft page or a ready draft. List these apart, as waiting on the person.

## Lay it out

One list by day, in the person's time zone, with the zone named once at the top:

```markdown
**Next 7 days on <project>, times in <time zone>.**

## <Day>
- <time>: <what> goes live on the website. <Scheduled publish.>
- <time>: <email> goes to everyone on the newsletter.

## Waiting on you, no time set
```

Write what each item is in the person's words: the page's title, the post's first line, the email's name.

## Ask before you move or cancel

Show the person:

- the item, its current time and the new time, both in their time zone
- what goes live or who gets it at the new time

Then wait for a yes. One yes covers what you showed. Check the new time is in the future: `giantcontext:publishContent` refuses a past time, and `giantcontext:scheduleDraftAccept` accepts the draft at once.

## Move or cancel

| Item | Move it | Cancel it |
| --- | --- | --- |
| Scheduled publish | `giantcontext:publishContent` with `contentType`, `contentId` and a new `publishAt` | `giantcontext:publishContent` with `publishAt: null` |
| Scheduled accept | `giantcontext:scheduleDraftAccept` with the draft's id and a new `at` | `giantcontext:cancelDraftAccept` |
| Email to one person | `giantcontext:updateEmailSend` with a new `scheduledFor` | `giantcontext:updateEmailSend` with `status: "cancelled"` |
| Social post | In the console, on the post | In the console, on the post |
| Newsletter | In the console | In the console: open the email, Send to the newsletter, Stop it |

- Send every time with its time zone, such as `T09:00:00-08:00` at the end.
- `giantcontext:publishContent` with a `publishAt` keeps the item a draft until then. Without one it publishes now, so always send it when you mean to move a schedule.
- Never set a send's `status` to `queued` to move it. A queued send with no `scheduledFor` goes at once.
- An email send already sent or failed can't be called back. The tool answers 404.
- `giantcontext:cancelDraftAccept` answers 404 when the draft had no schedule. The draft stays ready either way.
- Never cancel a newsletter's sends one at a time. A person stops the newsletter in the console.

To take a live page down now, `giantcontext:unpublishContent` returns it to draft and keeps its words. It also cancels any schedule it had. It needs its own yes.

## Check

1. Read the item again: `scheduledPublishAt` on the page, the send's `scheduledFor` and `status` with `giantcontext:getEmailSend`, or the answer from `giantcontext:scheduleDraftAccept`, which gives `scheduledAcceptAt`.
2. A moved schedule moves its waiting run, so `giantcontext:listWorkflowRuns` shows the new `at`. A cancelled one leaves its run waiting until the old time, so judge by the item.
3. Say the new time back in the person's time zone.

## Report

- what goes out, by day
- what you moved or cancelled, with the old and new times
- what is left for the console: social posts and newsletters
- anything you couldn't confirm, such as an accept that may have been cancelled
