---
name: giant-context-undo
description: Puts back an earlier version of a page, post, article, email, form, header or footer on a Giant Context site, or restores something deleted from the trash, after showing what comes back and what is lost. Use when someone says a change broke a page, asks to undo or roll back a change, wants a page back how it was at a given time, or deleted something by mistake. A report of what changed that puts nothing back belongs to giant-context-whats-changed.
---

# Undo a change or a delete

You find the version or the deleted item, show what comes back and what the user would lose, and put it back after a yes. A restore to a live page is live at once.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Note its `defaultLocale` and `enabledLocales`. Get the app ids you need from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

## Find what to put back

**A change to a document.** Pages, posts, the home page, articles, docs, emails, forms, headers, footers, layouts, sidebars, dialogs, the chat's instructions and social posts each keep a version for each save.

1. Find the document. `giantcontext:listProjectUrls` has the published ones by name and path. `giantcontext:listContents` with its `contentType` lists drafts and the header, footer and the rest.
2. `giantcontext:listContentVersions` with `contentType` and `contentId`. Versions come newest first. Each has its number, `createdAt`, who saved it (`createdByName`), a `summary` and a `source`: `editor` for the console, `mcp` for an agent, `api` for a program, `draft` for an accepted draft, `mind` for Mind, and `revert` for a restore.
3. A person's saves from one place within ten minutes fold into one version. Each agent save and each restore is its own.

When the user names a time, such as "this morning", pick the last version saved before it. When they say "my last change", pick the version before their newest one. If two could fit, ask.

**Something deleted.** `giantcontext:listProjectTrash` lists what was deleted across the project, newest first, with who deleted it and when. Search it by `search` with a word of the name. Files show here and in `giantcontext:listFileTrash`.

When the user only wants to know what changed and who changed it, giant-context-whats-changed reports it and puts nothing back.

## Compare before you restore

1. `giantcontext:getContentVersion` with the version's id returns its markup and the words behind its keys, in every language.
2. `giantcontext:getContent` returns the document as it is now. Keep it: it is the way back if the restore is wrong.
3. List what differs: sections added or removed, words, links, pictures, in each language.
4. `giantcontext:getContentPreview` with `versionId` pictures that version inside the document's current header and footer, and restores nothing. It shows the default language only.

A restore takes back every save made after that version. If one of them fixed something the user wants to keep, such as a price, name it.

A restore puts back the markup and the words. It leaves the document's fields as they are now: its address, title, search text, layout and status. If one of those changed too, set it back after with `giantcontext:updateContentMeta`, from what you read.

## Ask before you restore

For a version, show: the document, the version's number, when and by whom it was saved, what comes back, what is lost, and whether it is live on save. A published page, post or article, the header, footer, layout, a dialog and a form are live the moment you restore them.

For a deleted item, show: its name, when and by whom it was deleted, and whether it comes back live. A page that was published when it was deleted comes back live.

Then wait for a yes. One yes covers what you showed.

## Restore a version

Call `giantcontext:restoreContentVersion` with the version's id. It saves that version's markup and words as a new version, marked `revert`, and keeps the history after it. So a restore can be undone the same way: restore the version before it.

- A version from before the document had markup answers 409. No tool restores it. Tell the user.
- A restore is checked as a save is. If it is refused, the message names what is wrong, such as a variable deleted since, a private file or a missing word in a language. Report it, and ask before you fix the document to let the restore through.

## Get back something deleted

1. `giantcontext:getProjectTrashItem` with the trash id shows the item's type, name, when it was deleted and what it held.
2. `giantcontext:restoreProjectTrashItem` puts it back where it was. A `TRASH_RESTORE_CONFLICT` means something made since holds the same name or address. Ask the user which to rename, rename that one, and restore again.
3. Items deleted together share a `trashBatchId`, such as files removed in one go in the console. `giantcontext:restoreProjectTrashBatch` with that id puts all of them back. Show the user the whole batch first.
4. A file can also come back with `giantcontext:restoreFileTrashItem`, with its id from `giantcontext:listFileTrash`.

The trash keeps an item for 30 days, and `expiresAt` says when it goes for good. After that, nothing brings it back. Emptying a trash, or deleting something from it for good, is done by a person in the console. Never offer it.

## What has no history

Say so plainly when the user asks to undo one of these:

- **A list item**, such as a menu item, a team member or a variable. There are no versions. The old values are only where someone kept them. A deleted one is in the trash.
- **The brand.** There are no versions. A person may have the old colours, or giant-context-brand sends back values kept before a change.
- **A redirect.** No tool edits or removes one. The user does it in the console, in the website's settings under Redirects.
- **A published legal version.** It can never change. A new version replaces it, and giant-context-legal-pages prepares one.
- **A file's replaced content.** The old content is deleted when a file is replaced. A file fixed to settle a conflict between documents is the exception: its old copy is in the trash.
- **An email that was sent.** It can't be called back.

## Check the result

1. `giantcontext:getContent` and compare the document with the version you restored, in each language.
2. Wait for the publish. Call `giantcontext:listWorkflowRuns` with `sort: "createdAt:desc"`. If a run made after the restore is still going, look again in 20 seconds. If one failed, `giantcontext:getWorkflowRun` names the step and the reason. Report both.
3. Open the page from `giantcontext:listProjectUrls`, in each language. A site with several languages puts the language first: `https://<host>/<language>/<path>`. For a restored item with a page of its own, check it is back at its address.
4. If you can't open the site, `giantcontext:getContentText` shows the words in the default language as they would publish now. Say you checked that and not the live page.

## Report

- What came back: the document or item, the version number and when it was saved, with a link.
- Whether it is live.
- What the restore took away, and any field you set back.
- What no tool could undo, and where in the console the user can.
