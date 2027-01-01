---
name: giant-context-layout-fixes
description: Finds why a page on a Giant Context site looks or behaves wrong, such as a button cut off on a phone, an off-brand colour, a gap or a carousel that does nothing, and fixes it with the theme's own classes. Use when someone says a page looks broken, cramped or different on mobile, a colour is off, or something on a page doesn't work. Rewording a page and changing the theme for every page are not this job.
---

# Find and fix what looks wrong on a page

You picture the page, find the element at fault, read the CSS and the scripts behind it, change its classes, and picture it again. A fix to one element is usually one class.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

Copy this checklist and tick it off as you go:

```
- [ ] Project and page found
- [ ] Problem seen in a preview at the right width
- [ ] Element found, and which document holds it
- [ ] Classes and scripts read
- [ ] Version noted for the way back
- [ ] Yes from the user
- [ ] Fixed, and pictured again at both widths
- [ ] Live page checked
```

## Find the project and the page

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Note its `defaultLocale` and `enabledLocales`. Get the website app's id from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

Find the page in `giantcontext:listProjectUrls`. Its `search` matches a name or a path, so the address the user gave works. The row's `id` is the `contentId` the other tools take, and its `type` gives the `contentType`: `page` is `website_page`, `post` is `website_post`, and `landing`, the home page, is `website_landing`.

Ask what is wrong if the user hasn't said: on which page, on a phone or a computer, in which language, and what they expected.

## See it

Call `giantcontext:getContentPreview` with the page's `contentType` and `contentId`, and `viewport` set to `mobile` for a phone problem and `desktop` beside it. `tablet` is rarely needed. The answer is the whole page as image tiles: read them top to bottom.

The preview shows the saved page as it will publish, in the default language, inside its header and footer. If it looks right there and wrong to the user, the cause is elsewhere:

- **A publish that hasn't finished or failed.** `giantcontext:listWorkflowRuns` with `sort: "createdAt:desc"` and the filter `{ "key": "type", "values": ["website-publish"] }`. `giantcontext:getWorkflowRun` names a failed step and why.
- **Another language.** No tool pictures a language other than the default. Longer French or German words can wrap where English fits. Read that language's words with `giantcontext:getContent` (in `locales`), and ask the user to check the page in that language on their phone.
- **Dark mode.** The theme has a light and a dark set of colours. `giantcontext:getContentStyles` shows both.
- **Something that runs after the page loads**, such as a popup, a carousel or a counter. A still picture can't show it moving.

If the user says it broke recently, call `giantcontext:listContentVersions` and picture an earlier version with `versionId` in `giantcontext:getContentPreview`. Nothing is restored. Comparing the two pictures, and the two versions' markup from `giantcontext:getContentVersion`, often names the change.

## Find the element

1. `giantcontext:getContentOutline` lists the page's sections in order, each with its id, its library type and its first words. Find the one at fault.
2. Call it again with that section's id as `elementId` to read the section whole, with the `data-gc-id` of each element inside.
3. If the fault is in the header, the footer, the sidebar or the frame around the page, it isn't in the page. `giantcontext:getContent` on the page names its layout, header and footer by reference. Read the one at fault by its own `contentType` and id.

