---
name: giant-context
description: Works in a Giant Context project through its MCP server. Use whenever the task touches a Giant Context website, blog, knowledge base, developer docs, email, forms, CRM, files, brand or the Mind queue, such as reading or editing a page, writing a post, publishing, answering a lead, reviewing AI drafts or changing the theme.
---

# Giant Context

Giant Context is an AI marketing platform: nine apps (website, email, socials, forms, knowledge base, developer portal, collections, CRM, chat) on one dataset per project. Most operations the console runs are tools on this server. You act as the signed-in user, with their role, in the organizations and projects they belong to.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Build it, edit it or brief it

Most mistakes here come from choosing the wrong way to make a page.

- **Build it.** Make a new page or post yourself as a draft, section by section from the site's library, and publish it after a yes. This is the default for anything new, and it spends nothing from the organization's balance. The giant-context-pages skill has the steps.
- **Edit it.** Change one element or one section by its id, at once and exactly. Use it to reword, reorder, drop a section or fix a link. The giant-context-editing-content-directly skill has the steps.
- **Brief it.** Only when the person asks Mind or Giant Context's writer to write it. You write what the page is for and every fact it may use, and the platform designs and builds it as a draft in five to fifteen minutes, paid from the organization's balance. The giant-context-briefing-a-draft skill has the steps.

Briefing a draft to fix one typo costs ten minutes and money for a change one edit makes.

## Find your way in

