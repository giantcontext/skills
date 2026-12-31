---
name: giant-context-publish-watch
description: Finds why a change isn't showing on a Giant Context site, such as a publish that failed, a scheduled page that was refused, a translation that kept the old words or a page still saved as a draft, and fixes a missing word after a yes. Use when a saved change isn't showing on the live site, a scheduled page didn't go live, or someone asks whether everything published. Seeing what is scheduled ahead belongs to the content calendar skill.
---

# Find out why a change isn't live

Every save of a live page, every publish and every scheduled publish runs in the background as a workflow run. You find the document and the run that should have carried the change, say why the site looks the same, and fix what the page itself is missing after a yes. No tool retries a run.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Note its `defaultLocale` and `enabledLocales`. Get the app ids from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

## Find the document and where it stands

1. Find it from the person's words. `giantcontext:listProjectUrls` matches an address to a document's id and type. `giantcontext:listContents` lists a kind, drafts included.
2. `giantcontext:getContent` with its `contentType` and `contentId`. Read `status` and `scheduledPublishAt`, and keep the answer: it is the way back if a fix goes wrong.
3. `giantcontext:listContentVersions` with `sort: "createdAt:desc"`. The newest version says when the last save was, who made it (`createdByName`) and how (`source`). If no version is as new as the change the person describes, the save didn't happen here. The words may live in the header, the footer or a collection item instead.

Then match what you found:

| What you find | Why the site looks the same |
| --- | --- |
| `status` is `draft` | A save to a draft changes nothing live. It needs publishing |
| `scheduledPublishAt` is in the future | It stays a draft until that time |
| A run for it is `pending` or `running` | It is still publishing |
| A run for it `failed` | Read why, below |
| The run succeeded, and one language shows old words | That language's translation kept the default language's words |
| The run succeeded, and the page shows the old words | The page was open from before, or the words come from somewhere else |

A header, footer, layout, sidebar, dialog or form has no draft. Each save of one is live on every page that wears it.

## Read the runs

Call `giantcontext:listWorkflowRuns` with `sort: "createdAt:desc"`, `lite: false` and the filter `{ "key": "createdAt_gte", "values": ["<a little before the save, with time zone>"] }`.

| `type` | What it does |
| --- | --- |
| `website-publish` | Publishes website pages. Titled "Publishing" and the page's name after a save, "Republishing the site" for every page, or "Updating the pages that show what changed" after a collection item changed |
| `kb-publish` | Publishes the knowledge base |
| `developers-publish` | Publishes the developer docs |
| `scheduled-publish` | Publishes one item at its set time |
| `translate` | Writes a save's words in the project's other languages |
| `site-settings-publish` | Publishes the site's settings, such as its well-known files |

A publish run's `input.documents` lists what it publishes, each with its `kind` and `id`. For `kind: "content"` the `id` is the document's `contentId`. A run with no `documents` publishes every document of the app.

- `pending` or `running`: `progress` says how many steps are done of those expected, and what it waits on. Look again in 20 seconds.
- `succeeded`: the change is live. Reload the page, since one that was open before shows the old copy.
- `failed`: read why, below.

Runs a person dismissed in the console are left out. Send `includeDismissed: "true"` to see them too.

## When a run failed

Call `giantcontext:getWorkflowRun` with the run's id. Its `failures` name each step that failed and why. Its `tasks` show each try: a task with `status: "dead"` failed every try, its `attempt` says how many, and its `error` says why.

- **A page in a publish:** the run fails at `host-files` with a count of the tasks that failed. The dead `document` task names the page in its `input`, with `name` and `document`. A page that failed keeps the version that was live before. It stays so until the page is saved again or the site is published again.
- **A scheduled publish:** the reason names what blocked it: a key with no words in a language the project serves, an undefined variable, a field its data doesn't have, a private file or a private collection. The item stays a draft and its schedule is cleared.
- **A translation:** a language whose translation failed keeps the default language's words. The run fails only when every language failed. Read `locales` in `giantcontext:getContent` for the language the person named.

When the reason is in the page, such as a missing word, fix it below. When the reason is the platform's own, such as storage refusing a write or a timeout, nothing in the page needs changing. Report it with the run's title and time. The person can send it to Giant Context from the console: their account's page, on the Bug Reports tab.

Don't save a page with no change to force a new run. Don't publish twice to see if it takes.

## Ask before you fix

Show the person:

- the document, and the element or section the words sit in
- the old words and the new words, in each language you will write
- what goes live: a save to a published page is live at once, a header or footer change is live on every page, and a draft goes live only when it is published

Then wait for a yes. One yes covers what you showed. A translation you wrote is a choice, so show it.

A refusal that names an undefined variable, a private file or a private collection asks a person to decide: define the variable, make the file public, or take it out of the page. Say which, and change it only after they choose.

## Fix a missing word

1. In the `html` from `giantcontext:getContent`, find the element that prints the key: its `data-gc-key` is the key, and its `data-gc-id` is the element.
2. Call `giantcontext:updateElement` with that element and the words for each language that needs them:

```json
{
  "contentType": "website_page",
  "contentId": "<the page's id>",
  "elementId": "<the element's data-gc-id>",
  "words": [
    { "key": "fr", "value": [{ "key": "<the key>", "value": "..." }] }
  ]
}
```

3. A save to a published page starts its publish. For a draft, or an item whose scheduled publish was refused, call `giantcontext:publishContent` once with its `contentType` and `contentId`. To keep a time the person set, send `publishAt` with its time zone. A publish that is refused names what is still missing. Fix that and publish again.

## Check

1. Wait 30 seconds, then call `giantcontext:listWorkflowRuns` for a run made after the fix. Look again every 20 seconds until it ends.
2. Open the page in each language the person cares about. `giantcontext:listProjectUrls` gives each `host` and `path`. A site with several languages puts the language first, such as `/fr` before the path, and the home page of each language is `/fr` alone. Reload a page that was open.
3. If you can't open the site, `giantcontext:getContentText` shows the words in the default language as the page publishes now. Say you checked that, and not the live page.

## Did everything publish

When the person asks whether anything failed, call `giantcontext:listWorkflowRuns` with the filters `{ "key": "status", "values": ["failed"] }` and a `createdAt_gte` for the period. For each failed run, read why. Then check whether a later run published the same document and succeeded. If so, it was fixed. Report only what is still broken.

When they ask whether the site is still updating, list the runs that are `pending` or `running`, with what each publishes and how far along it is. A run waiting for a set time, such as a scheduled publish, isn't stuck.

## Report

- what didn't show, and why, in one sentence
- the run: its title, its time in the person's time zone, and its status
- what you fixed, with the link to the page
- what is left: a decision for the person, or a fault to report
