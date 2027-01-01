# Giant Context skills

Skills that teach your coding agent to run your [Giant Context](https://giantcontext.com) site. The Giant Context MCP server gives your agent the tools. A skill gives it the steps, so it asks before a public change and checks the page afterwards.

The skills come as Claude Code plugins: `giant-context` for the platform as a whole, and one for each app. Every app plugin builds on `giant-context`, which installs with it.

## Plugins

### Giant Context

How Giant Context works, for your agent: projects and who can reach them, brand, files and knowledge, domains, translations, undo, usage and monthly reports, and Mind's drafts. Each skill asks before anything goes public, and every Giant Context app plugin builds on this one.

`/plugin install giant-context@giantcontext`

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giant-context](plugins/giant-context/skills/giant-context/SKILL.md) | Works in a Giant Context project through its MCP server. | “Which of my Giant Context projects can you work on?” |
| [giant-context-access-review](plugins/giant-context/skills/giant-context-access-review/SKILL.md) | Lists who can reach a Giant Context organization, its projects and its apps, with each person's role and the invitations still open, so a person can see who should lose access. | “Who has access to our project?” |
| [giant-context-app-settings](plugins/giant-context/skills/giant-context-app-settings/SKILL.md) | Reads and changes the app-wide settings of a Giant Context project, such as who is told about new form entries, the website's name, its bot check, the layout new pages and posts start from, and how the CRM links people to companies. | “Tell Priya when someone fills in a form.” |
| [giant-context-brand](plugins/giant-context/skills/giant-context-brand/SKILL.md) | Changes the colours, fonts, logo, favicon, button and card style, widths or share card of a Giant Context site's brand, keeps text readable in light and dark mode, and checks the pages after the save. | “Change our main color to #1F6F54.” |
| [giant-context-briefing-a-draft](plugins/giant-context/skills/giant-context-briefing-a-draft/SKILL.md) | Has Giant Context's writer design and write a page, post, help article, doc, email or form from a brief, or rework one that exists, and follows the draft until a person accepts or rejects it. | “Have Mind draft a post about our sourdough.” |
| [giant-context-broken-links](plugins/giant-context/skills/giant-context-broken-links/SKILL.md) | Finds addresses on a Giant Context site that visitors can't open and sends each to the right page with a redirect, after a yes, then checks where each lands. | “Do we have any broken links?” |
| [giant-context-client-round-up](plugins/giant-context/skills/giant-context-client-round-up/SKILL.md) | Checks every Giant Context project a person can reach and gives one line per project on what needs attention, such as a failed publish, a domain that isn't working, chat handoffs waiting for an answer, Mind's queue and visitors against the month before. | “Which client sites need attention this week?” |
| [giant-context-content-calendar](plugins/giant-context/skills/giant-context-content-calendar/SKILL.md) | Lists what a Giant Context project will put live or send in the coming days, such as scheduled pages and posts, timed draft accepts for the header or footer, emails queued for a set time, newsletters and scheduled social posts, and moves or cancels one after a yes. | “What's going out next week?” |
| [giant-context-crawler-files](plugins/giant-context/skills/giant-context-crawler-files/SKILL.md) | Adds or changes the small files a Giant Context site serves to other services and to AI tools, such as security.txt, an app association file or a proof under /.well-known/, and the text at the end of llms.txt, and reads robots.txt. | “Add a security.txt with our security address.” |
| [giant-context-crm-cleanup](plugins/giant-context/skills/giant-context-crm-cleanup/SKILL.md) | Tidies the people in a Giant Context project, such as two spellings of one tag, two custom fields that hold the same answer, fields almost nobody uses and people listed twice. | “Merge the wholesale and whole sale tags.” |
| [giant-context-domain-check](plugins/giant-context/skills/giant-context-domain-check/SKILL.md) | Explains why a custom domain on a Giant Context site isn't working yet, what it is waiting for, and which DNS records to add or remove at the DNS host, for the bare domain and its www. | “Why isn't our domain working?” |
| [giant-context-editing-content-directly](plugins/giant-context/skills/giant-context-editing-content-directly/SKILL.md) | Changes the words, links, pictures, sections or order of a page or post that already exists on a Giant Context site, one element at a time, says what goes live and checks the result. | “Change the home page headline to Fresh bread by 6 am.” |
| [giant-context-fact-updates](plugins/giant-context/skills/giant-context-fact-updates/SKILL.md) | Corrects one fact everywhere a Giant Context project states it, such as opening hours, a phone number, an address or a plan's name, across pages, posts, articles, emails, the header and footer, variables and files, and keeps a detail repeated on many pages in one variable. | “We now open at 8 on weekdays. Fix it everywhere.” |
| [giant-context-files](plugins/giant-context/skills/giant-context-files/SKILL.md) | Tidies the files already in a Giant Context project's library, with alt text, titles and captions, the right privacy, where each file is used, the files nothing uses, and deletes and restores from the file trash. | “Write alt text for the images that lack it.” |
| [giant-context-knowledge](plugins/giant-context/skills/giant-context-knowledge/SKILL.md) | Adds what a business knows to its Giant Context project as files the AI reads, such as a price list, policies, notes or a web page's words, each as a public fact or private background, and settles the places where those files disagree. | “Here's our new wholesale price list.” |
| [giant-context-legal-pages](plugins/giant-context/skills/giant-context-legal-pages/SKILL.md) | Reads a Giant Context site's privacy policy, terms, cookie policy and other legal documents, compares them with what the site's forms, cookies and tracking collect, and prepares a new version as a draft for a person to approve before it is published. | “Does our privacy policy cover the wholesale form?” |
| [giant-context-mind-review](plugins/giant-context/skills/giant-context-mind-review/SKILL.md) | Goes through the ideas, plans and drafts Mind proposed for a Giant Context project, says why Mind proposed each, and approves, dismisses, accepts, rejects or tidies them as a person decides. | “What is Mind waiting on me for?” |
| [giant-context-monthly-report](plugins/giant-context/skills/giant-context-monthly-report/SKILL.md) | Writes a plain-language monthly report for a Giant Context project, covering traffic, popular pages, broken addresses, leads, email, chat and what was published, compared with the month before. | “How did the site do last month?” |
| [giant-context-publish-watch](plugins/giant-context/skills/giant-context-publish-watch/SKILL.md) | Finds why a change isn't showing on a Giant Context site, such as a publish that failed, a scheduled page that was refused, a translation that kept the old words or a page still saved as a draft, and fixes a missing word after a yes. | “My change isn't showing. Why?” |
| [giant-context-segments](plugins/giant-context/skills/giant-context-segments/SKILL.md) | Defines a group of people in a Giant Context project from a plain description, checks who is in it, and renames, narrows or deletes one. | “Make a segment of our wholesale customers.” |
| [giant-context-translations](plugins/giant-context/skills/giant-context-translations/SKILL.md) | Finds and fixes missing, stale or awkward translations on a Giant Context site in each language the project serves, across pages, posts, articles, emails, the header and footer, and the items its lists print. | “Is anything on the site missing in French?” |
| [giant-context-undo](plugins/giant-context/skills/giant-context-undo/SKILL.md) | Puts back an earlier version of a page, post, article, email, form, header or footer on a Giant Context site, or restores something deleted from the trash, after showing what comes back and what is lost. | “Undo my last change to the About page.” |
| [giant-context-upload-files](plugins/giant-context/skills/giant-context-upload-files/SKILL.md) | Upload images, PDFs and other files from this computer to a Giant Context project, or replace files already in its library. | “Put the three photos from my desktop on our Giant Context site.” |
| [giant-context-usage](plugins/giant-context/skills/giant-context-usage/SKILL.md) | Shows what a Giant Context organization's balance went to over a period, by project and by kind of work such as content generation, Mind, translation and chat, and explains a jump in usage. | “What did we spend last month, and on what?” |
| [giant-context-whats-changed](plugins/giant-context/skills/giant-context-whats-changed/SKILL.md) | Reports what changed in a Giant Context project over a period and who changed it, covering saves to pages, posts, emails and the site's header and footer, publishes, deletes, accepted drafts and failed runs, and changes nothing. | “What changed on the site this week?” |

