---
name: giant-context-accessibility
description: Checks the pages of a Giant Context site for what stops people using them, such as pictures with no alt text, headings out of order, vague link words, unlabelled buttons and text too faint to read, then fixes what the tools can after a yes. Use when someone asks about accessibility, alt text, screen readers, WCAG or the ADA, or whether their site works for people with low vision. A page that looks broken belongs to giant-context-layout-fixes, and the theme's colours for every page to giant-context-brand.
---

# Check a site for accessibility

You read each page's markup for what a screen reader, a keyboard or weak eyes would miss, list what you find, and fix what the tools can after a yes. This is a check, not a certificate. Say so in the report.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Note its `defaultLocale`, `enabledLocales` and `namesNeverTranslated`. Get the website app's id from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

## Choose the pages

1. `giantcontext:listProjectUrls` lists every live page with its `type`, `host` and `path`. Leave out rows of type `tag` and `category`, which are listings.
2. On a site of more than 20 pages, start with the home page and the most visited: `giantcontext:getAnalyticsReport` with `dimension: "website-pages"`, `projectId`, the last 30 days and `limit: 20`. Say which pages you checked.
3. Check the header and footer once, since every page wears them. `giantcontext:getContent` on the home page lists them as references.

## Read each page

`giantcontext:getContent` with the page's `contentType` and `contentId`. Each element carries a `data-gc-id`. Each word stands in place in the default language or sits in `locales` behind its key. Look for:

| Check | What counts as a fault |
| --- | --- |
| Pictures | An `<img>` with no `alt`. An `alt` that says nothing, such as “image”, “photo” or a file name. A picture that carries words with alt text that leaves them out. An empty `alt=""` is right for a picture that is only decoration. |
| Headings | No heading at all, two `<h1>`, or a level skipped on the way down, such as an `<h2>` then an `<h4>`. A page whose body has no `<h1>` gets its first heading made the `<h1>` when it publishes, so that is fine. |
| Link and button words | “Click here”, “read more”, “learn more” or “here” with nothing to say where it goes. Two links with the same words that go to different places. |
| Buttons and links with only an icon | No `aria-label`, so a screen reader says nothing useful. |
| Forms | A field with no visible label, or a label that is only its placeholder. |
| Text against its background | Too little contrast. See below. |
| Words in other languages | An alt text or label missing or left in the default language. Read `locales` for each language. |

Then picture the page with `giantcontext:getContentPreview` at `mobile`. Look for text cut off, text over a busy picture, and links packed too close to tap.

## Check the contrast

`giantcontext:getContentStyles` with the same `contentType` and `contentId` returns each class the page writes, the CSS it prints and the theme's values. For each pair of text and the background behind it, work out the colours and their contrast ratio:

- at least 4.5 to 1 for body text
- at least 3 to 1 for large text, 24 pixels and over or bold from about 19, and for the edges of buttons and fields

A class with an opacity, such as `text-base-content/50`, mixes the text with its background, so work out the mixed colour. If the site has a dark theme, check it too.

Report the element, its classes, both colours and the ratio. A colour of the theme that fails on every page goes to the giant-context-brand skill. One element's class is changed on that element.

## Show what you found

List the faults by page, the worst first: missing alt text and unlabelled controls, then contrast, then headings, then link words. For each, quote the markup or the words and say what you would change it to. Ask which to fix.

Write alt text from what the picture shows and why it is on the page. Look at the picture with `giantcontext:getContentPreview`, or ask the user. Don't describe what you can't see. Keep alt text under about 125 characters. Leave out “image of”.

## Ask before you save

Show each change and wait for a yes. One yes covers what you showed.

- **A page's words or attributes:** the element, the old and the new, in each language. A save on a published page, a header or a footer is live at once.
- **A file's alt text:** the file, the picture and the new words. It shows wherever the file is listed, such as a gallery.

## Fix what the tools can

`giantcontext:listContentVersions` first, and note the newest version of each page you change. It is the way back.

- **Alt text on a page's picture:** `giantcontext:updateElement` with the `<img>`'s `data-gc-id`, `attributes` as `[{ "key": "alt", "value": "{{ 'picture.alt' | t }}" }]`, and `words` for that key in each language, by language, then by key. If the alt already holds a key, send only the words. Alt text is a word like any other, so it is always written behind a key.
- **A picture that is decoration:** `attributes` with `alt` set to an empty string.
- **Link words:** `giantcontext:updateElement` with the new words in each language, such as “See the wholesale price list” for “Click here”.
- **A button with only an icon:** `giantcontext:updateElement` with `attributes` holding `aria-label` as `{{ '<new key>' | t }}`, and its words in each language.
- **A faint colour on one element:** `giantcontext:updateElement` with the element's `class`, swapping the one class, such as `text-base-content/50` for `text-base-content/80`. Keep the rest of the classes as they are.
- **A heading at the wrong level:** the level is the tag itself, which no tool changes in place. In a section that isn't guided, `giantcontext:insertElement` with `afterId` set to the old heading puts in the new one, with the same classes and its words in each language, then `giantcontext:deleteElement` takes the old one out. Show both steps first. In a guided section, the level is part of the section: report it.
- **A gallery or list that prints the project's files:** the alt text comes from each file. `giantcontext:listFiles` with `mimeType_like=image/` lists the pictures, and `giantcontext:updateFile` with `altText` only sets the words. Leave `isPublic` alone. `giantcontext:listFileReferences` names what prints a file.
- **The logo's alt text:** the brand's `logoAlt`, which the giant-context-brand skill sets.
- **A form field's label:** the giant-context-forms skill.

Inside a guided section, the words of any part change by key, and a part takes only the attributes its `data-gc-allows` names. When a save is refused, the message names what is wrong. Report it for the user to fix in the console's editor. Don't reword around the rule.

## Check the result

1. `giantcontext:getContent` again for each page you changed. Read the attribute and the words in each language.
2. `giantcontext:listWorkflowRuns` with `sort: "createdAt:desc"` and the filter `{ "key": "type", "values": ["website-publish"] }`. Wait until each run has finished. If one failed, `giantcontext:getWorkflowRun` says why.
3. Open the live page if you can, and read the `alt`, `aria-label` and headings in its source. If you can't open the site, say that you checked the saved markup.

## Report

- Each page checked, with its faults, and which you fixed.
- What is left, and where a person does it: a guided section's heading level, a theme colour, a form label.
- What no tool here checks: captions and transcripts for video and audio, moving through the page by keyboard, how a screen reader reads it aloud, and documents such as PDFs. Recommend a person tries the site with a keyboard and a screen reader.
- That this is a check against common faults, not proof that the site meets WCAG or any law.
