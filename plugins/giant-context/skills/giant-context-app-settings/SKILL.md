---
name: giant-context-app-settings
description: Reads and changes the app-wide settings of a Giant Context project, such as who is told about new form entries, the website's name, its bot check, the layout new pages and posts start from, and how the CRM links people to companies. Use when someone wants a notification, a site-wide switch or another setting that covers a whole app changed. The chat's settings, the email sender's details and the llms.txt text have their own skills.
---

# Change an app's settings

Each app in a project has a few settings that hold for the whole app, not for one page, form or email. You read them, change the keys the user asked about, and check what followed from the save.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project and the app

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Note its `defaultLocale` and `enabledLocales`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

Call `giantcontext:listProjectApps` and pick the app by `appType`. `giantcontext:getProjectApp` reads one app in full.

## Which skill holds which app

| App | Skill |
| --- | --- |
| forms, website, crm, kb, developers | This one |
| chat, every setting: instructions, who is told, showing it on the site, its daily limit | giant-context-chat-tuning |
| email, the sender's name, address, contact and reply address | giant-context-email-shell |
| website `llmsTxt` | giant-context-crawler-files |

## Read the settings, and keep them

Call `giantcontext:getAppSettings` with the app's id. It returns:

- `settings`: what is set now. Keep the whole answer. It is the way back.
- `schema`: every key the app takes, each with a description. This is the list to work from. A key outside it is refused.
- `summary`: what the settings govern.

A key that isn't in `settings` has its default, and the key's description in `schema` says what that is. `NO_APP_SETTINGS` means the app type has none, and the message names the types that do.

| App | Key | What it holds |
| --- | --- | --- |
| forms | `notifyUserIds` | The members told about each entry to any form in the app, by email, push and in the console. Empty tells nobody |
| forms | `publicBudget` | `perVisitor` and `perSite`, the most entries strangers can send in a UTC day |
| website | `siteName` | The name added to each page's title and to its share card |
| website | `pageDesign`, `postDesign` | The layout, header and footer a new page or post starts from, and that a page with no layout of its own takes |
| website | `botCheck` | Whether each form on the site asks Google's bot check before an entry is kept |
| website | `publicBudget` | The most site searches strangers get answered in a UTC day |
| crm | `companyMatching` | `off`, `link` (link a person to the company whose website has their email's domain) or `create` (the same, and a domain no company has makes a new company) |
| crm | `duplicateSignals` | Which likenesses put two people on the console's Duplicates list. Unset means all three, an empty list turns it off |
| kb, developers | `rootUrl` | Where every page of the app lives |
| kb, developers | `brandingId` and the layout keys | The brand and the layouts the app's pages use |

## Work out the new value

A save replaces each key you send, whole. Send the full value of each key, with the parts you aren't changing:

- **A list,** such as `notifyUserIds` or `duplicateSignals`: what is there now plus the change. Sending one id tells only that person.
- **An object,** such as `botCheck`, `pageDesign` or `publicBudget`: every part of it, as you read it, with your change.
- **`null`** clears a key back to its default.

**Who is told.** `notifyUserIds` holds organization members' `userId`, not their member `id`. Find each with `giantcontext:listOrganizationMembers` and `search`. Turn the ids you read back into names for the user, and say which ids match nobody: those people left and aren't told. Only a current member who can reach the project is told. Someone outside the organization can't be picked until a person invites them in the console, under Organization settings, Invitations. The list covers every form in the app. No form has a list of its own.

**The default layout.** `pageDesign` and `postDesign` name a layout, a header and a footer by id. Find them with `giantcontext:listContents` and `website_layout`, `website_header` or `website_footer`, and match the user's words to their names. Changing what a header or footer says is a different job, the site shell's.

**The bot check.** `botCheck.on` turns it on or off. `whenUnreachable` says what happens when Google doesn't answer: `hold` keeps the entry, marked, and adds no person and sends no mail. `accept` takes it as checked. `refuse` keeps nothing and asks the visitor to try again later. Send both parts.

**Company matching.** `link` and `create` act on each person whose email arrives from then on. A free-mail domain never matches, and a person who has a company keeps it. With `create`, each domain no company has becomes a new company, so say that before the user picks it.

**A new root.** A changed `rootUrl` moves every page of the knowledge base or developer docs. The old addresses answer nothing afterwards. Offer redirects from the old addresses with the giant-context-broken-links skill.

## What a save changes

| Key | What follows the save |
| --- | --- |
| website `siteName`, `pageDesign`, `postDesign` | The whole site republishes |
| website `botCheck` | The pages that show a form are rebuilt |
| kb or developers `rootUrl` | Every page of the app moves, and the website republishes |
| `publicBudget` | Today's limit changes at once |
| forms `notifyUserIds`, crm keys | The next entry or the next person follows the new setting. Nothing already sent or linked changes |

A page with a layout of its own keeps it.

## Ask before you save

Show the user:

- the project and the app
- each key you will send, with the old value and the new value, in words: names for people, names for layouts
- what follows the save, from the table above

Then wait for a yes. One yes covers the keys you showed. A change to a key the user didn't mention is a new question.

## Save

Call `giantcontext:updateAppSettings` with the app's id. `settings` is a list of keys and values, with only the keys that change:

```json
{
  "settings": [
    { "key": "notifyUserIds", "value": ["<a member already there>", "<the new member>"] }
  ]
}
```

`UNKNOWN_APP_SETTING` names a key the app doesn't take. `INVALID_APP_SETTINGS` names the key and what is wrong with its value. Fix that one key and send it again. A refusal for permission means the user's role can't change app settings. A project owner or admin makes the change, in the app's settings in the console.

## Check

1. Call `giantcontext:getAppSettings` again and compare each key with what you sent.
2. For a change that republishes or rebuilds pages, wait 30 seconds, then call `giantcontext:listWorkflowRuns` with `sort: "createdAt:desc"` and the filter `{ "key": "type", "values": ["website-publish"] }`. Find the run made after your save, such as "Republishing the site", and look again in 20 seconds while it runs. If it failed, `giantcontext:getWorkflowRun` names the step and the reason. Report both, and don't save again to force it.
3. Open a page that shows the change, from `giantcontext:listProjectUrls`, in each language. For the site name, read the page's title. For the bot check, open a page with a form. For a new root, open a page at its new address. If you can't open the site, say what you checked in its place.
4. For who is told, no tool sends a test entry. Ask the user to send one from the live form, or wait for the next one.

If something went wrong, send the old values you kept.

## What a person does in the console

No tool changes these:

- the website's robots.txt, cookie banner and tracking: the website's Settings, on its Robots.txt, Cookies and Tracking tabs
- an app's name and description
- inviting someone who isn't in the organization yet: Organization settings, Invitations

## Report

Say which keys changed, from what to what, in words. Say what republished and whether the run finished, with a link to a page that shows it. Name what is left for the user, such as a test entry.
