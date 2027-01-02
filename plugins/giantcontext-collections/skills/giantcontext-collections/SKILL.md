---
name: giantcontext-collections
description: Keeps a Giant Context collection up to date, such as a menu, price list, team, events or roadmap. Use when someone asks to add, change, reorder, hide, remove or check items in a list on their Giant Context site, or sends a new version of that list.
---

# Keep a Giant Context collection up to date

A collection is a list that a Giant Context site prints on its pages. Change the item and each page that shows it follows. Leave the page's HTML alone.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and tell the user this skill needs the Giant Context connector or the `giantcontext` plugin.

This skill covers the lists a project defines for itself, plus the website's `team`. Don't use it for `posts`, `pages`, `articles`, `categories`, `vars` or `legalDocuments`, which have their own rules.

## Find the project and the collection

1. Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it when you ask for a yes. If several fit, ask which one.
2. Note the project's `defaultLocale`, `enabledLocales` and `namesNeverTranslated`.
3. Call `giantcontext:getCollectionRegister` and find the collection by its `label` and `description`, since its `key` may differ from the user's word for it. The answer is long. If your client saves it to a file, search the file for the collection.
4. If the collection has `"scope": "app"`, as `team` does, get the app's id from `giantcontext:listProjectApps` and send it as `appId` in each collection call below.

If no collection holds what the user describes, say so and stop. The words may be typed into a page.

Look the ids up each time.

## Read the fields

Take the fields from the register. Don't guess them from the item you see on the page.

| Look at | It tells you |
| --- | --- |
| `writes.create` | The fields a new item takes, and which are `required` |
| `writes.update` | The fields you may change. One that accepts `null` can be emptied |
| `authored.fields.properties` | Each field's type, its choices (`enum`), and whether it is `localized` or `private` |
| `visibility` | `private` means no page prints this collection |
| `address` | Present when each item has a page of its own |

How to write each kind of value:

- **`localized: true`**: one value per language, `{ "en": "...", "fr": "..." }`, using the project's own `enabledLocales`. In `team`, the fields described as "One per language" work the same way.
- **`enum`**: one of the listed values, spelled the same. The listing may show it in each language. Send the plain value from the register.
- **`format: "date"`**: `YYYY-MM-DD`.
- **`format: "item"`**: the id of an item in the collection the field names. Look it up with `giantcontext:listCollectionItems`.
- **`format: "image"` or `"file"`**: the id of a file in the project. Find it with `giantcontext:listFiles`. A page can't print a private file, so check `isPublic`.
- **`private: true`**: hidden from the site. Never copy its value into a public field.

If the change needs a field or a choice that doesn't exist, tell the user and stop there. Adding one changes the whole collection, and a page may need work before it shows.

## Read the items

Call `giantcontext:listCollectionItems` with `pageSize: 100`. If `meta.pageCount` is above 1, read the other pages too. If `meta.total` is in the thousands, a program is likely writing the list, so check with the user before you read or change it by hand.

The listing holds what the site's pages receive. It leaves out drafts, private fields, `position` and `status`, and by default long text. Call `giantcontext:getCollectionItem` with an item's id to get all of it, and do that for each item you plan to change. Keep the answer: it is how you undo.

Match on what the item is, since the user may name it differently. If two items could fit, or none does, ask. An item the user expects but you can't find may be a draft, or a team member who is switched off. Ask the user to look in the console, under Apps > Collections for a draft or in the website's team list.

## See where the items show

Call `giantcontext:listCollectionReaders` with the collection's key. It returns the published documents that print the collection, by id. Read each page of the answer.

- `kind: "content"` is a page. Match its `id` in `giantcontext:listProjectUrls`.
- `kind: "landing"` is the app's home page. Its `id` there is the app's id, so match the row in `giantcontext:listProjectUrls` with `type: "landing"` and the same `app`.
- `kind: "item"` is an item's own page, which `giantcontext:listProjectUrls` lists by the item's id.