### Giant Context Website

Pages and posts on a Giant Context site, its header and footer, popups, search listings, members-only pages and accessibility, moving an old site over, and a check before launch.

`/plugin install giant-context-website@giantcontext`

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giant-context-accessibility](plugins/giant-context-website/skills/giant-context-accessibility/SKILL.md) | Checks the pages of a Giant Context site for what stops people using them, such as pictures with no alt text, headings out of order, vague link words, unlabelled buttons and text too faint to read, then fixes what the tools can after a yes. | “Check our site for accessibility.” |
| [giant-context-campaigns](plugins/giant-context-website/skills/giant-context-campaigns/SKILL.md) | Plans and builds one campaign on Giant Context, such as a sale, a launch or an event, as a page with an email and social posts that point at it, all with the same facts and timed in order, then reports the visits each channel brought. | “Get our Mother's Day sale ready: a page, an email and two posts.” |
| [giant-context-content-refresh](plugins/giant-context-website/skills/giant-context-content-refresh/SKILL.md) | Finds the pages and posts on a Giant Context site that are out of date or losing visitors, ranks them, and rewrites the stale parts after a yes, keeping each page at its address. | “Which of our posts are out of date?” |
| [giant-context-launch-check](plugins/giant-context-website/skills/giant-context-launch-check/SKILL.md) | Checks a Giant Context site before launch and lists what to fix, covering domain, drafts, links, words, search listings, privacy, forms and phone layout. | “We launch tomorrow. Is the site ready?” |
| [giant-context-layout-fixes](plugins/giant-context-website/skills/giant-context-layout-fixes/SKILL.md) | Finds why a page on a Giant Context site looks or behaves wrong, such as a button cut off on a phone, an off-brand colour, a gap or a carousel that does nothing, and fixes it with the theme's own classes. | “The book-now button is cut off on my phone.” |
| [giant-context-members-only-pages](plugins/giant-context-website/skills/giant-context-members-only-pages/SKILL.md) | Puts pages, posts, help center articles and developer docs of a Giant Context site behind a sign-in, and invites, lists and removes the readers who may open them. | “Put the wholesale price list behind a sign-in.” |
| [giant-context-migration](plugins/giant-context-website/skills/giant-context-migration/SKILL.md) | Moves the pages, posts and pictures of another website into a Giant Context project, starting from the console's site import, finishing what it leaves by hand, and adding redirects so the old addresses keep working. | “Move our old WordPress site over to Giant Context.” |
| [giant-context-pages](plugins/giant-context-website/skills/giant-context-pages/SKILL.md) | Builds a new page or blog post on a Giant Context site as a draft, in the site's own voice, look and languages, and publishes it after a yes. | “Create a page about our weekend baking classes: $85 a person, Saturdays at 10, eight places. Don't publish it yet.” |
| [giant-context-popups](plugins/giant-context-website/skills/giant-context-popups/SKILL.md) | Adds, changes or takes down a popup on a Giant Context site, such as a holiday notice, a sale offer or a newsletter sign-up that opens over the page after a delay, on scroll, as the reader leaves or from a button. | “Put a popup on the home page saying we're closed over the holidays.” |
| [giant-context-post-tags](plugins/giant-context-website/skills/giant-context-post-tags/SKILL.md) | Tidies the tags on a Giant Context blog by finding near-duplicate, one-off and unused tags, proposing a shorter set, and retagging the posts after a yes, with each retired tag page sent on to the tag that replaced it. | “Our blog tags are a mess. Can you tidy them up?” |
| [giant-context-retire-a-page](plugins/giant-context-website/skills/giant-context-retire-a-page/SKILL.md) | Takes a page, post, help article or doc off a Giant Context site, deletes it or moves it to a new address, and keeps the menus, links, listings and search results that pointed at it working. | “We stopped doing catering. Take that page down.” |
| [giant-context-search-listings](plugins/giant-context-website/skills/giant-context-search-listings/SKILL.md) | Writes and fixes the search titles, descriptions and share cards of the pages, posts and articles on a live Giant Context site, and asks search engines to read them again. | “Which of our pages have no Google description?” |
| [giant-context-site-shell](plugins/giant-context-website/skills/giant-context-site-shell/SKILL.md) | Changes the header and footer that every page of a Giant Context site wears, such as the menu links, the header button, the footer links, the contact lines and small print, or a notice bar above the menu. | “Add Wholesale to the menu after About.” |

