---
name: giant-context-site-shell
description: Changes the header and footer that every page of a Giant Context site wears, such as the menu links, the header button, the footer links, the contact lines and small print, or a notice bar above the menu. Use when someone wants a link added to, moved in or taken out of the menu or the footer, new words or details in the footer, or a bar across the top of every page. A popup over the page belongs to giant-context-popups, the logo and colours to giant-context-brand, and the emails' header and footer to giant-context-email-shell.
---

# Change the site's header and footer

You change the menu, the footer and the bar above the menu. A header or footer is live the moment it is saved, on every page that wears it, so each change is shown first.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Note its `defaultLocale`, `enabledLocales` and `namesNeverTranslated`. Get the website app's id from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

## Find the header or footer

1. `giantcontext:listContents` with `website_header` or `website_footer` and the website app's id.
2. If there is more than one, find the one the user sees. `giantcontext:getContent` on the page they name, such as the home page (`website_landing`), lists the header and footer it wears as references. `giantcontext:listCollectionReaders` with the key `header` or `footer` and `handle` set to an id lists the published pages wearing that one.
3. If the change should reach only some pages, say which pages wear it before going on.

## Read it

`giantcontext:getContent` with `website_header` or `website_footer` and its id. Keep the `html` and the `locales` you read. Then `giantcontext:listContentVersions` with the same pair, and note the newest version. Both are the way back.

Each section's root carries `data-gc-section`. Two are guided library sections:

- **`site-header`:** the logo, the menu links, the phone menu, an optional language menu and an optional button.
- **`site-footer`:** an optional logo and heading, the links, which may sit in groups under headings, and a bottom line of small print and legal links.

Anything else is a section you can change freely with the element tools.

## What each part takes

In `site-header` and `site-footer`, every word changes by key, a menu link's label among them, and each part takes only the attributes its `data-gc-allows` names. Nothing can be added or deleted inside them with the element tools.

| Part | Change it with |
| --- | --- |
| A menu or footer link's words, renamed only | its key's words, with `giantcontext:updateElement` `words` or a whole save's `locales` |
| Menu links, with their drop-down links | the rows, in a whole save |
| Footer links and legal links | the rows, in a whole save |
| The header button (`header.cta`): its words and its link | `giantcontext:updateElement` |
| The footer heading (`footer.heading`) and small print (`footer.copyright`) | `giantcontext:updateElement`, words only |
| The logo | the giant-context-brand skill |
| Colours, width, alignment, and whether the button, the heading or the language menu shows | the console |

The menu in `site-header` is one list of rows. It fills both the bar on a computer and the phone menu, so one change covers both.

A part a setting turns off, such as a header button that isn't shown, isn't in the markup at all. Settings are refused by name. A person changes them in the console: the Website app, **Headers** or **Footers**, then the section's settings.

## Change the menu or the footer links

The rows sit in the markup just before the loop that prints them, as one Liquid line. Its name may differ from this one:

```liquid
{% assign links = '[{"label":{"t":"k1"},"href":"<content id>"},{"label":{"t":"k2"},"href":"<content id>"}]' | rows %}{% for item in links %}
```

- Each row is a link. `label` holds a key, `{"t":"<key>"}`, whose words are in `locales` in each language. `href` is the id of a page on this site, a full `https://` address, a `mailto:` or `tel:` address, or `dialog:<dialog id>` to open a popup.
- A row with `children` is a drop-down in the header, or a group under a heading in the footer. Its children are rows of the same shape.
- The footer has two lists: its links, and its legal links in the bottom line.
- Write a new row in the same form as the rows beside it: no spaces, and its keys in the same order.
- Inside a value, write `'`, `%`, `{`, `}`, `<`, `>` and `&` as `\u0027`, `\u0025`, `\u007b`, `\u007d`, `\u003c`, `\u003e` and `\u0026`. An address with `&` in it needs this.

To change them:

