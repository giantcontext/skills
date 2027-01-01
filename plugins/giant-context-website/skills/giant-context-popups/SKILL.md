---
name: giant-context-popups
description: Adds, changes or takes down a popup on a Giant Context site, such as a holiday notice, a sale offer or a newsletter sign-up that opens over the page after a delay, on scroll, as the reader leaves or from a button. Use when someone wants a popup, a modal or a pop-up announcement on their site, or wants one reworded, retimed, moved to other pages or removed. A bar that sits in the header on every page is the site's header, not a popup.
---

# Add, change or remove a popup

A popup on a Giant Context site has two parts:

- **The dialog**, a document of kind `website_dialog`. It holds what the popup says: a heading, a line or two, one button or one short form. On its own it shows nowhere.
- **Where it opens.** A `dialog` section on a page says when it opens on that page: after a delay, after scrolling, as the reader goes to leave, or only from a link. A button or link written as `{{ 'dialog:<dialog id>' | link }}` opens it on a click, from any page, the header included.

A visitor who has seen a popup that opens on its own isn't shown it again for the days its section names. That is remembered per browser. A link to it still opens it.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Note its `defaultLocale`, `enabledLocales` and `namesNeverTranslated`. Get the website app's id from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

## Read what is there

1. `giantcontext:listContents` with `website_dialog` lists the site's dialogs by name.
2. For each that could be the one the user means, `giantcontext:listCollectionReaders` with the key `dialog` and the dialog's id as `handle` lists the published pages that carry it, by a section or by a link. A page published before that index existed shows up only after its next publish.
3. `giantcontext:getContent` with `website_dialog` reads a dialog's words in every language. Keep the answer: it is the way back.
4. On each page that carries it, `giantcontext:getContentOutline` shows a section of type `dialog`. Call it again with that section's id as `elementId`. Its `<dialog>` element's attributes say when it opens: `data-gc-dialog-opens`, `data-gc-dialog-delay`, `data-gc-dialog-scroll`, `data-gc-dialog-remember` and `data-gc-dialog-phones`.

Read `giantcontext:listContentVersions` for each document you will change, and note the newest version's id.

## Write the words

Take each fact from the user, the site or its files. Don't invent a date, a discount, an opening time or a code. Ask for what is missing in one message. Keep it to one short ask: a heading, a sentence or two, and one button or one form.

**A new dialog.** Call `giantcontext:createContent` with `website_dialog`, the website app's id and a `name`. Nothing shows it yet, so making it is safe. The name is what a screen reader announces when the popup opens, so make it plain, such as "Holiday hours".

