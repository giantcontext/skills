---
name: giant-context-collection-setup
description: Designs a new collection on a Giant Context site, such as events, case studies or stockists, with its fields, a page for each item and the page that lists them, and changes or retires the fields of a collection that exists. Use when someone wants a new kind of repeating content, wants a hand-typed list on a page turned into a collection, wants a field or a choice added, renamed or removed, or wants a whole collection retired. Not for adding or changing the items in a list that exists.
---

# Set up a collection on a Giant Context site

A collection holds items of one kind with the same fields, such as events with a name, a date and a place. Pages print the items through a loop, and each item can have a page of its own. You design the fields, make the collection and put it on a page. You also change the fields of a collection that exists, or retire one.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

Adding, changing or hiding the items in a list that exists is a separate job. This one makes the list and changes its shape.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Note its `defaultLocale`, `enabledLocales` and `namesNeverTranslated`. Get the website app's id from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

## Check what exists

1. `giantcontext:getCollectionRegister`. Look for a collection that already holds what the user describes, by its `label` and `description`. If one fits, offer it. The answer is long. If your client saves it to a file, search the file.
2. A collection with `authored` is the project's own, and its fields can change. One without it, such as `posts`, `team`, `vars` or `articles`, belongs to an app, and its fields are fixed. Say so if the user asks to change one.
3. `giantcontext:listProjectUrls` shows the addresses in use. An item's address must not clash with a page's.
4. If the list is typed into a page now, `giantcontext:getContent` on that page. Read the entries: they become the items. Keep the answer. It is the way back.

## Design the fields

Write the fields as JSON Schema: `{ "type": "object", "properties": { ... }, "required": [...], "order": [...] }`. Each property is keyed by its name, a lowercase letter first, then letters and digits, such as `name` or `startDate`. The server takes any map whose keys are names, such as `properties` or a label in several languages, as a list of `{ "key", "value" }` pairs. Inside a pair's value, a property is written as plain JSON Schema.

| Kind | Property |
| --- | --- |
| Words | `{ "type": "string", "title": "Name", "localized": true }` |
| Long text with headings and links | `{ "type": "string", "format": "markdown", "localized": true }` |
| A date | `{ "type": "string", "format": "date" }` |
| A web address | `{ "type": "string", "format": "uri" }` |
| A picture | `{ "type": "string", "format": "image" }` |
| A file, such as a PDF | `{ "type": "string", "format": "file" }` |
| One of a few choices | `{ "type": "string", "enum": ["workshop", "tasting"] }` |
| An item of another collection | `{ "type": "string", "format": "item", "collection": "venues" }` |
| A number | `{ "type": "number" }` |
| Yes or no | `{ "type": "boolean" }` |
| A group of fields | `{ "type": "object", "properties": { ... } }` |
| A list | `{ "type": "array", "items": { ... } }` |

- `title` is the field's label in the console and on an item's page.
- `localized: true` holds one value per language. Use it for words a visitor reads.
- `private: true` keeps a field off every page, for staff notes and the like.
- `required` lists what an item can't be saved without. Keep it to the fields every item has.
- `order` is the order an item's page shows the fields in.

The collection itself takes:

- `key`: the name a page's loop reads, such as `events`. A letter first, then letters and digits. It is given once and never changes. `site`, `page` and `item` are taken.
- `label`: its name in the console, one value per language.
- `description`: what it holds, in one sentence.
- `display`: which field is each item's `title`, `description`, `image` and `date`, for cards, share cards and the console. A title is words, a choice or a number. A description is words or long text.
- `address`, when each item gets a page of its own: `base`, the folder in the address, such as `events`; `slugFrom`, the field each item's address is made from, which is words, a number, a date or a choice; `layoutId`, the layout the item pages wear; and `indexed: false` to keep those pages out of search engines.
- `isPublic: false` for a list no page prints, such as an internal supplier list. Left out, it is public.

Take the fields from what the user wants each item to show. Don't add fields for later. If they sent a list, read its columns.

## Ask before you write

What goes live, and when:

