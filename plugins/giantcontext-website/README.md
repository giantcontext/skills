# Giant Context Website

Pages and posts on a Giant Context site, its header and footer, popups, search listings, members-only pages and accessibility, moving an old site over, and a check before launch.

Install it beside the [Giant Context](https://github.com/giantcontext/skills/tree/main/plugins/giantcontext) plugin, which knows how the platform works.

## Skills

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giantcontext-accessibility](skills/giantcontext-accessibility/SKILL.md) | Checks the pages of a Giant Context site for what stops people using them, such as pictures with no alt text, headings out of order, vague link words, unlabelled buttons and text too faint to read, then fixes what the tools can after a yes. | “Check our site for accessibility.” |
| [giantcontext-campaigns](skills/giantcontext-campaigns/SKILL.md) | Plans and builds one campaign on Giant Context, such as a sale, a launch or an event, as a page with an email and social posts that point at it, all with the same facts and timed in order, then reports the visits each channel brought. | “Get our Mother's Day sale ready: a page, an email and two posts.” |
| [giantcontext-content-refresh](skills/giantcontext-content-refresh/SKILL.md) | Finds the pages and posts on a Giant Context site that are out of date or losing visitors, ranks them, and rewrites the stale parts after a yes, keeping each page at its address. | “Which of our posts are out of date?” |
| [giantcontext-launch-check](skills/giantcontext-launch-check/SKILL.md) | Checks a Giant Context site before launch and lists what to fix, covering domain, drafts, links, words, search listings, privacy, forms and phone layout. | “We launch tomorrow. Is the site ready?” |
| [giantcontext-layout-fixes](skills/giantcontext-layout-fixes/SKILL.md) | Finds why a page on a Giant Context site looks or behaves wrong, such as a button cut off on a phone, an off-brand colour, a gap or a carousel that does nothing, and fixes it with the theme's own classes. | “The book-now button is cut off on my phone.” |
| [giantcontext-members-only-pages](skills/giantcontext-members-only-pages/SKILL.md) | Puts pages, posts, help center articles and developer docs of a Giant Context site behind a sign-in, and invites, lists and removes the readers who may open them. | “Put the wholesale price list behind a sign-in.” |
| [giantcontext-migration](skills/giantcontext-migration/SKILL.md) | Moves the pages, posts and pictures of another website into a Giant Context project, starting from the console's site import, finishing what it leaves by hand, and adding redirects so the old addresses keep working. | “Move our old WordPress site over to Giant Context.” |
| [giantcontext-pages](skills/giantcontext-pages/SKILL.md) | Builds a new page or blog post on a Giant Context site as a draft, in the site's own voice, look and languages, and publishes it after a yes. | “Create a page about our weekend baking classes: $85 a person, Saturdays at 10, eight places. Don't publish it yet.” |
| [giantcontext-popups](skills/giantcontext-popups/SKILL.md) | Adds, changes or takes down a popup on a Giant Context site, such as a holiday notice, a sale offer or a newsletter sign-up that opens over the page after a delay, on scroll, as the reader leaves or from a button. | “Put a popup on the home page saying we're closed over the holidays.” |
| [giantcontext-post-tags](skills/giantcontext-post-tags/SKILL.md) | Tidies the tags on a Giant Context blog by finding near-duplicate, one-off and unused tags, proposing a shorter set, and retagging the posts after a yes, with each retired tag page sent on to the tag that replaced it. | “Our blog tags are a mess. Can you tidy them up?” |
| [giantcontext-retire-a-page](skills/giantcontext-retire-a-page/SKILL.md) | Takes a page, post, help article or doc off a Giant Context site, deletes it or moves it to a new address, and keeps the menus, links, listings and search results that pointed at it working. | “We stopped doing catering. Take that page down.” |
| [giantcontext-search-listings](skills/giantcontext-search-listings/SKILL.md) | Writes and fixes the search titles, descriptions and share cards of the pages, posts and articles on a live Giant Context site, and asks search engines to read them again. | “Which of our pages have no Google description?” |
| [giantcontext-site-shell](skills/giantcontext-site-shell/SKILL.md) | Changes the header and footer that every page of a Giant Context site wears, such as the menu links, the header button, the footer links, the contact lines and small print, or a notice bar above the menu. | “Add Wholesale to the menu after About.” |

## Install

Connect your agent to Giant Context first, as [connecting AI agents to your project](https://giantcontext.com/en/kb/integrations/connecting-ai-agents-to-your-project) describes. Then, in Claude Code:

```
/plugin marketplace add giantcontext/skills
/plugin install giantcontext@giantcontext
/plugin install giantcontext-website@giantcontext
```

[giantcontext/skills](https://github.com/giantcontext/skills) lists every Giant Context plugin and its skills.

## What it sends

Each skill works through the Giant Context MCP server at `https://mcp.giantcontext.com/mcp`, signed in as you, with your role in each project. What you ask your agent to read or change goes there and to no other service. Giant Context keeps what it writes, such as pages, contacts and notes, until you delete it, as the [privacy policy](https://giantcontext.com/en/privacy) describes.



## Licence

[MIT](LICENSE)
