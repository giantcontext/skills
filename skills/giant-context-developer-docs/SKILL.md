---
name: giant-context-developer-docs
description: Keeps the hand-written guides in a Giant Context developer portal in step with the synced API reference and SDK, writes new guides and quickstarts, and organizes the guides' categories. Use when an API or SDK changed, a developer guide is out of date or names a method that no longer exists, or someone asks for a new developer guide, quickstart or doc category. The API reference pages come from the synced spec and change only by a resync in the console.
---

# Keep developer docs in step with the API

A developer portal has two halves. The API reference and the SDK methods come from the synced OpenAPI spec and SDK, and nothing here edits them. The guides are written by hand, filed in categories, and fall behind when the API changes. You compare the two, fix the guides, and write new ones from the reference.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it when you ask for a yes. If several fit, ask which one. Note its `defaultLocale` and `enabledLocales`. Get the `developers` app's id from `giantcontext:listProjectApps`. Each call below that takes an `appId` takes this one.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

## Read the reference

1. `giantcontext:listDevelopersApiGroups`: how the reference is sectioned, with each group's `endpointCount`. `search` finds a group by name or tag.
2. `giantcontext:listDevelopersSdkMethods`, every page. Each method has its `name`, the `endpoint` it calls (`method`, `path`, `operationId`, `summary`) and `snippets`, one per language (`typescript`, `python`, `curl`), each with its `signature`. Send `lite: true` to leave the snippets out while you scan, and leave it off when you need them. `search` matches a method's name or its endpoint.
3. The same tool with `{ "key": "matched", "values": ["false"] }` in `filters` lists the methods that match no endpoint. Those mean the SDK and the spec have drifted apart. Give the user the total.

If a group or method the user expects is missing, the last sync may be behind or may have failed. A resync is done in the console, under Apps > Developers > Settings. No tool here starts one. A resync spends from the balance, and it shows on the bill as SDK documentation.

## Read the guides

1. `giantcontext:listContents` with `developer_doc`, drafts included.
2. `giantcontext:listDevelopersDocCategories`: the category tree, with each one's `children`.
3. `giantcontext:getContentText` on each guide for its words, and `giantcontext:getContent` with `developer_doc` when you need the exact code in a sample. Keep what you read of any guide you will change.
4. `giantcontext:searchSources` with `sourceTypes` set to `developer_doc` finds the guides that mention a method, an endpoint or a topic.

## Find what is out of date

For each guide, list each SDK method, endpoint path and parameter it names. Check each against the reference:

- A method name that `giantcontext:listDevelopersSdkMethods` doesn't return was removed or renamed. Look for its replacement by the same endpoint `path` or `operationId`.
- An endpoint path that no method's `endpoint` has was removed or moved.
- A call whose arguments differ from the method's `signature` has changed.
- A sample that differs from the method's own snippet in what it does needs the snippet's version.

Give the user a table: guide, what it names, what the reference says now, and the fix. Change nothing until the user picks.

## Write or fix a guide

- Take every method name, signature and snippet from `giantcontext:listDevelopersSdkMethods`. Never write an SDK call from memory: it may not exist.
- Take the package name and install command from a guide that has them, or from the user. Don't guess them.
- Take limits, quotas and error codes from the material or the user. If a number isn't written anywhere, ask for it.

**A new guide.** Call `giantcontext:createContent` with `developer_doc` and the developers app's id:

```json
[
  { "key": "name", "value": "Python quickstart" },
  { "key": "slug", "value": "python-quickstart" },
  { "key": "status", "value": "draft" },
  { "key": "title", "value": { "en": "...", "fr": "..." } },
  { "key": "excerpt", "value": { "en": "...", "fr": "..." } },
  { "key": "categoryIds", "value": ["<category id>"] }
]
```

Send `status` as `draft` each time. A guide's address is its slug under the portal's docs, whatever its category. `giantcontext:getContentRegister` lists the other fields a guide takes. Then add the body with `giantcontext:insertElement`, one element per call. `giantcontext:getSiteSectionCatalogue` lists the library's elements: `code-sample` carries a language label and line numbers, and `code-block` is plain. Code stays as written. Send the prose around it in each language, and read what the server translated.

A quickstart takes this order: install, set up an API key, one call that reads something, what comes back, and where to go next.

**A guide that exists.** `giantcontext:getContentOutline`, then again with an `elementId` for that element in full. Keep it. Change it with `giantcontext:updateElement`. A new slug, sent with `giantcontext:updateContentMeta`, moves a published guide to a new address and keeps a redirect from the old one.

## Organize the categories

| Change | How |
| --- | --- |
| Add a category | `giantcontext:createDevelopersDocCategory`: `name`, a `slug` unique in the portal, `title`, and optionally `description`, `parentId` to nest it and `order`. A category is a page of its own, live when saved |
| Rename one, or change its description | `giantcontext:updateDevelopersDocCategoryMeta`: `name`, `title` and `description` only. Live when saved |
| File a guide, or move it in the menu | `giantcontext:updateContentMeta` with `developer_doc`: `categoryIds` replaces the whole list, and `order` sets its place |
| Delete a category | `giantcontext:deleteDevelopersDocCategory`. It goes to the project's Trash and can be restored. Its guides stay published and leave the category, and its sub-categories move to the top |
| Change a category's slug, parent, order or icon | Not with these tools. The user does it in the console, under Apps > Developers > Categories |

Read a category with `giantcontext:getDevelopersDocCategory` before you change it, and keep the answer. Send `title` and `description` in each language. The server fills in a missing language by machine, so read it back.

## Ask before you change what is live

Show the user:

- the project and the portal
- for a new or changed guide, the preview from `giantcontext:getContentPreview`, its address, its languages, and each method it names with where you took it from
- for a change to a published guide, the old and new words or code
- for a category added, renamed or deleted, what readers will see, since it is live when saved
- for a new slug, the old and new address

Then wait for a yes. A request to "write" a guide isn't a yes to publish it. One yes covers what you showed.

Then `giantcontext:publishContent`. Publishing a guide also adds it to what the developer docs assistant answers from.

## Check the result

1. `giantcontext:listWorkflowRuns` with `sort: "createdAt:desc"` and the filter `{ "key": "type", "values": ["developers-publish"] }`. If a run made after your change is still going, look again in 20 seconds. If it failed, `giantcontext:getWorkflowRun` names the step and the reason. Report both, and don't save again to force it.
2. Open each guide from `giantcontext:listProjectUrls`, with the filter `app` set to `developers`, in each language.
3. Run a code sample only when the user has the SDK and a test key and agrees, and only one that reads. A sample that creates, changes or deletes acts on real data. Name each sample that failed and why.
4. If you can't open the site, `giantcontext:getContentText` shows the words as they would publish. Say you checked that and not the live page.

If something went wrong, show the user what is live and what you kept, and send back what you kept after a yes.

Tell the user what changed with a link to each guide, the methods that drifted and their total, what needs a resync in the console, and the facts they still have to give.
