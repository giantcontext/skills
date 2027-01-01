---
name: giant-context-crm-cleanup
description: Tidies the people in a Giant Context project, such as two spellings of one tag, two custom fields that hold the same answer, fields almost nobody uses and people listed twice. Use when someone says their contacts are messy, tags overlap, fields repeat or a person appears twice, rather than when sorting new form leads.
---

# Tidy the CRM's tags and fields

You find the tags and custom fields that drifted apart, show the merge with its counts, make it after a yes, and count again. People listed twice are merged by a person in the console, since no tool merges, edits or deletes a person.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

People belong to the project, with or without a CRM app. The console's contact pages and its Duplicates list are in the CRM app.

## Read what is there, and keep it

1. `giantcontext:getAnalyticsReport` with `dimension: "people-by-tag"` and the project's `projectId`. Each row is a tag and how many people carry it.
2. `giantcontext:getPersonPropertyKeys`. Each key is a custom field, with how many people carry it, a few sample values and `sources`, what wrote it, such as `manual` or a form.
3. `giantcontext:listSegments`, then `giantcontext:getSegment` on each. Note every tag and key a segment's `filterTree` names.

Keep these answers. They are the counts you check against afterwards, and the way back.

## Find what drifted

**Tags.** A tag is exact text, so `Wholesale`, `wholesale` and `whole sale` are three tags. Look for capitals, spaces, hyphens, plurals and typos. Two tags that mean different things, such as `trial` and `trial-ended`, stay apart.

**Fields.** Look for two keys that hold the same answer, such as `team_size` and `company_size`. Compare the sample values and the sources. A form that writes `phone_number` while the console writes `phone` is one field from two places. When the values differ in kind, such as numbers under one key and words under the other, ask the user before treating them as one.

**Rare fields.** A key that one or two people carry is often a typo of another. `giantcontext:getPersonPropertyKeys` lists only keys someone carries, so a field nobody uses doesn't appear. No tool removes a field from people. Report the rare ones and offer to merge each into the key it should have been.

Keep the name more people carry, unless the user wants the other.

If a source names a form, that form will write the old key again with its next entry. Say so, since the user has to change the form's field too.

## Ask before you merge

Show one table: the old name, the new name, how many people carry each, and the segments that name the old one. Say what can't be undone:

- **A field merge has no undo.** Where a person carries both keys, the newer value is kept and the other is dropped. Saved segments that named the old key are changed to name the new one.
- **A tag merge** can be undone by moving people back, but only from the list of who had which. Keep that list.

Then wait for a yes. One yes covers the table you showed. Don't merge on spelling alone when the meaning is in doubt. Ask.

## Merge two fields

Call `giantcontext:mergePersonPropertyKeys` with `fromKey`, the key to drop, and `toKey`, the key to keep. It answers `peopleMoved`. Compare that with the count you read for `fromKey`.

## Merge two tags

No tool renames a tag, so move each person:

1. `giantcontext:listPeople` with `pageSize: 100` and `lite: false`, since a list leaves out each person's tags otherwise. Read every page. Keep the people whose `tags` hold the old tag, spelled exactly. Keep their names and ids: that list is the way back.
2. For each person, `giantcontext:tagPerson` with the new tag, then `giantcontext:untagPerson` with the old one. Adding first means nobody is left with neither. Adding a tag a person already has changes nothing.
3. If the list runs to hundreds, tell the user how many people it covers before you start.

A segment whose filter names the old tag loses these people, since a tag merge doesn't touch segments. Name each one and offer to reword it with the giant-context-segments skill. A new description clears the segment's approval, so a person approves it again.

## People listed twice

Two people in one project can't share an email address, so a pair listed twice has two addresses, or one has none. Read everyone with `giantcontext:listPeople`, `lite: false` and `sort: "lastName:asc"`, and look for:

- the same first and last name, at the same company
- the same name, with addresses at the same domain, leaving out free-mail domains such as gmail.com
- the same phone number written two ways

List each pair with why it matches. Don't decide which record is right.

No tool merges, edits or deletes a person. Tell the user where each is done in the console:

- **Merge a pair:** CRM, Duplicates. It lists likely pairs and lets the person choose which answers to keep. Which likenesses it uses is a CRM setting, covered by the giant-context-app-settings skill.
- **Fix a name or a phone number:** CRM, Contacts, the person, Edit Contact.
- **Erase someone who asked to be forgotten:** the contact's Danger Zone tab, Erase. It can't be undone.
- **Add people from a file:** CRM, Contacts, Import.

## Check

1. `giantcontext:getAnalyticsReport` with `people-by-tag` again. The old tag should be gone. The new tag's count should be what it was, plus the people moved who didn't have it.
2. `giantcontext:getPersonPropertyKeys` again. The old key should be gone and the new one should carry more people.
3. `giantcontext:getPerson` on one person you moved.

If a count doesn't add up, find the people behind the difference before you change anything else.

## Report

- each merge, with the counts before and after
- the pairs that look like one person, for the user to merge in the console
- rare fields left as they are
- segments that name an old tag, and forms that will write an old key again

Keep personal details in the conversation. Don't copy them into a page, a post or a shared report.