A section whose root carries `data-gc-section` came from the library. `giantcontext:getSiteSectionCatalogue` with `host` (the site's address without `https://`) and `sections` set to that type gives the library's own markup. Comparing the two shows a class someone changed or removed.

## Read the classes and the scripts

**The look.** `giantcontext:getContentStyles` on the document lists each class its markup writes and the CSS that class prints on the live site, with the theme's colour values in light and dark, and its fonts. Look for:

- `styled: false`: a class the stylesheet doesn't build, so it prints nothing. `nearest` names the closest class that does.
- A fixed width or a long line that can't wrap on a 390px screen, such as `w-[600px]`, `min-w-max` or `whitespace-nowrap` on a long label.
- Several columns with no phone version, such as `grid-cols-3` where `grid-cols-1 md:grid-cols-3` was meant. Classes without a prefix apply on a phone. `sm:`, `md:` and `lg:` start at wider screens.
- A colour written as a value, such as `bg-[#e4572e]` or `text-red-600`, where the theme's own name belongs: `bg-primary`, `text-base-content`, `bg-base-200`. A theme name follows the brand and dark mode. A value does neither.
- Padding or a text size made for a computer screen with no smaller step for a phone.

When the colour is wrong on every page, the theme itself is off. That is a change to the site's brand, which reaches every page at once, and a class on one page won't fix it.

**The behaviour.** `giantcontext:getContentScripts` lists each behaviour the document carries: its owner (the platform or a library section), the attributes in the markup it runs on (`markers`), and its code. `available` lists the section behaviours the document doesn't carry. A behaviour runs only where its markers are in the markup. A carousel that does nothing has usually lost a marker, or was pasted in as markup with none.

You can't write a script of your own, and the platform's `data-gc-*` attributes aren't yours to set. To bring back a behaviour, put the library section in again with `giantcontext:insertElement` and its `type`, or restore the version in which it worked.

## Test markup before saving

When the change is more than a class, compile it first with `giantcontext:previewSiteHtml`. Send the site as `host`, the page's id as `documentId` so its header and footer wrap it, the section's markup as `body`, and one language's words by key as `strings`. It saves nothing and returns the compiled HTML, not a picture. A word left out shows as `[missing: key]`. Sending another language's `strings` is a way to read that language in place.

## Keep the way back

Before the first change, call `giantcontext:listContentVersions` on the document and note the newest version's id. `giantcontext:restoreContentVersion` with that id puts it back.

## Ask before you fix

Show the user:

- the preview that shows the fault, at the width they saw it
- the element, its classes now and the classes you would set
- the document it is in, and whether the change is live at once

A change to a published page is live once its publish runs. A change to a header, footer, layout, sidebar, dialog or form is live on every page that wears it as soon as you save. Say how many pages that is: `giantcontext:listCollectionReaders` with `header`, `footer`, `layout` or `sidebar` and its id as `handle` lists them.

Then wait for a yes. A restore is a save too, so ask before one.

## Fix it

Call `giantcontext:updateElement` with the document's `contentType`, its `contentId`, the element's id as `elementId`, and the new class list:

```json
{
  "contentType": "website_page",
  "contentId": "<page id>",
  "elementId": "<the element's data-gc-id>",
  "attributes": [{ "key": "class", "value": "btn btn-primary w-full sm:w-auto" }]
}
```

- `class` replaces the whole attribute, so send every class the element keeps.
- Use the theme's names from `giantcontext:getSiteSectionCatalogue`, never a hex colour, a pixel width or an inline style.
- A class the stylesheet can't build is refused by name, often with the nearest that it can. Use that one, or rethink.
- In a guided library section, the section's own element takes any class. An element inside it takes a class, plus what its `data-gc-allows` names, only when it carries `data-gc-allows`. One without it is locked. For a locked part, change the section's own element, or put the section in again with other settings.
- Change the fewest elements that fix it. A fix in the header fixes every page, and a fix on one page fixes only that one.

To move an element, use `giantcontext:moveElement`. To remove one that shouldn't be there, use `giantcontext:deleteElement`, and check the id twice.

## Check the result

1. `giantcontext:getContentPreview` again at the width that was wrong, and at the other. Fix what the change moved.
2. `giantcontext:listWorkflowRuns` until the publish finishes. If it failed, `giantcontext:getWorkflowRun` says why. Don't save again to force it.
3. Open the live page at the address from `giantcontext:listProjectUrls`. A site with several languages puts the language first: `https://<host>/<language>/<path>`. Reload a page that was open before. If you can't open the site, say that you checked the preview and not the live page.
4. For a header, footer or layout, picture two other pages that wear it.

If the fix made it worse, `giantcontext:restoreContentVersion` with the version you noted.

Finish with what was wrong, what you changed and where, a link to the page, and what you couldn't see: other languages, dark mode, or anything that moves.
