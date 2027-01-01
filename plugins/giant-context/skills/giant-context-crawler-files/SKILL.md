---
name: giant-context-crawler-files
description: Adds or changes the small files a Giant Context site serves to other services and to AI tools, such as security.txt, an app association file or a proof under /.well-known/, and the text at the end of llms.txt, and reads robots.txt. Use when someone asks about llms.txt, security.txt or robots.txt, a service asks for a file under /.well-known/, or someone wants to know what AI tools read on their site. A DNS record a service asks for belongs to the domain check skill.
---

# Manage the files crawlers and services read

A site answers a few addresses that are files, not pages. You read what each serves now, write the new text after a yes, and open the address to check it. Each of these is live on every domain of the project the moment it is saved.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

| Address | What it is | Changed with |
| --- | --- | --- |
| `/.well-known/<name>` | A file the project keeps, such as `security.txt`, `apple-app-site-association`, `assetlinks.json` or a directory's domain proof | `giantcontext:createProjectWellKnownFile`, `giantcontext:updateProjectWellKnownFile` |
| `/llms.txt` | A list of the site's pages, written by the platform on each publish, then the website's own `llmsTxt` text | `giantcontext:updateAppSettings`, for the text at the end only |
| `/robots.txt` | Which crawlers may read which paths | The console only |
| `/sitemap.xml` | Every listed page, written by the platform | Nothing to change |

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Get the website app's id from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

`giantcontext:listProjectDomains` gives the hosts. Every host of the project serves the same `/.well-known/` files, aliases included, with no redirect. The site's home is the row with `isHome: true`.

## Read what is served now

1. `giantcontext:listProjectWellKnownFiles`. Each row has its `name`, the `content` served and the `contentType`. `giantcontext:getProjectWellKnownFile` reads one by id.
2. `giantcontext:getAppSettings` on the website app. `settings.llmsTxt` is the text added at the end of `/llms.txt`. Absent means none.
3. `giantcontext:getProjectApp` on the website app. `robotsTxt` is the site's own robots.txt text. Null means the platform's default.

Keep what you read. It is the way back if a change goes wrong.

If you can open web addresses, open `https://<home host>/llms.txt` and `https://<home host>/robots.txt` too, since those are what a crawler gets.

## What AI tools read

Most AI tools and search engines read the pages themselves, as `/robots.txt` allows. Some read `/llms.txt` first, a short index of the site: its name, its description, the pages grouped as pages, blog, knowledge base and developer docs, then the `llmsTxt` text. The platform writes the list from the published, listed pages, the same ones `/sitemap.xml` holds. A page hidden from listings is left out of both.

When someone asks what AI tools see, read the three files and say what each tells a crawler. Changing nothing is the answer until they ask for a change.

## Write a well-known file

Take the content exactly as the service gave it. Copy a token, a team id or a fingerprint character for character, with its spacing and quotes. Never invent one, and never fill a missing one with a sample. Ask the person for it.

- **Name.** The part after `/.well-known/`, such as `security.txt` or `apple-app-site-association`. Letters, digits, dots, dashes and underscores, with slashes between segments. Use the name the service asked for, with no extension added.
- **Type.** A name ending in `.json`, and `apple-app-site-association`, is served as JSON. Any other name is served as plain text. Check JSON parses before you send it.
- **`security.txt`.** It needs a `Contact:` line, such as `Contact: mailto:` and the address, and an `Expires:` line with a date and time no more than a year ahead. Take the address from the person or from the site's own pages, and ask them for the expiry. Add `Preferred-Languages:` with the site's languages if they want.

A service that asks for a file at the root of the site, such as `ads.txt`, can't be served this way. The root holds only `robots.txt`, `sitemap.xml` and `llms.txt`, which the platform writes. Say so, and ask whether the service accepts a `/.well-known/` address instead.

A service that asks for a DNS record, such as a TXT proof, needs the person's DNS host, not a file.

## Write the llms.txt text

The text goes at the end of `/llms.txt`, after the list of pages. Write facts the site's own pages state, such as what the business does and where to find prices or support. Leave the page list to the platform. Write in the site's default language.

## Ask before you save

Show the person:

- the project, and the address the file will be served at on the home host, plus a note that every host of the project serves it
- the full new text, and the text it replaces, if any

Then wait for a yes. One yes covers what you showed. The file is live on every domain as soon as it is saved.

No tool removes a well-known file. Say this before adding one. The person removes it in the console, in the website's settings on the Well-known Files tab.

## Save

- **A new file:** `giantcontext:createProjectWellKnownFile` with `name` and `content`. `DUPLICATE_WELL_KNOWN_FILE` means the name exists: read that file, show the change, and update it. `WELL_KNOWN_NAME` means the name isn't allowed, and the message says why.
- **A change:** `giantcontext:updateProjectWellKnownFile` with the file's id and the `name` or `content` that changes. The site's config is published again after the save.
- **The llms.txt text:** `giantcontext:updateAppSettings` on the website app. Send only that key:

```json
{ "settings": [{ "key": "llmsTxt", "value": "..." }] }
```

A `null` value clears it. Keys you don't send keep their value.

- **robots.txt:** no tool changes it. The person edits it in the console, in the website's settings on the Robots.txt tab. Give them the text to paste if they ask for one, and say which crawlers it would let in or keep out.

## Check

1. Read it back: `giantcontext:getProjectWellKnownFile`, or `giantcontext:getAppSettings` for the llms.txt text. Compare it with what you sent.
2. Open the address on the home host, and on one other host if the project has one. For a well-known file, compare the text served with what you sent, and check it answers with no redirect. For llms.txt, look for your text at the end.
3. A change to an existing file publishes the site's config again. If the address still shows the old text, call `giantcontext:listWorkflowRuns` with `sort: "createdAt:desc"` and the filter `{ "key": "type", "values": ["site-settings-publish"] }`, and wait for that run to finish.
4. If you can't open the site, say you checked the saved text and not the live address.

## Report

- what each address serves now, with the link
- the old text you kept
- what is left for the console: removing a file, changing robots.txt
