---
name: giant-context-social-accounts
description: Reviews the social accounts a Giant Context project posts to, such as which are connected, paused or about to lapse, and renames, pauses, resumes or changes the voice of one. Use when someone asks which accounts are connected, wants one to stop or start posting, or wants posts on one account to sound different. Writing a post is giant-context-social-posts.
---

# Review and change the accounts the project posts to

Each account the project posts to is a destination in the Socials app: a platform, a name, whether it is on, whether it is connected, and a voice. You read them, report, and change the name, the switch or the voice after a yes.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Get the `socials` app's id from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

## What is done in the console

Posting works on Bluesky, LinkedIn and Discord. Another platform, such as Instagram, can be shown as a link on the site and in emails, but nothing posts to it.

These have no tool. A person does them under Socials > Settings in the console:

- **Connect a new account, or reconnect one that lapsed:** the Publishing tab, then the account's Connection.
- **Replace a pasted credential:** the same place. A credential can't be read back by anyone, so changing it means pasting it again.
- **Delete an account from the list:** the Publishing tab. Its posts stay published on the platform.
- **The social links a site or an email shows:** the Links tab. Those are a separate list, and changing a destination here leaves them as they are.

## Read the accounts

`giantcontext:listSocialPublishTargets` with the socials app's id. For each row, report:

| Field | What it tells you |
| --- | --- |
| `platform` and `label` | Where it posts and what the project calls it. One platform can have several, such as two Discord channels |
| `enabled` | Whether it receives posts. Off means a post addressed to it isn't sent there |
| `hasCredential` | Whether it is connected. Without one, nothing can be sent there |
| `authorizationExpiresAt` | When the connection lapses. Past it, the account must be reconnected. Empty means it doesn't lapse |
| `lastUsedAt` | When it last published |

Give times in the user's time zone. Flag any account that lapses in the next 14 days, and any that is on but not connected.

For one account's voice, call `giantcontext:getSocialPublishTarget`. The stored credential never comes back from any tool.

## Read before you change

Call `giantcontext:getSocialPublishTarget` on the account and keep the answer. It holds the old name, switch and voice, which is your way back.

If two accounts could be the one the user means, such as two LinkedIn pages, ask which.

## Write a voice

The voice says who speaks on that account and how they write. Agents writing posts for the account follow it, and so does Mind when it writes for it. An empty voice speaks as the project, in the brand voice from `giantcontext:getProjectFoundation`.

- Say who speaks: the business, or one person. LinkedIn posts as whoever connected it, so a personal profile can carry that person's voice.
- Say how they write: plain or warm, short or long, first person or not, hashtags or none.
- Say what never goes there, such as prices or other customers' names.
- Keep it within 8000 characters. Read the brand voice first and say only what differs from it on this account.

Take the voice from the user's words, the brand voice or past posts the user points you to. Don't invent a person's way of speaking.

## Ask before you change

Show the user the account, and the old and new value of each field you would change. Then say what follows:

- **Pausing:** from now on, posts addressed to it, scheduled ones included, aren't sent there. Turning it back on doesn't send what it missed. No tool lists scheduled posts, so ask the user to look under Socials > Posts in the console for any due on that account.
- **Resuming:** posts sent or due after this reach it again.
- **A new name:** only the name in Giant Context changes. The platform's own name for the account stays.
- **A new voice:** only posts written after it follow it. Posts already made keep their words.

Then wait for a yes. One yes covers the list you showed.

## Make the change

`giantcontext:updateSocialPublishTarget` with the account's id and only the fields that change:

```json
{ "enabled": false }
```

```json
{ "voice": "The bakery speaks, in the first person plural. Short, warm, one idea a post. No hashtags." }
```

- `label` is the account's name in Giant Context, 1 to 200 characters.
- `enabled` is `true` or `false`.
- `voice` replaces the whole voice. To add a line, send the old voice with the line added. `null` or an empty voice speaks as the project again.

Leave the credential alone. No tool changes it.

## Check the result

Read the account back with `giantcontext:getSocialPublishTarget` and compare each field with what you sent. If something is wrong, send the old values you kept.

## Report

- Each account, with its platform, name, whether it is on and connected, and when it lapses.
- What you changed, old and new.
- What is left for the console: connecting, reconnecting, a credential, deleting an account, the site's social links, scheduled posts to check.