- A new collection prints nowhere until a page lists it.
- An item goes live when its `status` is `published`. With an address, its own page goes live then too, even before any page links to it.
- A section added to a published page is live at once.
- A field change rebuilds every page that prints the collection.
- A removed field takes its value out of every item.

Before you make the collection, show the user:

- the project, the key, and the label in every language
- each field: its name, its label, its kind, whether it holds one value per language, and whether it is private or required
- the address of an item, such as `/en/events/<slug>`, or that items have no page of their own
- the page that will list them, and whether that page is live
- the items you will add, with every field in every language

Then wait for a yes. One yes covers what you showed. Ask again before each step that goes live: publishing the items, then publishing the page once you have pictured it.

## Make the collection

1. **The item pages' layout.** Look in the register for another collection's `address.layoutId` and reuse it. If there is none, call `giantcontext:createContent` with `website_layout`, the website app's id and:

```json
[
  { "key": "name", "value": "Event page" },
  { "key": "forItems", "value": true }
]
```

It starts with an item's header, its fields and links to the item before and after. Nothing prints it until a collection names it.

2. **The collection.** Call `giantcontext:createCollection`:

```json
{
  "key": "events",
  "label": [
    { "key": "en", "value": "Events" },
    { "key": "fr", "value": "Événements" }
  ],
  "description": "Classes and tastings at the bakery, each with its date and place.",
  "fields": {
    "type": "object",
    "properties": [
      { "key": "name", "value": { "type": "string", "title": "Name", "localized": true } },
      { "key": "startDate", "value": { "type": "string", "format": "date", "title": "Date" } },
      { "key": "summary", "value": { "type": "string", "title": "Summary", "localized": true } },
      { "key": "details", "value": { "type": "string", "format": "markdown", "title": "Details", "localized": true } },
      { "key": "photo", "value": { "type": "string", "format": "image", "title": "Photo" } },
      { "key": "notes", "value": { "type": "string", "title": "Staff notes", "private": true } }
    ],
    "required": ["name", "startDate"],
    "order": ["name", "startDate", "summary", "details", "photo", "notes"]
  },
  "display": { "title": "name", "description": "summary", "image": "photo", "date": "startDate" },
  "address": { "base": "events", "slugFrom": "name", "layoutId": "<layout id>" }
}
```

A refusal names what is wrong, such as a display that names a field of the wrong kind. Fix it and send it again.

3. **The items.** Call `giantcontext:createCollectionItem` with the new key, once per item, with `"status": "draft"`. Write each `localized` field in every one of the project's `enabledLocales`, keeping the names in `namesNeverTranslated` as they are. A date is written `YYYY-MM-DD`. A picture is a file's id from `giantcontext:listFiles`, and a page can't print a private file.

Use only items the user gave you or that the page already lists. Don't make up sample items to fill the page. If the user has none yet, ask for two or three.

4. Read the register again. The collection's `writes.create` is what an item takes from now on.

## List the items on a page

Through the tools, a page lists a collection with a loop you write. Call `giantcontext:insertElement` with `html`:

```html
<section class="py-16 px-6">
  <div class="mx-auto max-w-5xl">
    <h2 class="text-h2" data-gc-key="">What's on</h2>
    <ul class="mt-8 grid gap-6 md:grid-cols-3">
      {% for event in events %}
      <li class="card card-border bg-base-100">
        <a href="{{ event.id | link }}" class="card-body">
          <h3 class="card-title">{{ event.name }}</h3>
          <p class="text-sm text-base-content/70">{{ event.startDate | date: '%b %-d, %Y' }}</p>
          <p>{{ event.summary }}</p>
        </a>
      </li>
      {% endfor %}
    </ul>
  </div>
</section>
```

- The loop lists the published items, in their `position` order. Drafts don't show.
- A field prints by its name. A field with one value per language prints in the page's language.
- `{{ event.id | link }}` links to the item's own page. Leave the link out when items have no address.
- The heading's words stand in place, in the default language, on an element with an empty `data-gc-key`. The server writes the other languages. Read them in the `locales` of `giantcontext:getContent` and fix a wrong one with `giantcontext:updateElement`.
- The save refuses a field the collection doesn't have, a private field and a private collection. Each refusal names what it found.
- Copy the classes of a section the site already uses, so the list looks like its neighbours. If another page already loops over a collection, search its markup for `{% for` and follow it.

