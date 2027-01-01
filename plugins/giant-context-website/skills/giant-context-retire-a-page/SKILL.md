---
name: giant-context-retire-a-page
description: Takes a page, post, help article or doc off a Giant Context site, deletes it or moves it to a new address, and keeps the menus, links, listings and search results that pointed at it working. Use when someone wants a page taken down, deleted, renamed or moved, or wants readers of an old page sent to a newer one. It prevents broken links before the change, rather than repairing them after.
---

# Take a page down, delete it or move it

You find everything that points at the page, decide with the user where its readers should go, fix the links, then make the change. Done in that order, no reader lands on a missing page.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project and the page

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Note its `enabledLocales`. Get the app ids from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

`giantcontext:listProjectUrls` lists every published page with its `id`, `name`, `path`, `host` and `type`. Its `search` matches a name or a path. The kinds this skill handles are `website_page`, `website_post`, `kb_article` and `developer_doc`. A draft isn't there: find it with `giantcontext:listContents`. If two pages could fit, ask.

Read the page with `giantcontext:getContent` and keep the answer. Note its path in each language. A site with several languages puts the language first: `/<language>/<path>`.

## Choose what happens

| The user wants | Do | It can be undone by |
| --- | --- | --- |
| It off the site, kept as a draft | `giantcontext:unpublishContent` | `giantcontext:publishContent` |
| It gone | `giantcontext:deleteContent`, which moves it to the project's trash | `giantcontext:restoreProjectTrashItem` |
| A new address | `giantcontext:updateContentMeta` with a new `slug` | another slug change |
| It live but out of the blog, the sitemap and search | the giant-context-members-only-pages skill | |

Taking a page off the site cancels a publish it had scheduled, and tells search engines the address is gone.

Then ask where its readers should go. A newer page on the same subject, or the nearest page above it, such as the blog or the services page, is better than the home page. If there is nowhere fitting, readers of the old address get the site's not-found page, and that is the user's call.

## Find what points at it

Do this before changing anything. Make a list as you go.

1. **Menus.** `giantcontext:getContent` on the page names its header and footer by reference. Read each with `giantcontext:getContent` and search its markup for the page's id. A link written as `{{ '<content id>' | link }}` names the page by id.
2. **Other pages.** No tool lists the pages that link to one page. Read the published pages' markup with `giantcontext:getContent` and search for the id, starting with the home page, the pages in the menu and the posts on the same subject. `giantcontext:searchSources` with the page's title finds pages that talk about it. On a large site, say which pages you didn't read.
3. **Lists.** `giantcontext:listCollectionReaders` with `posts` for a post, `pages` for a page or `articles` for a help article names the pages that list it. They rebuild on their own when it leaves, so report them and change nothing.
4. **Redirects.** `giantcontext:listProjectRedirects` shows each `fromPath` and `toPath`. One whose `toPath` is this page's path will send readers to a missing page once it is gone. Editing or deleting a redirect can't be done with these tools: the user does it in the console, under Website > Settings > Redirects.
5. **Outside the site.** Emails, social posts, printed codes and ads that carry the address can't be changed. A redirect covers them.

## Ask before you change anything

Show the user, in one message:

- the page, its address in each language, and what will happen to it
- where its readers will be sent, as the old path and the new one
- each link you will change, in which document, and what it will point to
- that a change to the header or footer is live on every page at once
- what can't be undone: a redirect stays until a person removes it in the console

Wait for a yes. One yes covers the list you showed.

## Make the change

Go in this order.

**1. Send the readers on.** For a page taken down or deleted, call `giantcontext:createProjectRedirect`:

```json
{ "fromPath": "/old-wholesale", "toPath": "/wholesale", "status": 301 }
```

Write paths without the language. On a site with several languages the language is added for you. `fromPath` must be new to the project, and a path can't point at itself. A redirect answers only an address that has no page, so one added while the page is still live waits and takes over the moment the page comes down.

A new slug records its own redirect from the old address, so skip this step for a move.

**2. Fix the links.** For each link on your list, `giantcontext:updateElement` with the element's id and `attributes`, setting `href` to `{{ '<content id>' | link }}` of the page readers go to now. To drop a link from a page's text, `giantcontext:deleteElement`, after checking the id twice. A link written by id follows a slug change by itself, so a move needs only the links typed as a plain path.

A menu item in a library header or footer is one of that section's rows, and element edits refuse it as locked. Changing the menu means saving the whole header or footer, which the giant-context-site-shell skill covers, or the user does it in the console under Website > Headers or Footers. Say which menu items are left, and don't take the page down while its menu item still points at it unless the user says to.

**3. Change the page.**

- `giantcontext:unpublishContent` with its `contentType` and id. `alreadyInState: true` means it was a draft already.
- or `giantcontext:deleteContent`. It stops being served at once.
- or `giantcontext:updateContentMeta` with `fields` holding the new `slug`. Leave every other field alone.

## Check the result

1. Call `giantcontext:listWorkflowRuns` with `sort: "createdAt:desc"` and wait for the runs after your changes to finish. If one failed, `giantcontext:getWorkflowRun` names the step and the reason.
2. Open the old address in each language. Expect the page you sent readers to, or the not-found page if there was none.
3. For a move, open the new address, and check `giantcontext:listProjectRedirects` shows the old path.
4. Open the pages whose links you changed, and for a post, the blog page. If you can't open the site, say what you checked instead.

Search engines hear of a page taken down and a new address on their own. `giantcontext:submitContentToSearchEngines` on the page readers are sent to is only for a retry the user asks for, after a yes. `submitted: false` means it has no public address.

## Put it back

- Taken down: `giantcontext:publishContent`, after a yes, since it goes live.
- Deleted: `giantcontext:listProjectTrash` finds it. `giantcontext:restoreProjectTrashItem` with its trash id puts it back where it was, live again if it was live, so ask first. A redirect you added from its address stops answering while the page is back, since a redirect answers only an address with no page.
- Deleting from the trash for good is done by a person in the console.

Finish with what changed, where the old address now leads, the links you fixed, and what is left for the user: redirects to edit or remove in the console, and anything outside the site that carries the old address.