### Giant Context Email

Newsletters from a Giant Context project, the emails Mind sends on its own, the queue of what goes out, the header and footer your emails wear, and how sent emails did.

`/plugin install giant-context-email@giantcontext`

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giant-context-email-queue](plugins/giant-context-email/skills/giant-context-email-queue/SKILL.md) | Shows the emails a Giant Context project is about to send, planned by Mind or queued by a person, and every email one contact has had, then moves, cancels or sends one email to one contact after a yes. | “What emails go out this week?” |
| [giant-context-email-review](plugins/giant-context-email/skills/giant-context-email-review/SKILL.md) | Reports how the emails a Giant Context project sent performed, such as clicks, opens, bounces and unsubscribes for one email or over a period, and suggests what to try next. | “How did last week's newsletter do?” |
| [giant-context-email-shell](plugins/giant-context-email/skills/giant-context-email-shell/SKILL.md) | Changes the header or footer that the emails from a Giant Context project wear, such as the logo, the words and links, the social icons, and the postal address and contact lines printed at the foot. | “Add our opening hours to the bottom of our emails: Tuesday to Sunday, 7am to 3pm.” |
| [giant-context-mind-emails](plugins/giant-context-email/skills/giant-context-mind-emails/SKILL.md) | Writes the emails a Giant Context project's Mind sends on its own when the moment fits, such as a welcome, a note of thanks or a check-in, each with a trigger description that says when it fits, and changes or stops one. | “Write a welcome email for new wholesale customers.” |
| [giant-context-newsletter](plugins/giant-context-email/skills/giant-context-newsletter/SKILL.md) | Prepares a newsletter in a Giant Context project from recent posts, news or notes, with its subject, preheader and audience, ready for a person to review. | “Prepare our January newsletter from the last three blog posts.” |