For a new item, a reorder or a change to a field that sorts or groups, read the page with `giantcontext:getContent` (`website_page` for a page; `website_landing` for the website's home page, with the landing's id from `giantcontext:listProjectUrls`). Find the `{% for %}` loop and any `where`, `sort`, `slice` or `limit` near it. They decide which items a visitor sees. For example, a page with one block per category prints nothing for an item in a category it has no block for. Tell the user when a change won't show.

## Ask before you write

A save to a published item goes live within a minute. Show the user:

- the project and the collection
- each item, with the old value and the new value of each field, in every language
- the pages that will change

Then wait for a yes. One yes covers the whole list you showed. Skip the question when the user has already named the item and given the exact new value, and there is nothing left for you to choose. A translation you wrote is a choice, so show it.

When the user sends a whole new list, such as a photo, a PDF or a spreadsheet, compare it with the current items and show what to add, change and take off. Never treat an item missing from the new list as one to delete. Ask.

Don't invent a price, a date, an allergen or a person's details. If a required field is missing, ask for it.

## Write in every language

Write each localized field in all of the project's `enabledLocales`. If the user gives the words in one language, translate them and show the translation with the change. Keep the names in `namesNeverTranslated` as they are, and follow the wording of the items beside it.

When you change one language, send the whole value with every language in it, so the others aren't lost or left out of date. If an existing item lacks a language, tell the user and offer to fill it in.

## Change an item

Call `giantcontext:updateCollectionItem` with the item's id and only the fields that change:

```json
[
  { "key": "price", "value": 5 },
  { "key": "description", "value": { "en": "...", "fr": "..." } }
]
```

Send a field that holds a list or an object whole, with the parts you aren't changing. To empty an optional field, send `null`.

Leave `slug` alone unless the user asks. A new slug moves the item's page to a new address.

## Add an item

1. Check that the list doesn't have it under another name.
2. Pick a `position`, a whole number. The lowest prints first. Call `giantcontext:getCollectionItem` on the two items it goes between and choose a number between theirs. If there is no free number, show the user which items you would renumber.
3. Call `giantcontext:createCollectionItem` with the required fields, the others you have, the position and the status:

```json
[
  { "key": "name", "value": { "en": "...", "fr": "..." } },
  { "key": "price", "value": 4 },
  { "key": "position", "value": 35 },
  { "key": "status", "value": "published" }
]
```

Send `"status": "draft"` when the user wants to look first. A draft stays off the site until you update `status` to `published`. `team` has no `status`: it uses `enabled`, `true` or `false`.

## Take an item off the site

Send `status: "draft"`, or `enabled: false` for `team`. The item keeps its content, and you can put it back.

Call `giantcontext:deleteCollectionItem` only when the user asks to delete. It moves the item to the project's Trash, where it can be restored for 30 days. First check whether items in another collection point to it.

## Check the result

1. Read the item back with `giantcontext:getCollectionItem` and compare it with what you sent.
2. Wait for the publish. For an item with a page of its own, the save answers with a `publishRunId`. That run covers the item's own page. A second one, titled "Updating the pages that show what changed", rebuilds the pages that list it. Wait 30 seconds, then call `giantcontext:listWorkflowRuns` with `sort: "createdAt:desc"` and the filter `{ "key": "type", "values": ["website-publish"] }`. If a run made after your save is still going, look again in 20 seconds.
3. Open the pages you found above and look for the change. If a page was open before, reload it. `giantcontext:listProjectUrls` gives each page's `host` and `path`. A site with several languages puts the language first: `https://<host>/<language>/<path>`. Check each language. A site with one language uses the path as it is.
4. Judge by what a visitor sees. A page can hold an item in its HTML and hide it.
5. If a run failed, `giantcontext:getWorkflowRun` lists its `failures` with the step that died first. Each one gives the step, the page it was publishing in `name`, and that step's own error in `reason`. A `host-files` failure only counts the pages that died. Report each page and its reason, and don't save again to force it.
6. If you can't open the site, `giantcontext:getContentText` shows the page's words in the default language as it would publish now. Tell the user you checked that and not the live page.

If something went wrong, send the old values you kept.

Tell the user what changed, with a link to a page that shows it. If you saw the old value typed elsewhere, such as in a page's text or a PDF the page links to, say where, because the collection doesn't update those.
