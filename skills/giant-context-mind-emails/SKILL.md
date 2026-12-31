---
name: giant-context-mind-emails
description: Writes the emails a Giant Context project's Mind sends on its own when the moment fits, such as a welcome, a note of thanks or a check-in, each with a trigger description that says when it fits, and changes or stops one. Use when someone wants automatic, welcome, onboarding, follow-up or win-back emails, or asks which automatic emails they have. A one-off email to a list is giant-context-newsletter.
---

# Write the emails Mind sends on its own

Mind, Giant Context's marketer, reads each person's record and picks emails for them from the project's published emails that carry a trigger description. You write the email and the trigger, show both, and publish after a yes. From then on Mind decides who gets it and when.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Note its `defaultLocale`, `enabledLocales` and `namesNeverTranslated`. Get the `email` app's id from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

Then check two things and tell the user about either now:

1. `giantcontext:getProject` for `mindEnabled`. While it is false Mind doesn't run for the project, so no email here goes out on its own. The user turns Mind on in the project's settings in the console.
2. `giantcontext:getAppSettings` on the email app. A send needs the sender's name, a postal address, another way to reach the sender, and a reply address. Mind's sends fail without them. The user fills them in under Email > Settings > Sender in the console.

## See what exists

`giantcontext:listContents` with `contentType` `email` and the email app's id. Sort the rows into three kinds:

- **Mind's emails:** published, with a `triggerDescription`. Mind chooses from these.
- **The product's emails:** `requiredByCode` true, such as a sign-in link or an invitation. Leave them alone.
- **The rest:** newsletters and one-offs, with no trigger. A person sends them.

Call `giantcontext:getContent` on each of Mind's emails and read its trigger under `properties`. A new trigger must not overlap one that exists. If the request is already covered, show the email that covers it and offer to change it.

## Write the trigger description

Mind reads the trigger as a rule for who should get the email and when. It checks the rule against what it can see on each person's record: when they were added, when they were last active, their fields, the activities logged on them, and the emails they already had.

- **Name the moment.** “A new customer who signed up for a wholesale account and has had no email from us yet.”
- **Name a sign Mind can see.** A field, an activity or a gap in time: “30 days after their last order was logged, when nothing came since.” A sign that isn't on the record can't be checked.
- **Give the timing if it matters.** “On day 3 after the welcome.” Without one, Mind picks a gap that neither crowds the email before nor waits too long.
- **Say if it may repeat.** Each person gets an email once unless the trigger says otherwise, such as “every month to people who ordered that month.”
- **Say who it is not for.** “Not for café accounts, who get their own.”

Mind's first plan for a new person takes in every email whose trigger reads as a welcome or a first step. For someone who has already had email, Mind adds one only when it can point to a sign that says now. So a welcome trigger should read as a welcome, and a later one should name its sign.

A trigger that says to send the email once to everyone subscribed makes Mind plan it for each subscribed person. That is a newsletter, which a person sends once from the console. The giant-context-newsletter skill prepares one.

## Make the draft

1. `giantcontext:getProjectFoundation` for the voice.
2. Read one of Mind's emails, or a recent newsletter, with `giantcontext:getContent`. Follow its length and sections, and copy its `headerId` and `footerId`.
3. `giantcontext:createContent` with `contentType` `email`, the email app's id, and:

```json
[
  { "key": "name", "value": "Welcome, wholesale" },
  { "key": "subject", "value": { "en": "...", "fr": "..." } },
  { "key": "preheader", "value": { "en": "...", "fr": "..." } },
  { "key": "triggerDescription", "value": "A new customer who opened a wholesale account and has had no email from us yet." },
  { "key": "status", "value": "draft" },
  { "key": "headerId", "value": "<from the email you read>" },
  { "key": "footerId", "value": "<from the email you read>" }
]
```

Write the subject and preheader in each of the project's `enabledLocales`. The trigger is read by Mind, so one language is enough.

## Add the sections

`giantcontext:getSiteSectionCatalogue` lists the sections whose ids start with `email-`, such as `email-heading`, `email-text`, `email-button` and `email-image`. Ask for the ones you need by id in `sections` to see their keys. Add each with `giantcontext:insertElement`, `contentType` `email`, and `words` in each language:

```json
{
  "contentType": "email",
  "contentId": "<email id>",
  "type": "email-text",
  "words": [
    { "key": "en", "value": [{ "key": "email.text", "value": "..." }] },
    { "key": "fr", "value": [{ "key": "email.text", "value": "..." }] }
  ]
}
```

A section without `words` is refused with `SECTION_WORDS_MISSING`. A language you leave out is translated by the server, so read what comes back.

A button goes in with a placeholder link. Set the real one with `giantcontext:updateElement`: the button's `data-gc-id` as `elementId`, and `href` in `attributes` as `{{ '<content id>' | link }}`. Find live pages with `giantcontext:listProjectUrls`.

Some people have no first name on record. Write a greeting that reads well without one. An email that prints a name no field fills is refused at send with `UNFILLABLE_NAMES`.

Take each fact from the site, its files or the user. Don't invent an offer, a discount, a deadline or a quote.

## Look at it

1. `giantcontext:getContentPreview` with `contentType` `email`, at `desktop` and then `mobile`. It pictures the email as an inbox shows it, inside its header and footer.
2. `giantcontext:getContent` for `locales`. Read each other language.
3. Search the markup for `content-id-of`, which is a link nobody set.

No tool sends a test. The user sends one to themselves from the email in the console, under Email > Emails, with Send test email.

## Ask before you publish or change one

Show the user:

- the subject, the preheader and the full text, in each language
- the trigger description, word for word
- who you expect Mind to send it to, and when

Then say what publishing does: from Mind's next run, any subscribed person whose record fits the trigger may get it, without a further question. Mind's settings decide whether its plan for each person is accepted on its own or waits under Mind > Drafts in the console. Wait for a yes.

A change to a published email's words, subject or trigger reaches every later send of it, including those already planned. Ask the same way before one.

## Publish

`giantcontext:publishContent` with `contentType` `email` and the email's id. Check `alreadyInState`: true means it was already published and nothing changed.

## Check what Mind plans

A day after publishing, or when the user asks:

1. `giantcontext:listDrafts` for the plans Mind still holds. A send inside a draft stays out of `giantcontext:listEmailSends` until the draft is accepted.
2. `giantcontext:listEmailSends` with the filter `{ "key": "emailId", "values": ["<email id>"] }` for the sends out of drafts. Planned sends email nothing yet. Queued ones are on their way.
3. For one person, `giantcontext:getContactEmailTimeline` with their id as `contactId`. It shows the sends a draft holds too, each with its `draftId`.

If a send is wrong, show it and, after a yes, cancel it with `giantcontext:updateEmailSend` and `status: "cancelled"`. A send that still waits in a Mind draft answers 404. Its plan is reviewed whole under Mind > Drafts in the console. If many sends are wrong, the trigger is the cause. Fix the trigger rather than the sends.

## Change or stop one

- **A new trigger:** `giantcontext:updateContentMeta` with `contentType` `email`, the email's id, and `triggerDescription`. Mind reads the new words from its next run. Sends already planned stay as they are, so read them and offer to cancel the ones that no longer fit.
- **New words:** `giantcontext:getContent` first, then `giantcontext:updateElement` on the element that changes. `giantcontext:listContentVersions` and `giantcontext:restoreContentVersion` put an earlier version back.
- **Stop Mind sending it:** `giantcontext:updateContentMeta` with `triggerDescription` set to `null`. The email stays published for sends by hand. Then cancel its planned and queued sends with `giantcontext:updateEmailSend`, after a yes. Unpublishing it with `giantcontext:unpublishContent` instead makes every queued send of it fail.

No tool sets a fixed schedule or a branching sequence, such as “if they click, send B”. Mind picks the moment from the trigger. Say so when the user asks for one.

## Report

- Each email you made or changed, with its subject and its trigger.
- Whether it is published, and whether Mind is on.
- What Mind has planned with it so far, if you checked.
- What is left for the console: a test send, the sender details, Mind's drafts.