The library's Collection list section takes a collection as its source only in the console's editor, where a person points its Source at the collection.

Put the loop in a new draft page, or beside a section on a page that exists. To turn a hand-typed list into the loop, add the loop next to the typed section, check it, then remove the typed one with `giantcontext:deleteElement`. On a published page each of those edits is live at once.

## Look, then go live

1. After a yes, publish the items: `giantcontext:updateCollectionItem` with `"status": "published"` for each. Each item with an address gets its own page.
2. `giantcontext:getContentPreview` on the page that lists them, with `viewport` set to `desktop`, then `mobile`. Look for empty cards, dates in the wrong form and text that runs on.
3. Open one item's page. `giantcontext:listProjectUrls` lists it by the item's id.
4. After another yes, publish a draft page with `giantcontext:publishContent`.
5. `giantcontext:listWorkflowRuns` with `sort: "createdAt:desc"` and the filter `{ "key": "type", "values": ["website-publish"] }` until the runs after your saves finish. If one failed, `giantcontext:getWorkflowRun` names the step and the reason.
6. Open the list page and an item's page in each language. A site with several languages puts the language first: `https://<host>/<language>/<path>`. If you can't open them, say what you checked in their place.

The preview shows the default language. Say you read the other languages in the items and didn't see them on the page.

## Change a field

Before any change, read the collection's `authored.fields` in the register. `giantcontext:listCollectionReaders` with the key gives the published pages that print it. For a field you will remove or reshape, call `giantcontext:getCollectionItem` on each item that holds a value in it, and keep the answers. They are the only copy once the field is gone.

Use `giantcontext:setCollectionProperty` with the key and the field's dotted path, such as `price` or `venue.city`. Its `schema` is the field as one entry of `properties`.

- **Add a field:** a new path is added last. Send `"required": true` only with a `default`, which every item without a value takes.
- **Change its label:** the same path, with a new `title`. Pages keep working, since the name stays.
- **Rename it:** the new path, with `from` set to the old one. The values move with it. A field a published page prints can't be renamed, so change the label instead, or change the page's loop first.
- **Add a choice:** send the whole `enum` with the new value in it.
- **Take a choice out:** send the `enum` without it, and `replaceOptions` such as `[{ "from": "xl", "to": "large" }]` for the items that hold it.
- **Make it private:** `"private": true`. Refused while a published page prints it.
- **Remove it:** `giantcontext:deleteCollectionProperty` with the path. Every item loses its value. Refused while a published page prints it.

Several changes at once go in one `giantcontext:updateCollection`: send `fields` whole, edited from `authored.fields`, with `renames`, `defaults` and `replaceOptions` as needed. The same call changes the `label`, `description`, `display`, `address` and `isPublic`. An `address` of `null` takes every item's page away.

Every item is carried over in the same change. A change that would leave an item invalid is refused, naming the items. Fix those items first, or send a `default`.

Before the change, show the field as it is and as it will be, the items it touches and the pages that print it. Wait for a yes.

## Retire a collection

1. `giantcontext:listCollectionReaders` with the key. `giantcontext:deleteCollection` is refused while a published page lists the collection, and the refusal names the pages. Offer to take the list off those pages first, which is live at once on each.
2. List the item pages that will go away, from `giantcontext:listProjectUrls`. Links to them will stop working.
3. After a yes, `giantcontext:deleteCollection` moves the collection and every item to the project's Trash. `giantcontext:restoreProjectTrashItem` puts them back, after a yes.

A collection that belongs to an app, such as `posts`, can't be retired.

## Report

- What you made or changed: the key, the fields, the address.
- Links to the list page and one item's page.
- What is left: items still in draft, a link to the list in the site's menu (a header change is live on every page at once), redirects for item pages that went away.
