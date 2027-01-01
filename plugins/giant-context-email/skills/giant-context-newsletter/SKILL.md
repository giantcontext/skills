---
name: giant-context-newsletter
description: Prepares a newsletter in a Giant Context project from recent posts, news or notes, with its subject, preheader and audience, ready for a person to review. Use when someone asks for a newsletter, an email to customers, or an announcement email from their Giant Context project.
---

# Prepare a newsletter

You write the email as a draft, check who could get it, and hand it over for sending. The tools send to one person at a time and can't send to a whole list, so the user starts the full send in the Giant Context console.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Note its `defaultLocale`, `enabledLocales` and `namesNeverTranslated`. Get the app ids you need from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

You need the `email` app. Then:

1. `giantcontext:getAppSettings` on it. A send needs the sender's name, a postal address, another way to reach the sender, and a reply address. If one is missing, tell the user now, since they have to supply it.
2. `giantcontext:getProjectFoundation` for the voice.
3. `giantcontext:listContents` with `email` for the last newsletter, and `giantcontext:getContent` to read it. Follow its length, sections, `headerId` and `footerId`. Leave emails with `requiredByCode` true alone. The product sends those.

## Choose what goes in

Use what the user gave you. Without that, use `giantcontext:listContents` with `website_post` for posts published since the last newsletter.

One main story, and up to three short ones. For each: a line on why the reader should care, and one link to a live page. Check each address in `giantcontext:listProjectUrls`.

Take facts from the pages you link to. Don't invent an offer, a deadline or a quote.

## Make the draft

Call `giantcontext:createContent` with `email`:

```json
[
  { "key": "name", "value": "January newsletter" },
  { "key": "subject", "value": { "en": "...", "fr": "..." } },
  { "key": "preheader", "value": { "en": "...", "fr": "..." } },
  { "key": "status", "value": "draft" },
  { "key": "headerId", "value": "<from the last newsletter>" },
  { "key": "footerId", "value": "<from the last newsletter>" }
]
```

Leave `triggerDescription` out. It tells Mind, Giant Context's marketer, when to send the email on its own. A newsletter shouldn't have one.

- **Subject:** say what is inside, in about 50 characters. No capitals for effect and no false “Re:”.
- **Preheader:** the line beside the subject in the inbox. Add to the subject. Don't repeat it.

Write three subjects and recommend one.

## Add the sections

Call `giantcontext:getSiteSectionCatalogue` and look at the ids that start with `email-`, such as `email-heading`, `email-text`, `email-button`, `email-image`, `email-posts` and `email-divider`. Ask for the ones you need by id in `sections` to see their keys. Then call `giantcontext:insertElement` for each:

```json
{
  "contentType": "email",
  "contentId": "<email id>",
  "type": "email-heading",
  "words": [
    { "key": "en", "value": [{ "key": "email.heading", "value": "Rye is back on Wednesdays" }] },
    { "key": "fr", "value": [{ "key": "email.heading", "value": "Le seigle revient le mercredi" }] }
  ]
}
```

Send `words` for each language. A section without them is refused with `SECTION_WORDS_MISSING`. If you leave a language out, the server translates it and can get a word wrong, so read what it returns.

A button goes in with a placeholder link, `{{ 'content-id-of-the-page' | link }}`. Set the real one with `giantcontext:updateElement`: the button's `data-gc-id` as `elementId`, and `href` in `attributes`, as `{{ '<content id>' | link }}`.

If the email greets people by name, some contacts have none. Write a greeting that works without it.

## Read it

1. `giantcontext:getContentText` for the words in order. Proofread them.
2. `giantcontext:getContent` for `locales`. Read each other language.
3. Check each link, date and price against its page. Search the markup for `content-id-of`, which is a link nobody set.

`giantcontext:getContentPreview` pictures the email, so look at it at a phone's width as well as a computer's. No tool sends a test, so for the inbox itself ask the user to send one from the console.

## Work out who gets it

Ask who it is for, if the user hasn't said. Then:

1. `giantcontext:listSegments` for a group that fits.
2. If none does, `giantcontext:createSegment` with a description of who the people are, such as “people tagged wholesale”. Don't mention consent, opt-in or being subscribed. The server refuses that and checks consent itself for each send.
3. `giantcontext:getSegment` until `compiledAt` is filled. If `compileError` is, reword with `giantcontext:updateSegment`.
4. Read `filterTree`. It must say what the user meant.
5. `giantcontext:getSegmentPreview` gives `total`, `deliverable` and a sample. Report both numbers: “6 people, and 2 of them can be emailed.”

`giantcontext:approveSegment` records that a person looked at the group. Call it only when the user has seen the numbers and says yes.

## Ask before you publish or send

Show the subject, preheader, full text, each language and the two numbers. Then ask.

- **To publish:** `giantcontext:publishContent` makes the email ready to send. It sends nothing.
- **To send to one named person:** `giantcontext:createEmailSend` with `status: "queued"` sends at once, or at `scheduledFor`. It is a real email. Ask for each person, by name and address. Someone who can't be emailed stays that way.
- **To send to the list:** the user does this in the console. Give them the email's name and the segment's name.

Never loop `giantcontext:createEmailSend` over a list of people to get around that, even if the user asks for “everyone”. The preview shows only a sample, so you would miss people and couldn't tell who.

If a send answers `EMAIL_NOT_PUBLISHED`, publish it first, with a yes. `UNFILLABLE_NAMES` names a word in the email that no contact field fills. Fix the text.

## Hand over

Give the email's name, the subject you recommend, the segment with its numbers, what is left for the user to do in the console, and anything you couldn't check. After a send, `giantcontext:listEmailSends` shows what went out.