### Giant Context CRM

Prepares a call, follows up new leads, reviews the accounts that went quiet and keeps the deal pipeline in a Giant Context CRM current.

`/plugin install giant-context-crm@giantcontext`

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giant-context-account-review](plugins/giant-context-crm/skills/giant-context-account-review/SKILL.md) | Reviews the companies in a Giant Context CRM, showing which have gone quiet, who works at each and what happened lately, and adds a company or contact that is missing. | “Which customers haven't we heard from in a while?” |
| [giant-context-call-prep](plugins/giant-context-crm/skills/giant-context-call-prep/SKILL.md) | Writes a short brief on one person or company in a Giant Context CRM before a call or meeting, from their record, what they did on the site, the emails they got and the notes on file, and logs a note of the call afterwards. | “I'm calling Priya Shah in ten minutes. What do we know?” |
| [giant-context-deal-pipeline](plugins/giant-context-crm/skills/giant-context-deal-pipeline/SKILL.md) | Reviews the deal pipeline in a Giant Context CRM, showing what is open in each stage and what was won and lost over a span, and adds a deal, moves it to another stage, or marks it won, lost or open again. | “What's in our pipeline right now?” |
| [giant-context-lead-follow-up](plugins/giant-context-crm/skills/giant-context-lead-follow-up/SKILL.md) | Reviews new form submissions on a Giant Context site, checks each person against the CRM, tags and logs them, and drafts replies. | “Who filled in the wholesale form in the last two months?” |

### Giant Context Chat

Tunes how a Giant Context site's chat answers, works through the visitors it handed to a person, and gathers the week's inbox of who is still waiting.

`/plugin install giant-context-chat@giantcontext`

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giant-context-chat-escalations](plugins/giant-context-chat/skills/giant-context-chat-escalations/SKILL.md) | Works through the visitors a Giant Context site's chat handed to a person, one at a time. | “Who did the chat pass to us?” |
| [giant-context-chat-tuning](plugins/giant-context-chat/skills/giant-context-chat-tuning/SKILL.md) | Changes how a Giant Context site's chat assistant answers, who it tells and where it shows, using the conversations that went wrong. | “The chat keeps promising next-day cakes. Stop that.” |
| [giant-context-weekly-inbox](plugins/giant-context-chat/skills/giant-context-weekly-inbox/SKILL.md) | Gathers what came in to a Giant Context project over a day or a week, such as form entries, chat visitors who asked for a person and chats with a thumbs down, into one list of who is still waiting for a reply, oldest first. | “What came in this week?” |

### Giant Context Forms

Builds and changes the forms on a Giant Context site, and sums up what they collected.

`/plugin install giant-context-forms@giantcontext`

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giant-context-form-results](plugins/giant-context-forms/skills/giant-context-form-results/SKILL.md) | Sums up what a Giant Context form collected over a period, with how many entries came in, what people answered, how much spam was stopped and how often visitors send it, and compares forms. | “How's the wholesale form doing?” |
| [giant-context-forms](plugins/giant-context-forms/skills/giant-context-forms/SKILL.md) | Builds a form on a Giant Context site or changes the questions and settings of one, and places it on a page. | “Add a phone number to the contact form.” |

### Giant Context Collections

Designs collections on a Giant Context site, such as events, a menu or a team, and keeps their items up to date.

`/plugin install giant-context-collections@giantcontext`

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giant-context-collection-setup](plugins/giant-context-collections/skills/giant-context-collection-setup/SKILL.md) | Designs a new collection on a Giant Context site, such as events, case studies or stockists, with its fields, a page for each item and the page that lists them, and changes or retires the fields of a collection that exists. | “We want an events list, each with its own page.” |
| [giant-context-collections](plugins/giant-context-collections/skills/giant-context-collections/SKILL.md) | Keeps a Giant Context collection up to date, such as a menu, price list, team, events or roadmap. | “Lemon stars are $5 now.” |

