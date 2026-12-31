---
name: giant-context-whats-changed
description: Reports what changed in a Giant Context project over a period and who changed it, covering saves to pages, posts, emails and the site's header and footer, publishes, deletes, accepted drafts and failed runs, and changes nothing. Use when someone asks what happened on their site this week, who edited a page, or where they left off. Putting something back belongs to the undo skill.
---

# Say what changed in a project

You read the records the project keeps for a period and write one account: what changed, who changed it, when, and what is still open. Nothing here changes anything.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project and the period

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Get the app ids from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

Take the period from the person's words. Without one, take the last seven days and say so. Write each date filter as a time with its time zone, and give times back in the person's time zone.

## Where each change is recorded

| Change | Read with | Who |
| --- | --- | --- |
| A save to a page, post, article, doc, email, form, header, footer, layout, sidebar or dialog | `giantcontext:listContents`, then `giantcontext:listContentVersions` | `createdByName` and `source` on each version |
| A publish, translation, import or other work in the background | `giantcontext:listWorkflowRuns` | `userId` on the run |
| A delete | `giantcontext:listProjectTrash` | `deletedByName` |
| A draft accepted, rejected or waiting | `giantcontext:listDrafts` | `reviewedBy` |
| The signed-in person's own actions | `giantcontext:listMyActivities` | them |

A version's `source` says how the save was made:

| `source` | Made by |
| --- | --- |
| `editor` | A person in the console |
| `mcp` | An agent through this server |
| `api` | The API or one of the SDKs |
| `draft` | An accepted draft |
| `mind` | Mind, the platform's AI marketer |
| `revert` | A restore of an older version |

A person's saves from one place within ten minutes fold into one version. Each agent edit and each restore is its own.

To put a name to a `userId` or `reviewedBy`, call `giantcontext:listOrganizationMembers` with `lite: false` and match `userId`. A run with no `userId` names no person, so say the platform ran it.

## Read the saves

1. For each kind of document the project's apps hold, call `giantcontext:listContents` with the `contentType` and the app's id: `website_page`, `website_post`, `website_header`, `website_footer`, `website_layout`, `website_dialog`, `form`, `email`, `kb_article`, `developer_doc` and the rest. `giantcontext:getContentRegister` lists every kind. The list has no date filter, so read every page of it and keep the rows whose `updatedAt` falls in the period.
2. For each of those, call `giantcontext:listContentVersions` with `contentType`, `contentId`, `sort: "createdAt:desc"` and the filter `{ "key": "createdAt_gte", "values": ["<start of the period>"] }`. Each version has its number, `source`, `createdByName`, `summary` and `createdAt`.
3. When the person asks what exactly changed on one document, call `giantcontext:getContentVersion` on the version and on the one before it, and compare their words. Say the old words and the new ones. Don't describe a change you didn't compare.

A save to a header, footer, layout, sidebar, dialog or form is live at once on every page that wears it. A save to a page or post is live only if it is published. Say which.

## Read the work in the background

Call `giantcontext:listWorkflowRuns` with `sort: "createdAt:desc"`, `lite: false` and the filter `{ "key": "createdAt_gte", "values": ["<start of the period>"] }`.

- Group the runs by `type`, such as `website-publish`, `translate` and `onboarding-migrate`. The `title` says what each run did, such as "Publishing" and a page's name.
- For a run that `failed`, `giantcontext:getWorkflowRun` gives the step and the reason in `failures`. Check whether a later run of the same kind succeeded for the same document. If so, it was fixed.
- A run that is `pending` or `running` is still going. One waiting for a set time, such as `scheduled-publish`, `scheduled-accept`, `scheduled-post` or `email-newsletter`, is coming up rather than done. List those apart.

## Read the deletes

Call `giantcontext:listProjectTrash` with `sort: "deletedAt:desc"`, and stop reading once the rows are older than the period. Each has its `name`, `entityType`, `deletedAt`, `deletedByName` and `expiresAt`, the time it goes for good. Say how long each can still be restored.

## Read the drafts

Call `giantcontext:listDrafts` with the filter `{ "key": "updatedAt_gte", "values": ["<start of the period>"] }`.

- `accepted` or `partially_accepted`: the draft became content. `reviewedAt` says when.
- `rejected`: turned down. `rejectionReason` says why, when there is one.
- `ready`: waiting for a person to accept or reject it.
- `failed`: `errorMessage` says why.

## Read the signed-in person's own actions

`giantcontext:listMyActivities` with `sort: "createdAt:desc"` lists what the signed-in person did and what was done to their account, with `action`, `resourceType`, `resourceName` and `createdAt`. It holds nothing about other members.

The organization's own record, of members joining and leaving, role changes and settings, isn't served here. The person reads it in the console, on the organization's page, on the Activities tab.

## Where they left off

When the person asks where they left off, list what is open:

- pages and posts saved as drafts in the period and not published
- drafts that are `ready`
- runs that failed with no later fix
- items scheduled for the coming days

## What isn't recorded here

Some changes have no history these tools can read. Say so when the question touches them:

- items in a collection, such as a menu price or a team member, and the variables
- people, companies, tags and notes in the CRM
- the brand, app settings, domains and redirects

When someone asks who changed a price shown on a page, check whether the page prints it from a collection. `giantcontext:getContent` lists the collections a page reads. A price in a collection item has no version history.

## Write the account

Write it by day, or by area when the period is long. Each line has what changed, who, when, and a link when the page is live.

```markdown
**<Period> on <project>: <n> saves, <n> publishes, <n> deletes, <n> failed runs.**

## <Day>
- <Document>: <who> <what changed>, <how: in the console, through an agent, by Mind> (version <n>). <Live, or draft>.

## Coming up
## Still open
## Not checked
```

Take every name, time and change from the records. If a version has no `createdByName`, say no name was recorded. Leave out personal details of contacts and form entries.

To see what an older version held, `giantcontext:getContentVersion` shows it. Putting it back is a change and needs its own yes, which this skill doesn't ask for. The giant-context-undo skill does that.
