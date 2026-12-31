---
name: giant-context-help-center
description: Writes, updates and organizes the help articles in a Giant Context knowledge base, from notes, support mail or a product or policy change, and files them in categories. Use when someone asks for a help article, a how-to or an FAQ, wants help articles changed after a policy or product change, or wants the help center's categories reorganized. Questions the chat answers badly belong to the chat-to-articles skill, and a fact to correct across the whole site to the fact updates skill.
---

# Write and organize help articles

A knowledge base holds articles filed in a tree of categories. A published article is a page on the site, and the chat answers visitors from it, so a wrong article misleads both. You write or change articles as drafts or with a yes, keep the categories tidy, and check the live pages.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it when you ask for a yes. If several fit, ask which one. Note its `defaultLocale`, `enabledLocales` and `namesNeverTranslated`. Get the `kb` app's id from `giantcontext:listProjectApps`. Each call below that takes an `appId` takes this one.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

## Read what is there

1. `giantcontext:listKbCategories`: the category tree. Each category has its `name` (the team's handle), its `title` (what readers see), `slug`, `order`, `parentId` and its `children`. Pages count the top-level categories.
2. `giantcontext:getKbCategory` on a category you plan to change. Keep the answer.
3. `giantcontext:listContents` with `kb_article`, drafts included.
4. `giantcontext:searchSources` with the topic in two wordings and `sourceTypes` set to `kb_article`. If an article already covers it, offer to change that one before you write a second.
5. `giantcontext:getContent` with `kb_article` on an article in the same category. Follow its length, headings and tone. Keep the answer for any article you will change.

Take each fact from the project's material, the notes the user gave, or the user. Search `website_page`, `website_post` and `files` too. Never invent a price, a time limit, a policy or a step in a product. If the article explains a screen you can't see, ask the user for the steps or leave them marked, such as `[where the pickup button is]`.

## Write a new article

1. Pick its category. If none fits, propose a new one in the same yes.
2. Call `giantcontext:createContent` with `kb_article` and the kb app's id:

```json
[
  { "key": "name", "value": "Pickup orders" },
  { "key": "slug", "value": "pickup-orders" },
  { "key": "status", "value": "draft" },
  { "key": "title", "value": { "en": "...", "fr": "..." } },
  { "key": "excerpt", "value": { "en": "...", "fr": "..." } },
  { "key": "categoryIds", "value": ["<category id>"] }
]
```

Send `status` as `draft` each time. Write `title` and `excerpt` in every one of the project's `enabledLocales`. The first id in `categoryIds` puts that category's path in the article's address. `giantcontext:getContentRegister` lists the other fields an article takes, such as `seo`, `tags` and `order`. If the slug is taken, pick another with the user.

3. Add the body with `giantcontext:insertElement`, one element per call, with an empty `data-gc-key` on each piece of text, or with a library element from `giantcontext:getSiteSectionCatalogue` and its `words`. Send words for each language, and keep the names in `namesNeverTranslated` as they are. The server translates what you leave out and can get a word wrong, so read its version and fix it with `giantcontext:updateElement`.

How to write it:

- Make the title the reader's question or task, in their words: "How do pickup orders work?"
- Answer in the first sentence. Then give the steps as a numbered list, then the exceptions.
- Keep to one topic. Link to a related article with `{{ '<content id>' | link }}` in the link's `href`.

## Change an article

After a policy or product change:

1. Find every article that says the old thing: `giantcontext:searchSources` with the old fact in two wordings and `sourceTypes` set to `kb_article`. Read each hit in context with `giantcontext:getContentText`.
2. `giantcontext:getContentOutline` for the article's parts, then again with an `elementId` for that element in full, with its words in every language. Keep what you read.
3. Show the old and new words for each article, in every language, and wait for a yes. A save to a published article is live at once.
4. `giantcontext:updateElement` for each element that changes.

Run the same search over `website_page`, `website_post` and `files`, and name each page or file outside the help center that still says the old thing. This skill changes articles. The user decides the rest.

To take an article off the site, giant-context-retire-a-page keeps the links to it working, if it is installed.

## Organize the categories

| Change | How |
| --- | --- |
| Add a category | `giantcontext:createCollectionItem` on `categories`, with the kb app's id as `appId`: `name`, `slug`, `title` in each language, and optionally `description`, `parentId` to nest it and `order` |
| Rename one, or change its description | `giantcontext:updateCollectionItem` on `categories`: `name`, `title` and `description` only |
| File an article elsewhere, or move it in the menu | `giantcontext:updateContentMeta` with `kb_article`: `categoryIds` replaces the whole list, and `order` sets its place, lowest first |
| Delete a category | `giantcontext:deleteCollectionItem` on `categories`. It goes to the project's Trash, where it can be restored for 30 days |
| Move a category that exists under another, reorder categories, or change a slug or icon | Not with these tools. The user does it in the console, under Apps > Knowledge Base > Categories |

Send `title` and `description` in each language. The server fills in a language you leave out by machine, so read the category back.

**An article's address holds its first category.** When a published article's first category changes, it moves to a new address, and the old one stops working. Nothing adds a redirect for that move. For each one:

1. Note its address now, from `giantcontext:listProjectUrls` with the filter `app` set to `kb`.
2. After the move, read the new address the same way.
3. `giantcontext:createProjectRedirect` with `fromPath` and `toPath`. These tools can't edit or remove a redirect afterwards, so it goes in the same yes.

Deleting a category takes its articles out of it and moves its sub-categories to the top of the tree. Each published article filed first in it, or under one of its sub-categories, moves to a new address. Refile those articles, and add their redirects, in the same yes as the delete.

To sort many articles, read each one's title and excerpt, then propose a table: article, category now, category after, whether its address changes, and the redirect it needs. Add the new categories, and any category left empty that could go. Never delete a category the user didn't agree to.

## Ask before you publish or change what is live

Show the user:

- the project and the knowledge base
- for a new article, the preview from `giantcontext:getContentPreview` with `viewport` set to `desktop` and then `mobile`, its category, its address and what you couldn't confirm
- for a change to a published article, the old and new words in each language
- for categories, the tree before and after, each article whose address changes and each redirect you will add

Then wait for a yes. A request to "write" or "draft" an article isn't a yes to publish it. One yes covers what you showed.

Then `giantcontext:publishContent` for each article to publish. Publishing also adds the article to what the chat answers from.

## Check the result

1. `giantcontext:listWorkflowRuns` with `sort: "createdAt:desc"` and the filter `{ "key": "type", "values": ["kb-publish"] }`. If a run made after your change is still going, look again in 20 seconds. If it failed, `giantcontext:getWorkflowRun` names the step and the reason. Report both, and don't save again to force it.
2. Open each article from `giantcontext:listProjectUrls`, using its `host` and `path`, in each language. A site with several languages puts the language first: `https://<host>/<language>/<path>`.
3. For each article that moved, open its old address and check it lands on the new one.
4. Call `giantcontext:searchSources` with the reader's question. The article should be near the top. Indexing can take a few minutes.
5. If you can't open the site, `giantcontext:getContentText` shows the words as they would publish. Say you checked that and not the live page.

If something went wrong, send back what you kept.

Tell the user what changed with a link to each article, the categories and redirects you added, the facts left for them to fill, the pages outside the help center that still say the old thing, and what needs the console, such as the order or nesting of categories.