### Giant Context Socials

Writes social posts for each account a Giant Context project posts to, looks after those accounts, and announces a product release.

`/plugin install giant-context-socials@giantcontext`

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giant-context-releases](plugins/giant-context-socials/skills/giant-context-releases/SKILL.md) | Posts a product release to a Giant Context site's changelog and drafts the social posts that announce it. | “We shipped 2.4.0. Write the changelog entry from the commits since 2.3.0.” |
| [giant-context-social-accounts](plugins/giant-context-socials/skills/giant-context-social-accounts/SKILL.md) | Reviews the social accounts a Giant Context project posts to, such as which are connected, paused or about to lapse, and renames, pauses, resumes or changes the voice of one. | “Stop posting to Discord for now.” |
| [giant-context-social-posts](plugins/giant-context-socials/skills/giant-context-social-posts/SKILL.md) | Writes and sends social posts that share a page, blog post, event or announcement from a Giant Context project, worded for each connected account, now or at a set time. | “Share our new blog post on LinkedIn and Bluesky.” |

### Giant Context Knowledge Base

Writes and organizes the help articles in a Giant Context knowledge base, and finds the questions the site's chat gets that no article answers.

`/plugin install giant-context-knowledge-base@giantcontext`

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giant-context-chat-to-articles](plugins/giant-context-knowledge-base/skills/giant-context-chat-to-articles/SKILL.md) | Finds the questions visitors ask a Giant Context site's chat that the help articles answer badly or not at all, and drafts the missing articles. | “What did people ask our chat this month that we have no article for?” |
| [giant-context-help-center](plugins/giant-context-knowledge-base/skills/giant-context-help-center/SKILL.md) | Writes, updates and organizes the help articles in a Giant Context knowledge base, from notes, support mail or a product or policy change, and files them in categories. | “Write a help article on how pickup orders work.” |

### Giant Context Developers

Keeps the guides in a Giant Context developer portal in step with its API reference and SDK.

`/plugin install giant-context-developers@giantcontext`

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giant-context-developer-docs](plugins/giant-context-developers/skills/giant-context-developer-docs/SKILL.md) | Keeps the hand-written guides in a Giant Context developer portal in step with the synced API reference and SDK, writes new guides and quickstarts, and organizes the guides' categories. | “Which guides mention methods we removed?” |

## Before you start

Connect your agent to Giant Context at this address and sign in when your browser opens:

```
https://mcp.giantcontext.com/mcp
```

Name the server `giantcontext`, since the skills use that name. In Claude Code:

```bash
claude mcp add --transport http giantcontext https://mcp.giantcontext.com/mcp
```

If you already connected it under another name, keep it. Each skill tells your agent to use the same tools from your server.

[Connecting AI agents to your project](https://giantcontext.com/en/kb/integrations/connecting-ai-agents-to-your-project) has the steps for each client. Your agent works with your role, so it can do what you can do and no more.

`giant-context-upload-files` works with a second server, [Giant Context Files](https://github.com/giantcontext/mcp-files), which runs on your computer and sends files from one folder to your project's library.

## Install

In Claude Code, add this repository as a plugin marketplace, then install the plugins for the apps you use:

```
/plugin marketplace add giantcontext/skills
/plugin install giant-context-website@giantcontext
```

`giant-context` comes with any app plugin. Install it alone with `/plugin install giant-context@giantcontext`.

To pick single skills instead, copy a skill's whole folder from `plugins/<plugin>/skills/` into your agent's skills folder: `~/.claude/skills` for Claude Code, or `.claude/skills` in a repository so your team gets it too. Some skills keep a `reference` folder beside `SKILL.md`, which is why the whole folder goes. Start with `giant-context`, which knows how the whole platform works, and the skills for the jobs you do most.

For another agent, use the skills folder its documentation names.

## Use a skill

Ask in your own words. Your agent picks the skill when the request fits. In Claude Code you can also call it by name, after the name of the plugin it came with:

```
/giant-context-collections:giant-context-collections change the price of the lemon stars to $5
```

A skill you copied is called without the plugin's name, as `/giant-context-collections`.

Your agent shows you a change and waits for your yes before it goes public. Some things have no undo, such as a social post or a note in the CRM, and the skill says so first.

## Changes

This repository is published from Giant Context's own source, so a change made here is replaced on the next release. Open an issue for a skill that misses a step or one you would like to have.

## Licence

[MIT](LICENSE)
