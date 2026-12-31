---
name: giant-context-email-queue
description: Shows the emails a Giant Context project is about to send, planned by Mind or queued by a person, and every email one contact has had, then moves, cancels or sends one email to one contact after a yes. Use when someone asks what emails are going out, who will get one, what a contact was sent, or wants a send stopped or moved. How sent emails performed is giant-context-email-review.
---

# Manage the emails about to go out

You read the sends that haven't gone yet, explain who gets what and when, and change one only after a yes. A sent email can't be called back.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Get the `email` app's id from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

## How a send moves

Each row from `giantcontext:listEmailSends` is one email to one person. Its `status` is one of:

| Status | What it means |
| --- | --- |
| `planned` | Waits. It emails nothing. Mind may move it or replace it with a newer plan for the same person. |
| `queued` | Goes at `scheduledFor`, or at once when that is empty. |
| `sent` | Handed to the mail service. `opens`, `clicks`, `bounced` and `unsubscribed` fill in after. |
| `failed` | Didn't go. `error` says why. |
| `cancelled` | Never goes. `cancelledReason` says why, such as `person_unsubscribed`, `superseded` or a suppressed address. |

Three things a row can tell you:

- **What the list leaves out.** Sends Mind plans as a journey for a person wait in a Mind draft, and `giantcontext:listEmailSends` and `giantcontext:getEmailSend` leave them out until the draft is accepted. `giantcontext:getContactEmailTimeline` shows them for one person, each with its `draftId`, and `giantcontext:listDrafts` lists the drafts. Mind's settings decide whether such a draft is accepted on its own or waits for a person under Mind > Drafts in the console. The plan is decided whole: accepting it queues every send in it, and rejecting it cancels them all. Until then, no send in it can be moved or cancelled alone.
- **A queued send past its time.** It is waiting. The usual causes are a balance too low to pay for it and the project's daily limit on emails, which holds the rest for the next day.
- **Many queued sends of one email at one moment.** That is most likely a send to the whole newsletter, started in the console.

## Read what is coming

1. `giantcontext:listEmailSends` with the filter `{ "key": "status", "values": ["planned", "queued"] }` and `sort: "scheduledFor:asc"`. Read every page.
2. Group the rows by email (`emailName`) and by day. Count planned and queued apart, since only queued ones are on their way.
3. Give times in the user's time zone, and say which zone.

For one email, add `{ "key": "emailId", "values": ["<email id>"] }`. Find the id with `giantcontext:listContents` and `contentType` `email`.

Keep the list you read. It is what you compare against after a change.

## Read one person's emails

1. `giantcontext:getPersonByEmail` with their address, or `giantcontext:listPeople` with `search` and their name. If two people fit, ask which one.
2. `giantcontext:getContactEmailTimeline` with the email app's id and the person's id as `contactId`. It lists what is coming first, then what went, each with opens, clicks, bounces and complaints. Its `draftId` names the Mind journey waiting for them, if there is one.
3. For the detail of one send, `giantcontext:getEmailSend` returns every event: delivered, open, click, bounce, complaint and unsubscribe. A click event names the link. Leave out the IP address and the browser the events carry.

A send to someone who unsubscribed, bounced or marked mail as spam is cancelled when its time comes. No tool changes that.

## Ask before you change or send

Show the user, for each send you would touch:

- the person's name and address
- the email's name and subject
- the time now and the new time, with the time zone, or that it will be cancelled
- for a send, whether it goes now or when, and that it spends from the project's balance

Then wait for a yes. One yes covers the list you showed.

## Move or cancel a send

`giantcontext:updateEmailSend` with the send's id and only what changes:

- `status: "cancelled"` stops it for good.
- `scheduledFor` with a time and its offset, such as `T09:00:00-05:00` at the end, moves it. `null` sends a queued one as soon as it is queued.
- `status: "queued"` turns a planned send into a real one. Mind no longer decides its moment.
- `status: "planned"` takes a queued send back to waiting.

A 404 means the send already went, failed, still waits in a Mind draft, or isn't in this app. Read it with `giantcontext:getEmailSend`: a send that went or failed shows its status there. If that answers 404 too, look for it in the person's `giantcontext:getContactEmailTimeline`, which shows a send held in a draft with its `draftId`. Don't try another way.

For a send that waits in a Mind draft, the choice is the whole plan for that person. To drop it, `giantcontext:rejectDraft` with the `draftId` cancels every planned send in it, after a yes that names each one. To let it go ahead, the user accepts the draft under Mind > Drafts in the console. After that, each send can be moved or cancelled alone.

`metadata` replaces the send's notes whole. Leave it out unless the user asks to change them.

To stop a send to the whole newsletter, don't cancel the sends one by one. The run writes them over several days when the daily limit holds some back, so you would miss the later ones. Ask the user to open the email in the console under Email > Emails, then Send to the newsletter, and press Stop it.

## Send one email to one person

Only when the user names the person and the email.

1. Check the email is published with `giantcontext:getContent` and `contentType` `email`. Leave emails with `requiredByCode` true alone. The product sends those itself.
2. `giantcontext:getContactEmailTimeline` for the person, to check they haven't had it already.
3. After a yes, `giantcontext:createEmailSend` with `emailId`, the person's id as `contactId`, and `status: "queued"`. Add `scheduledFor` for a set time. Without `status`, the send is planned and emails nothing.

If it is refused:

- `SENDER_DETAILS_MISSING`: the email app's settings lack the sender's name, postal address, another way to reach them or the reply address. Tell the user. They fill them in under Email > Settings > Sender in the console.
- `UNFILLABLE_NAMES`: the email prints a name, such as a first name, that no contact field fills. Tell the user which. Don't edit the email from here.
- `EMAIL_NOT_PUBLISHED`: the email is a draft. Publishing it is the user's decision, so ask first.

Never call `giantcontext:createEmailSend` once per person to reach a group, even when asked. A send to everyone on the newsletter is a console action: open the email under Email > Emails and use Send to the newsletter. There is no tool for it.

If a send's answer is lost or unclear, read `giantcontext:listEmailSends` filtered by `contactId` before anything else. Don't send it again until you know it isn't there.

## Check the result

Read each send back with `giantcontext:getEmailSend` and compare it with what you showed. Read the list again with `giantcontext:listEmailSends` and say what changed.

## Report

- What is coming, by day and email, with planned and queued apart.
- What you moved, cancelled or sent, with each person's name.
- What waits in Mind > Drafts or needs the console: stopping a newsletter, the sender details, a test send.
