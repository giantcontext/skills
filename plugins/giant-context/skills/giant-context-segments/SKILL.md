---
name: giant-context-segments
description: Defines a group of people in a Giant Context project from a plain description, checks who is in it, and renames, narrows or deletes one. Use when someone wants an audience, segment or group of contacts made, counted, changed or removed, such as wholesale customers or people who came to an event, apart from writing an email to them.
---

# Define a group of people

A segment is a group of people described in plain words. Mind, Giant Context's marketer, turns the words into a filter, and the group is worked out again on each read, so a person who fits later joins it without a change. A segment sends nothing and changes no person.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

People and segments belong to the project, so these tools need no app id. In the console, segments sit under CRM, Segments.

## Read what the CRM holds

A filter can only match what people already carry. Read that first, so the description uses words that exist.

1. `giantcontext:getAnalyticsReport` with `dimension: "people-by-tag"` and the project's `projectId`. Each row is a tag and how many people have it.
2. `giantcontext:getPersonPropertyKeys`. Each key is a custom field, with how many people carry it, a few sample values and the sources that wrote it, such as `manual` or a form.
3. `giantcontext:listSegments`. If one already describes the group, offer it before making another.

A filter can match:

- a tag
- a custom field's value, how recently it was written, or what wrote it
- a person's first or last name, title, department, status, source or language
- when a person was added or last active, within the last so many days
- whether a person has an email address or has visited the site
- something a person did, such as sending a form, when the project records that kind of event

A filter can't match:

- consent, subscription or opt-in. The server checks those for each send.
- anything a person said or wrote
- a top ten, an average, or anything that compares people with each other
- a fixed date. Time is always "in the last N days", counted from now.
- an attribute the project doesn't record. Mind refuses it rather than guessing.

## Write the description

Turn the request into one or two sentences that name the tags and fields that exist, spelled as the CRM spells them. "Our wholesale customers" becomes "People tagged wholesale" when the tag is `wholesale` and 31 people carry it. Tell the user how their words map to what the CRM holds.

If the request needs something the project doesn't record, such as "people who ordered twice" with no field for orders, say what is missing and stop. A group that comes close to the request reads as right and holds the wrong people.

When the user asks for "subscribers" or "people who opted in", explain that consent can't be part of a segment, since the server checks it at send time. Offer the group without it, such as "People tagged newsletter", and say the preview will count how many of them can be emailed.

Give it a short name. Names are unique in the project, ignoring case. `DUPLICATE_SEGMENT_NAME` means another segment has it.

## Ask before you create, change or approve one

Show the user the name, the description, and the tags or fields it relies on with their counts. Wait for a yes, then create it. One yes covers creating it and reading its preview.

Ask again before each of these, showing what changes:

- **A new description:** the old words and the new. It clears the filter and the approval, and Mind compiles it again.
- **Approval:** the filter in plain words, the two counts and the sample. Approval records that a person looked at the group. Never approve on your own reading.
- **Deleting:** the name and description. There is no trash for segments.

## Create it and read the filter

1. `giantcontext:createSegment` with `name` and `description`. The answer has no filter yet, since Mind compiles it in the background.
2. Wait 15 seconds, then call `giantcontext:getSegment`. Repeat until `compiledAt` or `compileError` is filled.
3. A `compileError` is Mind's reason, in words. Tell the user, propose wording that answers it, and after a yes send it with `giantcontext:updateSegment` as `description`.
4. Read `filterTree` and write it back as sentences. `all` means each part must match, `any` means one part is enough, and `not` turns a part around. The parts are `tag`, `property` (a custom field), `field` (a column such as `status`), `recency`, `identifier` and `edge` (something the person did).

```json
{ "all": [{ "tag": "wholesale" }, { "recency": "lastActivityAt", "withinDays": 90 }] }
```

That reads "tagged wholesale, and active in the last 90 days".

Compare the sentences with the request, word by word: the same tag in the same spelling, the same field and value, "and" where the user meant and, no condition the user didn't ask for. If they differ, reword the description and compile again. Don't keep a filter that is close.

## Check who is in it

Call `giantcontext:getSegmentPreview`. It returns:

- `total`: everyone the filter matches now
- `deliverable`: how many of them hold a subscribed email address that isn't stopped
- `sample`: up to ten names, the most recently active first

Report both numbers: "14 people, and 9 of them can be emailed." `SEGMENT_NOT_COMPILED` means Mind hasn't finished, or the last compile failed, and carries the reason.

If a name in the sample looks wrong, or the total is far from what the user expects, call `giantcontext:getPerson` on that person. Their tags and fields show why they matched.

The preview shows ten names. No tool lists the whole group. The user sees everyone on the segment's page in the console, under CRM, Segments.

Keep names and details out of anything public, such as a page or a post.

## Rename, narrow or delete one

- **Rename:** `giantcontext:updateSegment` with `name` alone. The filter and the approval stay.
- **Narrow or widen:** `giantcontext:updateSegment` with a new `description`. Read the filter and the preview again afterwards, since the group changed.
- **Delete:** first `giantcontext:getSegment`, and keep the name and description. Then `giantcontext:deleteSegment`. It removes the definition at once and touches no person. To bring it back, create it again from what you kept. It will need approving again.

Before deleting, check the name matches the one the user means. Two segments can have close names.

## Approve

Call `giantcontext:approveSegment` once the user has seen the filter in plain words, the two counts and the sample, and says yes. Only a compiled segment can be approved. Approval sends nothing.

## Report

- the segment's name and description, and the filter in plain words
- the total, how many can be emailed, and the sample
- whether it is approved
- the tags or fields the request needed that the CRM doesn't hold
- what the user does in the console: seeing everyone in the group, under CRM, Segments

To write an email for the group, the giant-context-newsletter skill has the steps.
