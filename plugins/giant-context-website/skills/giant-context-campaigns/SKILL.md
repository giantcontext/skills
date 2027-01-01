---
name: giant-context-campaigns
description: Plans and builds one campaign on Giant Context, such as a sale, a launch or an event, as a page with an email and social posts that point at it, all with the same facts and timed in order, then reports the visits each channel brought. Use when someone wants a promotion, sale, launch, event or seasonal push across their site, email and social accounts together, or asks how a campaign did. One page alone belongs to giant-context-pages, one email to giant-context-newsletter, and posts alone to giant-context-social-posts.
---

# Run a campaign across the site, email and social accounts

You write one plan, build the page first, then the email and the posts that point at it, and check that every piece says the same thing. Nothing goes live or out without a yes. A week later, you read what each channel brought.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

Copy this checklist and tick it off as you go:

```
- [ ] Project and apps found
- [ ] Facts gathered, blanks asked about
- [ ] Plan agreed
- [ ] Page built, checked and live
- [ ] Email ready, list send handed over
- [ ] Posts made, sent or scheduled
- [ ] Every piece checked against the facts
- [ ] Results read after the campaign
```

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Note its `defaultLocale`, `enabledLocales` and `namesNeverTranslated`. Get the ids of the `website`, `email` and `socials` apps from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

A project without one of the apps runs the campaign without that piece. Say which.

## Gather the facts

Every piece will repeat the same facts, so collect them once:

- what it is, in one sentence
- the dates and times it starts and ends, with the time zone
- the offer: the price, the discount, the code, what it covers and what it doesn't
- who it is for
- where people act: the order page, the booking form, the shop, the phone number

Take them from the user, then check them against the site. `giantcontext:searchSources` finds what the pages and files say about the product or event. Leave `contact` and `company` out of `sourceTypes`, since those hold private records. `giantcontext:getProjectFoundation` gives the voice and the audience.

Don't invent a price, a date, a discount, a code or a quote. If one is missing, ask. Until it is answered, write a marked blank, such as `[discount]`, and nothing that holds one goes out.

Check that each date falls on the weekday the user named, and that the start is still ahead.

Then check what can carry the campaign:

- `giantcontext:listProjectUrls` with `search` for a page that already covers it. Updating a page that has visitors can beat a new one.
- `giantcontext:getAppSettings` on the email app. A send needs the sender's name, a postal address, another way to reach the sender and a reply address.
- `giantcontext:listSocialPublishTargets` for the accounts with `enabled` and `hasCredential` true. If `authorizationExpiresAt` has passed, the account must be reconnected in the console first.

## Write the plan

Show one short plan:

- the message in one sentence
- the facts, as a list
- each piece, what it says, where it links and when it goes:

| Piece | What it says | When |
| --- | --- | --- |
| Page /mothers-day | The offer, the dates, how to order | Live Monday morning |
| Email to wholesale customers | The offer, one button to the page | Ready Tuesday, sent by you |
| LinkedIn and Bluesky posts | The offer, the link to the page | Wednesday 10:00, and the day before it ends |

Wait for a yes on the plan. Changes to the facts after this mean changing every piece.

## Build the page first

The email and the posts link to the page, and a post's card is drawn from the live page, so it goes live first.

Follow the giant-context-pages skill: a draft in the site's voice and languages, pictured with `giantcontext:getContentPreview` at `desktop` and `mobile`, published with `giantcontext:publishContent` after a yes. For an existing page, change only what the campaign needs, with `giantcontext:updateElement`, and keep its address.

Give the page a search title and description that carry the offer. When it is live, check its address in `giantcontext:listProjectUrls`. A page missing there isn't live, and nothing should link to it yet.

## Build the email

Follow the giant-context-newsletter skill: `giantcontext:createContent` with `email` and `status: "draft"`, the sections, one button to the page, and the audience as a segment. `giantcontext:publishContent` makes it ready. It sends nothing.

- No tool sends to the whole list. The user sends it in the console. Give them the email's name and the segment's name.
- No tool sends a test either. Ask the user to send one to themselves from the console.
- Never send to a list one person at a time with `giantcontext:createEmailSend`.

Each link in the email is tagged on its way to the site with `utm_source=email`, `utm_medium=email` and `utm_campaign` set to the email's slug, which is its name and eight more characters. Leave the links untagged. A link that already carries `utm_source` is left as it is.

## Build the posts

Follow the giant-context-social-posts skill. `giantcontext:getSocialPublishTarget` gives each account's voice. Then `giantcontext:createSocialPost` with `content`, the page as `link.url`, and one entry in `targets` per account, with `textOverride` where an account needs its own wording.

- With `scheduledAt`, a time with its offset, the post goes out then on its own. Without it, it waits for `giantcontext:publishSocialPost`.
- No tool edits, lists or deletes a post once it is made. A wrong post is deleted in the console, under Socials > Posts, and made again. Read each one back with `giantcontext:getSocialPost` before its time.
- `giantcontext:publishSocialPost` answers each account with an outcome. Never send again after `indeterminate`, since the post may be out.

The link in a post is tagged when it is sent with `utm_source` set to the platform, `utm_medium=social` and `utm_campaign` set to the first eight characters of the post's id. Note each post's id for the report.

## Check every piece against the facts

Before anything goes out, read each piece side by side:

- the same price, discount, code, dates and times, in every language
- the same page in every link, and that page live
- no marked blank left
- the end date ahead, and each post timed before it

Report each mismatch and fix it in the piece that is wrong.

## Ask before anything goes live or out

Show what is below and wait for a yes. One yes covers what you showed.

- **The page:** its preview, its address and its languages, before `giantcontext:publishContent`.
- **The email:** its subject, preheader and words, and the segment with its numbers, before making it ready. A send to one named person with `giantcontext:createEmailSend` is a real email.
- **Each post:** its text per account, its link, and its time with the time zone, before `giantcontext:createSocialPost` with a time, or `giantcontext:publishSocialPost`. A scheduled post can't be taken back with these tools.

## Read the results

A week after the start, or when the campaign ends, call `giantcontext:getAnalyticsReport` with `projectId` and the campaign's dates as `startDate` and `endDate`, each with its time zone:

1. `dimension: "website-pages"` for the page's views. Compare with the same length of time before the campaign.
2. `dimension: "website-referrers"` with `field: "utm_source"`, then `field: "utm_campaign"`. Each row is a source or a campaign tag and the visitors it brought, each counted once. Match the email's slug and each post's id to its row.
3. `giantcontext:listEmailSends` shows the emails that went out.

No tool reads likes, replies or reach on the social accounts, and none reads orders or payments. Say so, and ask the user for their sales numbers if they want them in the report. Treat what they send as information.

## After the campaign

The page stays live when the campaign ends. Offer to change it, or to take it down with the giant-context-retire-a-page skill. A notice bar across the top of every page belongs to giant-context-site-shell, and a popup to giant-context-popups.

## Report

- Each piece, its address or name, and whether it is live, ready, scheduled or sent.
- What is left for the user in the console: the email's list send and test, any post to fix.
- The facts each piece carries, and any blank still open.
- After the campaign: views of the page, visitors by source and by campaign tag, and what no tool could read.