Then add its sections with `giantcontext:insertElement`, as on a page. `giantcontext:getSiteSectionCatalogue` with `host` (the site's address without `https://`) lists the sections. Send words for every language the project serves. A button goes in with a placeholder link: set the real one with `giantcontext:updateElement`, as `{{ '<content id>' | link }}`. An existing form is chosen by setting `data-gc-form-ref` to the form's id on the element that carries it.

**An existing dialog.** Change its words with `giantcontext:updateElement`: the element's id, and `words` for each language. A dialog is live on save on every page that carries it, so ask first.

**Look at it.** `giantcontext:getContentPreview` with `website_dialog` and the dialog's id pictures its words in the site's look, at `mobile` and `desktop`. It doesn't show the popup opening over a page. Read the other languages in `locales` from `giantcontext:getContent`.

## Choose where and when it opens

Ask which pages, and when, if the user hasn't said. Read the `dialog` section's settings and their choices with `giantcontext:getSiteSectionCatalogue` and `sections: ["dialog"]`:

| Setting | Values |
| --- | --- |
| `dialog` | `dialog:<dialog id>`, the dialog it opens |
| `dialogOpens` | `timer` (after a delay), `scroll`, `exit` (as the reader goes to leave), `click` (only from a link) |
| `dialogDelay` | seconds, for `timer`: `2`, `5`, `10`, `20` or `30` |
| `dialogScroll` | percent of the page, for `scroll`: `25`, `50`, `75` or `100` |
| `dialogRemember` | days before the same visitor sees it again: `0` (until the browser closes), `1`, `7`, `30` or `90` |
| `dialogPhones` | `on`, or `off` to leave phones out |
| `dialogClose` | empty shows the close button, `hidden` hides it |
| `dialogWidth`, `dialogPosition` | the choices the catalogue lists |

- The section works on a page, a post or the home page (`website_landing`). In a header, footer or layout it doesn't open by itself. A popup that should open on its own across the site needs a section on each page it opens on.
- A page holds one popup that opens on its own. Two compete for the same reader. If a page already has one, ask which one stays.
- A popup only a button opens needs no section on that page: set the button's `href` to `{{ 'dialog:<dialog id>' | link }}`.

## Ask before it goes live

Show the user:

- the dialog's words in each language, and the preview
- each page it will open on, with its address
- when it opens, on phones or not, and how long before the same visitor sees it again
- for a change or a removal, which pages change at once

A save to a dialog, or to a published page, is live within a minute. Wait for a yes. One yes covers what you showed. A restore or a timed accept is a change too, so ask before one.

## Put it on the pages

For each page, call `giantcontext:insertElement` with the page's `contentType` and id, `type: "dialog"`, and the settings:

```json
{
  "contentType": "website_page",
  "contentId": "<page id>",
  "type": "dialog",
  "settings": [
    { "key": "dialog", "value": "dialog:<dialog id>" },
    { "key": "dialogOpens", "value": "timer" },
    { "key": "dialogDelay", "value": "5" },
    { "key": "dialogRemember", "value": "7" }
  ]
}
```

With no `afterId` or `beforeId` it goes at the end of the page. It opens over the page wherever it sits. A section goes beside another section, never inside one.

**To change when it opens**, which dialog it opens, its width or its close button, put a new section in with the new settings, then take the old one out with `giantcontext:deleteElement`. The parts inside the section are locked, so they don't change one by one. A visitor who already saw the dialog still waits out the days the old section named.

## Time it

A popup has no start or end date. `dialogRemember` only spares one visitor seeing it twice.

No tool times an edit to a page. A change lands at a set time only as a ready draft: `giantcontext:listDrafts` finds one, `giantcontext:scheduleDraftAccept` with `at` (a time with its time zone, such as one ending `T09:00:00-08:00`) accepts it then, and `giantcontext:cancelDraftAccept` calls that off and keeps the draft. Drafts come from Mind, Giant Context's marketer, and cost balance. The giant-context-briefing-a-draft skill starts one.

Without a draft, say it plainly: the popup goes up when the user says, and stays until someone takes it down. Give them the end date back, and offer to take it down on that day. Never say it will come down by itself.

## Take it down

1. Find every page that carries it with `giantcontext:listCollectionReaders`, as above.
2. Ask, as above.
3. On each page, remove the `dialog` section with `giantcontext:deleteElement`, and change or remove each button that opens it.
4. Only if the user wants the words gone too, call `giantcontext:deleteContent` with `website_dialog`. It goes to the project's trash and can be restored from there. Take it off the pages first, so no page points at a dialog that is gone.

## Check the result

1. Read each changed document back with `giantcontext:getContent` or `giantcontext:getContentOutline`.
2. Call `giantcontext:listWorkflowRuns` with `sort: "createdAt:desc"` and the filter `{ "key": "type", "values": ["website-publish"] }`, and wait for the runs after your saves to finish. If one failed, `giantcontext:getWorkflowRun` names the step and the reason. Don't save again to force it.
3. Open a page it should open on, from `giantcontext:listProjectUrls`, in a private window so no earlier visit hides it. Wait for its trigger. Check a phone too if it opens on phones. If you can't open the site, say what you checked instead.
4. If something went wrong, `giantcontext:restoreContentVersion` with the version you noted puts a document back.

Finish with the dialog's name, the pages it opens on, when it opens, the date the user wants it gone if they gave one, and what you left for them to decide.
