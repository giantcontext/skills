# Giant Context Website

Pages and posts on a Giant Context site, its header and footer, popups, search listings, members-only pages and accessibility, moving an old site over, and a check before launch.

Install it beside the [Giant Context](https://github.com/giantcontext/skills/tree/main/plugins/giant-context) plugin, which knows how the platform works.

## Skills

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giant-context-accessibility](skills/giant-context-accessibility/SKILL.md) | Checks the pages of a Giant Context site for what stops people using them, such as pictures with no alt text, headings out of order, vague link words, unlabelled buttons and text too faint to read, then fixes what the tools can after a yes. | “Check our site for accessibility.” |
| [giant-context-campaigns](skills/giant-context-campaigns/SKILL.md) | Plans and builds one campaign on Giant Context, such as a sale, a launch or an event, as a page with an email and social posts that point at it, all with the same facts and timed in order, then reports the visits each channel brought. | “Get our Mother's Day sale ready: a page, an email and two posts.” |
| [giant-context-content-refresh](skills/giant-context-content-refresh/SKILL.md) | Finds the pages and posts on a Giant Context site that are out of date or losing visitors, ranks them, and rewrites the stale parts after a yes, keeping each page at its address. | “Which of our posts are out of date?” |
| [giant-context-launch-check](skills/giant-context-launch-check/SKILL.md) | Checks a Giant Context site before launch and lists what to fix, covering domain, drafts, links, words, search listings, privacy, forms and phone layout. | “We launch tomorrow. Is the site ready?” |
| [giant-context-layout-fixes](skills/giant-context-layout-fixes/SKILL.md) | Finds why a page on a Giant Context site looks or behaves wrong, such as a button cut off on a phone, an off-brand colour, a gap or a carousel that does nothing, and fixes it with the theme's own classes. | “The book-now button is cut off on my phone.” |
| [giant-context-members-only-pages](skills/giant-context-members-only-pages/SKILL.md) | Puts pages, posts, help center articles and developer docs of a Giant Context site behind a sign-in, and invites, lists and removes the readers who may open them. | “Put the wholesale price list behind a sign-in.” |
| [giant-context-migration](skills/giant-context-migration/SKILL.md) | Moves the pages, posts and pictures of another website into a Giant Context project, starting from the console's site import, finishing what it leaves by hand, and adding redirects so the old addresses keep working. | “Move our old WordPress site over to Giant Context.” |
| [giant-context-pages](skills/giant-context-pages/SKILL.md) | Builds a new page or blog post on a Giant Context site as a draft, in the site's own voice, look and languages, and publishes it after a yes. | “Create a page about our weekend baking classes: $85 a person, Saturdays at 10, eight places. Don't publish it yet.” |
| [giant-context-popups](skills/giant-context-popups/SKILL.md) | Adds, changes or takes down a popup on a Giant Context site, such as a holiday notice, a sale offer or a newsletter sign-up that opens over the page after a delay, on scroll, as the reader leaves or from a button. | “Put a popup on the home page saying we're closed over the holidays.” |
| [giant-context-post-tags](skills/giant-context-post-tags/SKILL.md) | Tidies the tags on a Giant Context blog by finding near-duplicate, one-off and unused tags, proposing a shorter set, and retagging the posts after a yes, with each retired tag page sent on to the tag that replaced it. | “Our blog tags are a mess. Can you tidy them up?” |
| [giant-context-retire-a-page](skills/giant-context-retire-a-page/SKILL.md) | Takes a page, post, help article or doc off a Giant Context site, deletes it or moves it to a new address, and keeps the menus, links, listings and search results that pointed at it working. | “We stopped doing catering. Take that page down.” |
| [giant-context-search-listings](skills/giant-context-search-listings/SKILL.md) | Writes and fixes the search titles, descriptions and share cards of the pages, posts and articles on a live Giant Context site, and asks search engines to read them again. | “Which of our pages have no Google description?” |
| [giant-context-site-shell](skills/giant-context-site-shell/SKILL.md) | Changes the header and footer that every page of a Giant Context site wears, such as the menu links, the header button, the footer links, the contact lines and small print, or a notice bar above the menu. | “Add Wholesale to the menu after About.” |

## Install

Connect your agent to Giant Context first, as [connecting AI agents to your project](https://giantcontext.com/en/kb/integrations/connecting-ai-agents-to-your-project) describes. Then, in Claude Code:

```
/plugin marketplace add giantcontext/skills
/plugin install giant-context@giantcontext
/plugin install giant-context-website@giantcontext
```

[giantcontext/skills](https://github.com/giantcontext/skills) lists every Giant Context plugin and its skills.

## Licence

[MIT](LICENSE)