1. Get the new page's id from `giantcontext:listContents` or `giantcontext:listProjectUrls`. A page that isn't published gives a link that goes nowhere.
2. Edit the list. To add a link, put a new row where it goes, with a key the document doesn't use yet. To move one, move its row. To take one out, delete its row.
3. Write the new link's words in each language the project serves. Keep the names in `namesNeverTranslated` as they are.
4. Show the menu before and after, as a list in order, and wait for a yes.
5. Call `giantcontext:updateContent` with the `contentType`, the `contentId`, the whole `html` as you read it with only that line changed, and `locales` with every language and every key as you read them, plus the new key's words. Leave the rest of the markup byte for byte. `locales` goes by language, then by key:

```json
"locales": [
  { "key": "en", "value": [{ "key": "k1", "value": "About" }, { "key": "k3", "value": "Wholesale" }] },
  { "key": "fr", "value": [{ "key": "k1", "value": "À propos" }, { "key": "k3", "value": "Vente en gros" }] }
]
```

A save that changes anything else in the section is refused with the part it touched. Fix your change and send it again. Don't reword or rebuild the section to get around the rule. If it is still refused, the user makes the change in the console: the Website app, **Headers** or **Footers**, the section's links.

## Change words, the button or plain markup

- **The header button or the footer's words:** `giantcontext:updateElement` with the element's `data-gc-id` and `words` by language, then by key, in each language. For the button's link, `attributes` as `[{ "key": "href", "value": "{{ '<content id>' | link }}" }]`.
- **A section that isn't guided:** `giantcontext:updateElement` for words and links, `giantcontext:insertElement` with `afterId` for a new link beside another, and `giantcontext:deleteElement` to take one out. Copy the classes of the link beside it. A plain header may print its phone menu as a second copy of the links, so change both.
- **A line of contact details, such as a phone or fax number:** find where it is printed. A number written as `{{ vars.phone }}` comes from the project's variables, and changing it there changes every page. The giant-context-fact-updates skill does that. Words behind a key change with `giantcontext:updateElement`. A link row comes out of the rows.

## Add a bar above the menu

A notice on every page, such as new hours or a delivery cut-off, goes in the header document as its own section, beside `site-header` and never inside it.

Call `giantcontext:insertElement` with `website_header`, the header's id, `beforeId` set to the `site-header` root's `data-gc-id`, and `html` you write with the theme's classes:

```html
<div class="bg-primary px-6 py-2 text-center text-sm text-primary-content">
  <a class="underline-offset-4 hover:underline" href="{{ '<content id>' | link }}">{{ 'bar.notice' | t }}</a>
</div>
```

Send `words` for `bar.notice` in each language, by language, then by key. The save gives the key a new name. Take the notice's words from the user. Ask `giantcontext:getSiteSectionCatalogue` for the classes the site can style. The bar scrolls away with the page, while the menu stays at the top.

No tool takes the bar down at a set time. To end it on a date, the user takes it out then with `giantcontext:deleteElement`, or the giant-context-briefing-a-draft skill prepares the header without it and schedules the accept for that time.

A popup that opens over the page belongs to giant-context-popups.

## Ask before you save

Show the user the header or footer before and after: the menu or links in order, the words in each language, and each new link's page. Say that it is live at once on every page that wears it, and how many pages that is. Then wait for a yes. One yes covers what you showed.

To change it at a set time, such as a menu for a launch, use the giant-context-briefing-a-draft skill, which prepares a draft of the header or footer and schedules its accept.

## Check the result

1. `giantcontext:getContent` again. Check the rows, the words in each language, and that nothing else changed.
2. `giantcontext:listWorkflowRuns` with `sort: "createdAt:desc"` and the filter `{ "key": "type", "values": ["website-publish"] }`. Saving a header or footer rebuilds every page that wears it. Wait until those runs have finished. If one failed, `giantcontext:getWorkflowRun` names the step and the reason.
3. `giantcontext:getContentPreview` on the home page (`website_landing`) at `desktop`, then at `mobile`, which pictures it inside its header and footer. The phone menu is closed in the picture, so read the rows for it.
4. Open the live home page from `giantcontext:listProjectUrls` in each language, and follow each new link. If you can't open the site, say that you checked the saved markup and the preview, not the live page.

If the save went wrong, `giantcontext:restoreContentVersion` with the version you noted puts it back as a new version, live at once, after a yes.

## Report

- What changed, in which header or footer, and in which languages.
- How many pages wear it, and that they were rebuilt.
- Anything left for the console, such as a setting, the logo or a change the save refused.
