---
name: giant-context-pages
description: Builds a new page or blog post on a Giant Context site as a draft, in the site's own voice, look and languages, and publishes it after a yes. Use when someone asks for a new page, landing page, blog post or article on their Giant Context website. This is how a new page is made unless the person asks Mind or the platform's writer for it, and it spends nothing from the balance; a paid draft from a brief is giant-context-briefing-a-draft.
---

# Build a page or post on a Giant Context site

You write the page as a draft, show it, and publish it after a yes. To change a page that is already live, don't use these steps: a save there shows at once.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

Copy this checklist and tick it off as you go:

```
- [ ] Project, languages and voice read
- [ ] A similar page read
- [ ] Facts collected, gaps asked for
- [ ] Draft made with title, excerpt and search text in each language
- [ ] Sections added
- [ ] Preview looked at on desktop and mobile
- [ ] Translations read
- [ ] Yes from the user
- [ ] Published and opened
```

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Note its `defaultLocale`, `enabledLocales` and `namesNeverTranslated`. Get the app ids you need from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

## Read before you write

1. `giantcontext:getProjectFoundation` gives the audience, offer, voice and look. A part listed as `unwritten` has nothing in it, so take the voice from the site's pages.
2. `giantcontext:listProjectUrls` shows what exists. If a page already covers the topic, say so and offer to change that one.
3. `giantcontext:listContents` with `website_page` or `website_post`, then `giantcontext:getContent` on the closest match. Follow its structure, its section order and its `layoutId`.
4. `giantcontext:searchSources` for the facts the page needs. Leave `contact` and `company` out of `sourceTypes`, since those hold private records.

Take each fact from the site, its files or the user. Don't invent a price, a date, a number, a quote or a customer. Ask for what is missing in one message.

If the request is loose, such as “a page for our wholesale customers”, show a short outline first: the reader, the one thing they should do, and the sections. Skip the outline when the user gave you the content.

## Make the draft

Call `giantcontext:createContent` with `website_page` or `website_post` and the website app's id:

```json
[
  { "key": "name", "value": "Weekend baking classes" },
  { "key": "slug", "value": "classes" },
  { "key": "status", "value": "draft" },
  { "key": "title", "value": { "en": "...", "fr": "..." } },
  { "key": "seo", "value": { "title": { "en": "..." }, "description": { "en": "..." } } },
  { "key": "layoutId", "value": "<the similar page's layoutId>" }
]
```

- Send `status` as `draft` each time. A page made without it can come out live.
- Copy the shape of `seo` from the similar page.
- Send `title` and `excerpt` in all of the project's languages. The server stores them as they are and translates nothing there.
- Send `layoutId`. A post made without one can show with no header or footer.
- A post also takes `excerpt`, `authorName`, `publishDate`, `tags` and `featuredImageUrl`. Reuse tags the other posts have. An image is a file in the project, written `file:<id>`. Find one with `giantcontext:searchFiles`. If none fits, ask the user for a picture.

If the slug is taken, pick another with the user.

## Add the sections

Add one section at a time with `giantcontext:insertElement`. [Writing sections](reference/writing-sections.md) has the rules a save enforces, the two ways to add a section and an example of each. Read it before the first one.

When a save is refused, the message names what is wrong. Fix that and send it again. Don't change the wording to get around a rule.

## Look at it

1. `giantcontext:getContentPreview` with `viewport` set to `desktop`, then `mobile`. Look at the pictures. Fix a headline that breaks badly, an empty space, a picture that is cut off or text that is hard to read.
2. `giantcontext:getContentText` to proofread the words.
3. `giantcontext:getContent` for `locales`. The server may have translated words you didn't send. Read each one and fix it with `giantcontext:updateElement`. Watch names, prices, and words with two meanings.
4. Check each link points to a page that is live. Search the markup for `content-id-of`: that is a placeholder nobody replaced.

The preview shows the default language. Say that you read the other languages and didn't see them on the page.

## Ask before you publish

Show the preview, the address, the languages and anything you guessed. Then wait for a yes. A request to “write” or “draft” a page isn't a yes to publish it.

A new page isn't in the menu. Offer to add it, and explain that a change to the header is live on all pages at once.

## Publish and check

1. `giantcontext:publishContent`. To schedule it, send `publishAt` as a time with its time zone, such as `T09:00:00-08:00` at the end. Say the time back to the user in their time zone.
2. If it is refused, the message names the missing words, the undefined variable or the private file. Fix it and publish again.
3. `giantcontext:listWorkflowRuns` with `sort: "createdAt:desc"` until the run finishes. If it failed, `giantcontext:getWorkflowRun` says why.
4. Open the page from `giantcontext:listProjectUrls` in each language. If you can't open it, say so.
5. For a post, open the blog page too and check the post is listed.

To take it down again, use `giantcontext:unpublishContent`. The draft stays.

Finish with the link, and what you left for the user to decide.
