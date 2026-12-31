---
name: giant-context-access-review
description: Lists who can reach a Giant Context organization, its projects and its apps, with each person's role and the invitations still open, so a person can see who should lose access. Use when someone asks who has access, a colleague left, or a security review is due. It covers the team who work in the console, not the readers of a members-only site.
---

# Review who has access

You read who belongs to the organization, what each role reaches, which invitations are still open and who is told about visitors' messages, then report. This skill changes nothing. A person removes someone or changes a role in the console.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the organization

Call `giantcontext:listMyOrganizations`. If one organization fits, use it and name it in your first message. If several fit, ask which one. Its `memberRole` is the user's own role there.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

A full review needs the organization's owner or admin role. Other roles can read the member list but not the invitations or each app's members. When a call is refused, say which part you couldn't read and who can.

## What each role reaches

The organization role reaches every project. A role on a project or an app adds to it and never takes away: the stronger of the two counts.

| Organization role | Reaches |
| --- | --- |
| owner | Everything, including billing and deleting the organization. Every project as owner, every app as admin |
| admin | Members, projects and settings. Every project and every app as admin |
| editor | Every project's contacts, files, branding and legal pages. Can create projects. An app's pages and emails only with a role on that app |
| viewer | Every project's contacts, files, branding and reports, read-only. An app only with a role on that app |
| no role | Only the projects and apps given to them |

A role on a project gives the same person a role on each of its apps. App roles are `admin`, `editor` and `viewer`, plus `sender` on the email and socials apps, which can send mail and posts.

## Read the organization

1. `giantcontext:listOrganizationMembers`, every page. Each row has the member's `id`, their `userId`, name, email, role, title and when they joined. `undeliverable` means mail to them is stopped. Check that the rows you read match `meta.total`.
2. `giantcontext:listOrganizationInvitations`, every page. An invitation with no `acceptedAt` whose `expiresAt` is still ahead is open: whoever reads that inbox can accept it and get the role. One past `expiresAt` has expired. Give each open one its email, role, who sent it and when it expires.

## Read each project and app

1. `giantcontext:listProjects`, every page.
2. For each project, `giantcontext:listProjectMembers`. These are roles given on the project itself, on top of the organization role. A member with the role `generation-agent` is the platform's own account that builds drafts. Leave it out of the findings.
3. `giantcontext:listProjectApps`, then `giantcontext:listAppMembers` for each app. These are roles given on that app.

To read one row of either list in full, with the person's profile and title, pass its membership `id` to `giantcontext:getProjectMember` or `giantcontext:getAppMember`. That id belongs to the row on that project or app, not to the person's organization membership.

## One person

When the question is about one person, such as someone who left:

1. Find them with `giantcontext:listOrganizationMembers` and `search` set to their name or address. If two people fit, ask which one.
2. `giantcontext:getOrganizationMember` with their member `id` for their role and join date.
3. `giantcontext:listMemberProjectMemberships` and `giantcontext:listMemberAppMemberships` with the same `id`. Each lists every project or app with the role given there, or null where none was given. A null row can still be reached through their organization role, so read it with the table above.
4. `giantcontext:getAppSettings` on the forms app and the chat app. Look for their `userId` in `notifyUserIds`, `escalationUserIds` and `newChatNotifyUserIds`, and for their address in the chat app's `escalationEmail`. While they stay in the organization, they keep getting new form entries and chat handoffs, which hold visitors' names and messages. `escalationEmail` is a plain address, so it keeps getting handoffs, with the visitor's email, phone and transcript, even after they leave.

## What the tools don't show

- **Service accounts**, which scripts and agents use with API keys, are left out of the member list. The console lists them under Organization settings, Service Accounts, each with its keys.
- **Readers of a members-only site** are not the team. Leave them out.

Say both in the report, so a review isn't taken as complete without them.

## Report

Write for someone deciding who keeps access:

| Person | Organization role | Projects and apps beyond that | Joined |
| --- | --- | --- | --- |

Then:

- open invitations, with who sent each and when it expires
- for one person, everything they can reach and every list that tells them about visitors
- anything worth a second look, such as an admin who joined long ago with no title, or an open invitation to an address outside the business
- what you couldn't read and why

Keep the report to the user. Don't copy members' addresses into a page or a post.

## What a person does in the console

No tool changes a role, removes a member or revokes an invitation. Tell the user where:

- **Change someone's role, or their projects and apps:** Organization settings, Members, the person, Permissions.
- **Remove someone:** Organization settings, Members, the person, Danger Zone. Their project and app roles go with them, and their API keys for the organization stop working. The owner can't be removed until ownership moves to someone else.
- **Revoke an open invitation:** Organization settings, Invitations.
- **A project's own members:** the project's Settings, Members.
- **A service account's keys:** Organization settings, Service Accounts.
