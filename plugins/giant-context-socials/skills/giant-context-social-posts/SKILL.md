---
name: giant-context-social-posts
description: Writes and sends social posts that share a page, blog post, event or announcement from a Giant Context project, worded for each connected account, now or at a set time. Use when someone wants something shared, promoted or scheduled on LinkedIn, Bluesky or Discord through Giant Context. A product release is giant-context-releases, and the accounts themselves are giant-context-social-accounts.
---

# Share something on the project's social accounts

You write one text per account, show them, and send or schedule the post after a yes. A sent post can't be edited or taken down from here, so the yes comes first.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Get the `socials` app's id from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

## What the tools can't do

No tool lists, edits or deletes a social post, and none reads likes, replies or reach. Mind's own writer for posts isn't on the server either, so you write the text. Say so when the user asks. A person does these in the console:

- **Fix or stop a post that hasn't gone:** open it under Socials > Posts, then edit it, clear its time to return it to a draft, or delete it.
- **A post that has gone out:** it stays on the platform. Giant Context can't edit or delete it there, so the person removes it on the platform itself.

## Pick the accounts

1. `giantcontext:listSocialPublishTargets` lists where the project can post. Use those with `enabled` and `hasCredential` true, and only the ones the user named. If `authorizationExpiresAt` has passed, the account must be reconnected under Socials > Settings > Publishing in the console before anything reaches it.
2. `giantcontext:getSocialPublishTarget` on each one for its `voice`: who speaks there and how they write. Follow it. An empty voice speaks as the project, so take the voice from `giantcontext:getProjectFoundation`.

If no account is connected, stop and say so. Connecting one is done in the console.

## Read what you share

1. `giantcontext:listProjectUrls` with `search` for the page or post. It lists only what is published. A page that isn't there is not live yet, so don't link to it. Build the full address from `host` and `path`. A site with several languages puts the language first: `https://<host>/<language>/<path>`.
2. `giantcontext:getContentText` with the page's `contentType` and id for what it says.
3. For an event or an offer, take the date, time, place and price from the page or the user. Don't invent one, and don't round a price.

If the page goes live later, schedule the post for after its publish time.

## Write one text per account

| Platform | Longest | How it reads well |
| --- | --- | --- |
| Bluesky | 300 characters, hashtags included | One to three sentences, the one thing a reader gets, then one to three hashtags a stranger would follow. Keep the words under about 230 so the link card sits under them |
| LinkedIn | 3000 characters | An opening line under 60 characters, then short paragraphs for a reader who doesn't know the business. Three to five hashtags on the last line. No address in the text |
| Discord | 2000 characters | Short and spoken, for people who already joined. No hashtags |

- Say one thing: what it is and who it helps.
- Use the words the page uses for prices, dates and names.
- Write in the language the account posts in. Ask when you can't tell.
- If the user asks for versions, write them and send nothing.

The link goes as data, not in the text. Bluesky and LinkedIn show a card for it, with a picture when the page is on the project's site. Discord adds the link after the text.

A picture goes in `media` as `file:<id>`, from `giantcontext:searchFiles`. Only a public image is posted, and its alt text goes with it, so check both with `giantcontext:getFile`. Bluesky takes up to 4 pictures, Discord 10 and LinkedIn 20.

## Ask before you post

Show the user:

- each account's name and platform, with its full text
- the link and any picture
- now, or the time with its time zone, said back in the user's time zone

Then wait for a yes. One yes covers what you showed. A request to “write” or “draft” a post isn't a yes to send it.

A post with a time goes out at that time on its own, with no further question. Say so when you ask.

## Make the post

`giantcontext:createSocialPost` with the socials app's id and:

```json
{
  "content": "<the text most accounts share>",
  "link": { "url": "https://<host>/<path>" },
  "targets": [
    { "publishTargetId": "<bluesky account id>", "textOverride": "<the Bluesky text>" },
    { "publishTargetId": "<linkedin account id>", "textOverride": "<the LinkedIn text>" }
  ]
}
```

- Name every account in `targets`. An account whose text differs from `content` gets its own `textOverride`.
- To schedule, add `scheduledAt` as a time with its offset, such as `T10:00:00-05:00` at the end. Check the day and the offset against what the user said.
- With a time, a text too long for its platform is refused with 422, naming the account. Shorten it and make the post again. Without a time the draft is saved as it is, so check each length yourself.

Read it back with `giantcontext:getSocialPost` and compare each account's text with what you showed. If a word is wrong, don't send it. Ask the user to delete that draft under Socials > Posts in the console, and make a new one.

## Send it

Skip this for a scheduled post: it goes on its own.

`giantcontext:publishSocialPost` with the post's id. Each account gets its own outcome in `targets`:

| Status | What to do |
| --- | --- |
| `published` | Keep `platformUrl`. |
| `content_refused` | The platform refused the words. Report `error`. Sending again repeats the same words, so make a new post for that account alone, after a yes. |
| `unavailable` | The platform didn't take it now. Try again later with `publishTargetIds` set to that account alone. |
| `host_failed` | Giant Context failed before the platform was reached, such as a picture it couldn't read. Report `error`, fix it, and try again for that account alone. |
| `indeterminate` | No answer came, so the post may be out. Never send it again. Ask the user to look at the account. |

A 409 means the post is already going out, or has no account left to send to. Read it with `giantcontext:getSocialPost` before anything else.

If the answer to a send is lost, read the post with `giantcontext:getSocialPost`. Never send a second time to find out.

## Report

- Each account, with the link to its post, or the time it goes out in the user's time zone.
- Any account that didn't take it, and why.
- What is left for the console: a fix or a delete under Socials > Posts, a reconnection, a post to remove on the platform.