1. `giantcontext:getMe` for the user and their memberships.
2. `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for the organization ID and project ID.
3. `giantcontext:listProjectApps` for the app IDs. Most tools need `organizationId` and `projectId`; app-level tools also need `appId` (the website app, the email app, and so on).
4. `giantcontext:getOrganization`, `giantcontext:getProject` and `giantcontext:getProjectApp` read one of each in full, such as a project's languages or an app's type. `giantcontext:listMyInvitations` shows invitations waiting for the user to accept.

Ask which project when the request does not say and more than one fits. Never guess an id, and never write one into a skill or a note.

List tools default to `lite: true` (scalar fields only) and 10 rows a page. Raise `pageSize` before you page through results. Use `search` and `filters` (`{key: "field_op", values: [...]}`, with ops `ne gt gte lt lte like isnull has`) instead of reading everything.

## Documents

Pages, posts, landings, headers, footers, layouts, sidebars, dialogs, knowledge base articles, developer docs, emails, email headers and footers, and forms are all the same thing: HTML and Liquid markup plus words stored behind keys.

Read:
- `giantcontext:getContent` with `contentType` and `contentId` returns `html` with a `data-gc-id` on every element and the default language's words in place (each element that prints a word names its key in `data-gc-key`), plus `locales` for every other language. The header, footer, layout, sidebar, forms and dialogs come back as references: each is its own document.
- `giantcontext:getContentOutline` lists the top-level sections (id, section type, first words, size). Pass `elementId` to read one section in full. Use this for long documents instead of reading the whole thing.
- `giantcontext:getContentText` returns the words as Markdown, in reading order. Use it to review copy.
- `giantcontext:getContentPreview` renders the saved document as images at a device width. Use it to check layout after an edit.
- `giantcontext:getContentStyles` shows the CSS each class prints; `giantcontext:getContentScripts` shows the behaviours a document runs.

Edit one element at a time, by `data-gc-id`:
- `giantcontext:updateElement` sets attributes on a tag (null removes one) and sets words by locale.
- `giantcontext:insertElement` adds a library section or element, or markup you write. Place it with `intoId`, `afterId` or `beforeId`; with none of them it goes at the end, which is how an empty page gets its first section. A section goes beside another section, never inside one.
- `giantcontext:moveElement` and `giantcontext:deleteElement` move and remove an element with everything inside it.
- Inside a guided section, the words of any part change by key, through `giantcontext:updateElement` or a whole save. Its markup stays the section's: nothing is added, moved or removed inside it, and a part takes only the attributes it declares.

To replace a whole document, send `html` (and `locales`, or leave them out to keep the stored words) to `giantcontext:updateContent`.

## Writing markup

Call `giantcontext:getSiteSectionCatalogue` once per site before you build. It lists the library sections and elements, the classes the theme resolves, what works without JavaScript and the rules every save enforces. It is large: read it once and keep what you need.

- Every word sits behind a key. Write it in place on an element with an empty `data-gc-key=""` for a new key, or as `{{ 'key' | t }}`. A word printed with no key is refused.
- Words are Liquid: `Email {{ vars.supportEmail }}` prints a project variable.
- Link to a page or post with `{{ '<content id>' | link }}` and to a file with `{{ '<file id>' | file }}`. Never hard-code site URLs.
- Style with the theme's names: `bg-base-100`, `text-primary`, `btn btn-primary`, `card`, plus the brand utilities `max-w-content`, `max-w-wide`, `text-h1` to `text-h6` and `bg-brand-gradient`. Do not write hex colours, pixel widths or inline fonts.
- Each top-level section names its library type in `data-gc-section`.
- `giantcontext:previewSiteHtml` compiles markup inside the site's shell without saving. Use it to test markup you are unsure of.

## Live or draft

- A header, footer, layout, sidebar, dialog or form is live on every save, and every published page that wears it is rebuilt. Treat those saves as publishing.
- A page, post, help article or developer doc goes live once it is published, and from then on every save to it goes live at once: the save republishes it. An edit to a published page is a public change, the same as publishing. `giantcontext:publishContent` publishes (or schedules with a future `publishAt`); `giantcontext:unpublishContent` returns it to draft. Create new pages as drafts.
- An email reaches nobody until a send is queued.
- A save or publish is refused (400, naming each problem) when the markup names a key with no words in a language the project serves, an undefined `vars` variable, a field its data does not have, or a private file. Fix what it names and save again.
- `giantcontext:listContentVersions` and `giantcontext:restoreContentVersion` undo a save. Restoring appends a version; nothing is lost.
- A publish, an import and a translation each run in the background as a workflow run. `giantcontext:listWorkflowRuns` lists a project's runs, with how far along each one still going is; `giantcontext:getWorkflowRun` explains one, naming each step that failed it, why, and how many times it was tried.

## Creating content

- `giantcontext:getCollectionRegister` describes every collection a page can list (posts, pages, articles, team, variables and the project's own), with each one's fields and what may be written.
- `giantcontext:createCollectionItem` creates a page, post, article or other item with its fields (title, slug, excerpt, tags). It does not write the body: add sections afterwards with `giantcontext:insertElement`.
- `giantcontext:listCollectionItems` reads a collection the way a page loop receives it.
- Headers, footers, layouts, sidebars, dialogs, emails, email headers and footers, forms and developer docs are documents rather than collection items. `giantcontext:getContentRegister` lists every kind with the fields each takes; `giantcontext:listContents`, `giantcontext:createContent`, `giantcontext:updateContentMeta` and `giantcontext:deleteContent` list, create, change the fields of and delete any of them, pages and posts included, by `contentType`.

## Brand

`giantcontext:getProjectBranding` returns the theme and fonts. Everything else about the brand is in its foundation: `giantcontext:getProjectFoundation` returns its eight tenets, mission, vision, philosophy, audience, positioning, offer, voice and look, each with the owner's own documents on it and their words in `documents[].text`. Read it before you write, design or build anything, and keep every page congruent with it:
- `voice` for how to write.
- `look` for how pages are laid out and what pictures look like.
- The other six for what to say. Nothing on a page may contradict them.

A tenet listed in `unwritten` has no document. Ask the person rather than invent it.

`giantcontext:updateProjectBranding` changes only the fields sent. It refuses colour pairs below the contrast floor and names the pair; a theme change takes only the colours sent, in the light half, the dark half or both. The stylesheet and the pages that print the logo republish on their own after the save, and a share card template republishes every page.

## Mind: the AI's own work queue

Mind reads site activity and uploaded files and proposes work in four stages: idea, plan, draft, publish.
- `giantcontext:listIdeas` (filter `status: pending`), then `giantcontext:approveIdea` or `giantcontext:dismissIdea` with a reason. Approving prepares a plan.
- `giantcontext:listPlans`, then `giantcontext:approvePlan` (starts a draft) or `giantcontext:rejectPlan`.
- `giantcontext:generateNewDraft` (from a prompt) and `giantcontext:generateEditDraft` (for an existing item) start a draft yourself. Each is paid from the organization's balance. Drafts take 5 to 15 minutes: poll `giantcontext:getDraft` with `lite: true` until `status` is `ready`, then read its `qualityScore`.
- `giantcontext:acceptDraft` promotes a ready draft into real content; add `action: publish` only when the user asked to publish. `giantcontext:rejectDraft` discards it. `giantcontext:scheduleDraftAccept` sets a time, which is the only way to land a header or footer change at a chosen moment.
- `giantcontext:startIdeaGeneration` runs ideation now instead of waiting for the next cycle.

## People, forms and email

- `giantcontext:listPeople`, `giantcontext:getPersonByEmail`, `giantcontext:listPersonTimeline` (everything a person did across the project), `giantcontext:tagPerson`, `giantcontext:setPersonField`, `giantcontext:logCrmActivity`.
- `giantcontext:listFormSubmissions` and `giantcontext:getFormSubmission` read leads. Submissions include IP address and user agent: do not repeat those unless the user asks.
- Segments are written in plain language with `giantcontext:createSegment`; Mind compiles them, and a person must approve one before anything uses it.
- `giantcontext:createEmailSend` defaults to `planned`, which sends nothing. Only `queued` sends. Confirm the recipient and the email with the user before you queue.

## Files and knowledge

- `giantcontext:searchSources` searches everything the project knows (files, pages, posts, articles, docs, emails, contacts) by meaning. Start here when you need facts about the business.
- `giantcontext:saveFile` stores text or images. A public file is a fact the AI may quote; a private file is context that shapes writing and is never quoted, such as a competitor's prices behind a "cheaper than".
- `giantcontext:openFile` returns a file's content; `giantcontext:listFileReferences` shows what uses a file before you replace or delete it.

## Ask before these

Confirm with the user, naming what will happen, before you:
- publish; save a page, post, help article or doc that is published; or save a header, footer, layout, sidebar, dialog or form. Each of these is live at once;
- queue an email (`giantcontext:createEmailSend` with `queued`) or invite a reader (`giantcontext:inviteWebsiteViewer`, which emails them);
- send or schedule a social post (`giantcontext:createSocialPost`, `giantcontext:publishSocialPost`). A post that went out stays on the platform, and a retry after an unclear answer can post twice;
- spend the organization's balance: start a draft (`giantcontext:generateNewDraft`, `giantcontext:generateEditDraft`), approve an idea or a plan (`giantcontext:approveIdea`, `giantcontext:approvePlan`), each of which starts paid writing, or run ideation now (`giantcontext:startIdeaGeneration`). Say that it is paid before you start it;
- run anything that cannot be undone: `giantcontext:deleteDraft`, `giantcontext:removeWebsiteViewer`, `giantcontext:publishProjectLegalDocument` (a published legal version can never be edited or deleted), a note added with `giantcontext:logCrmActivity`, a field set with `giantcontext:setPersonField`, and a person or a company added to the CRM.

Never empty a trash or delete anything from one for good. A person does that in the console.

Ordinary deletes go to the trash and can be restored with `giantcontext:restoreProjectTrashItem` or `giantcontext:restoreFileTrashItem`.

## Working well

- Read before you write: outline, then the one section you will change.
- Change the smallest element that does the job, then check it with `giantcontext:getContentPreview` or `giantcontext:getContentText`.
- Say what you changed and whether it is live, with the page's URL when it has one.
