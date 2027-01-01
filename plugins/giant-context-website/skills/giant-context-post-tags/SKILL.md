---
name: giant-context-post-tags
description: Tidies the tags on a Giant Context blog by finding near-duplicate, one-off and unused tags, proposing a shorter set, and retagging the posts after a yes, with each retired tag page sent on to the tag that replaced it. Use when someone says their blog's tags or topics are a mess, wants tags merged, renamed or removed, or wants posts grouped better. Rewriting the posts themselves is not this job.
---

# Tidy a blog's tags

A tag is free text on a post, the same in every language. Each tag on a published, listed post has a page of its own under the blog, listing its posts, at `/<blog>/tag/<tag>`. Spellings that differ only in capitals or accents share one tag page, named by the spelling most posts use. When the last post leaves a tag, its page comes down.

So a tidy changes three things: the tags on each post, the tag pages that exist, and any page that lists posts by tag. You propose, the user decides, and you change only the tags.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Get the website app's id from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

## Read the tags and the posts

1. `giantcontext:listWebsiteTags` lists every tag in use on the site's pages and posts, drafts included. It gives no counts.
2. `giantcontext:listContents` with `website_post` lists every post with its `tags`, `status` and `isListed`, drafts included. Read every page of the list. Do the same with `website_page`, since pages can carry tags too.
3. `giantcontext:listProjectUrls` with the filter `{ "key": "type", "values": ["tag"] }` lists the tag pages that exist now, each with its `path`.

From these, make one table: each tag, how many published posts carry it, how many drafts, and whether it has a tag page.

## Find where tags are used to list posts

The library's post lists show the first three tags of each post, in the order the post keeps them, each linking to its tag page. A page written by hand can also list only the posts with one tag, and renaming that tag empties the list.

1. `giantcontext:listCollectionReaders` with `posts` names the published pages that list posts.
2. Read each with `giantcontext:getContent` and look in its loops for a `where` on `tags`, and the tag it names.
3. Look for links to a tag page, written as `{{ 'tag:<tag>' | link }}`, in those pages, the header and the footer. A link to a tag page that goes away leads nowhere.

## Propose a shorter set

Look for:

- one subject spelled several ways: capitals, accents, plurals, spaces or hyphens, such as `Sourdough`, `sour-dough` and `sourdough bread`
- tags on one post only, which make a tag page with one post
- tags only drafts carry, which have no page yet
- tags that say the same as the blog's name or appear on almost every post, so they sort nothing
- posts with many tags, or none

Don't decide what a subject means on your own. Group the tags by what the posts say, and show the groups as a proposal. The user's words for their own subjects win, even where yours seem tidier. Reuse a spelling the site already uses before a new one.

## Ask before you change anything

Show the user one table:

| Tag | Posts | Becomes |
| --- | --- | --- |
| Sourdough | 6 | stays |
| sour-dough | 2 | Sourdough |
| Weekend | 1 | removed |

Under it, show:

- each post that changes, with its tags before and after
- each tag page that will go away, and where its address will send readers
- each page whose list of posts or links will change, and how

A save to a published post is live within a minute, and the tag pages follow. Wait for a yes. One yes covers what you showed. If the user changes the plan, show the new table again.

## Make the change

**1. Keep the way back.** Call `giantcontext:getCollectionItem` with `posts`, the app's id and the post's id for each post you will change. Keep its tags: they are how you undo. Use `pages` for a page.

**2. Send each retired tag page on.** For each tag page that will go away, call `giantcontext:createProjectRedirect` from its path to the path of the tag that replaces it, or to the blog when nothing does:

```json
{ "fromPath": "/blog/tag/sour-dough", "toPath": "/blog/tag/sourdough", "status": 301 }
```

Take the old path from `giantcontext:listProjectUrls`, and the new one too when that tag already has a page. A tag with no page yet will sit at its spelling in lower case, with hyphens between words and no accents, in the same folder. A redirect answers only an address with no page, so it waits while the old tag page is up and takes over when it comes down. A redirect can't be edited or removed with these tools, only in the console under Website > Settings > Redirects, so add it only after the yes.

**3. Retag the posts.** Call `giantcontext:updateCollectionItem` with `posts`, the app's id, the post's id, and the whole new list of tags:

```json
[{ "key": "tags", "value": ["Sourdough", "Classes"] }]
```

The list replaces the post's tags whole, so send every tag the post keeps. Put the tag that best says what the post is about first, since post lists show three. Change nothing else on the post. Use `pages` for a page.

**4. Fix the links.** A link written as `{{ 'tag:<tag>' | link }}` finds the tag's page whatever its capitals or accents, so only a link to a tag that is gone needs changing. Set its `href` to the new tag with `giantcontext:updateElement`. A loop that names a renamed tag is part of that page's markup: show the user the line and the change, and leave a library section's settings to the console if a change by element is refused.

## Check the result

1. `giantcontext:listWebsiteTags` again. Each retired tag should be gone, unless a draft or a page still carries it. Report any that do.
2. Call `giantcontext:listWorkflowRuns` with `sort: "createdAt:desc"` and the filter `{ "key": "type", "values": ["website-publish"] }`. Wait for the runs after your saves to finish. If one failed, `giantcontext:getWorkflowRun` names the step and the reason.
3. `giantcontext:listProjectUrls` with the `tag` filter again, to see which tag pages exist now.
4. Open the blog, one merged tag page, and the old address of a retired tag page, which should lead to its replacement. If you can't open the site, say what you checked instead.

If something went wrong, show the user which posts look wrong, and after a yes send each one's old tags back with `giantcontext:updateCollectionItem`.

Finish with the tags before and after, the posts changed, the tag pages that went away and where they lead, and anything left: drafts still carrying an old tag, and pages whose lists the user should look at.
