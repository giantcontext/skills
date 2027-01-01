---
name: giant-context-launch-check
description: Checks a Giant Context site before launch and lists what to fix, covering domain, drafts, links, words, search listings, privacy, forms and phone layout. Use when someone is about to launch, asks if their Giant Context site is ready, or wants a site health check.
---

# Check a site before launch

You look at the site the way a visitor and a search engine would, and give one list of what to fix. The check changes nothing. Fixes come after, each with its own yes.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Note its `defaultLocale`, `enabledLocales` and `namesNeverTranslated`. Get the app ids you need from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

## Run the checks

Copy this list and fill it in. Do all of them before you report. Skip the parts for apps the project doesn't have.

```
- [ ] 1 Address
- [ ] 2 Drafts and leftovers
- [ ] 3 Pages, on desktop and mobile
- [ ] 4 Links
- [ ] 5 Search and sharing
- [ ] 6 Languages
- [ ] 7 Forms
- [ ] 8 Privacy and legal
- [ ] 9 Chat and email
- [ ] 10 Publishing
```

**1 Address.** `giantcontext:listProjectDomains`. The customer's own domain should be `active` and primary. For any other status, `giantcontext:getDomainVerificationInstructions` has the DNS records to add. Check both the bare domain and `www`.

**2 Drafts and leftovers.** `giantcontext:listContents` for `website_page`, `website_post` and `kb_article`. List each draft and ask if it should be live. `giantcontext:searchSources` for “lorem ipsum”, “your company”, “coming soon”, “test” and “example.com”. Look for template pages nobody edited.

**3 Pages.** `giantcontext:listProjectUrls` has what is live. Take the home page, the pages in the menu, the contact page and one post. For each, `giantcontext:getContentPreview` on desktop and mobile. Look for text that overflows, empty blocks, stretched images, low contrast and a phone menu that hides something. `giantcontext:getContent` shows whether there is one `h1`, whether images have alt text, and whether buttons say what they do. Look at the not-found page too: `giantcontext:listContents` with `website_not_found_page`.

**4 Links.** In the pages you read, and in the header and footer (`website_header`, `website_footer`), check that each link goes to an address in `giantcontext:listProjectUrls`, a redirect or a site that exists. Look for `#`, empty links and links to an old domain. If this site replaces another, ask for the old site's addresses and compare them with `giantcontext:listProjectRedirects`.

**5 Search and sharing.** `giantcontext:listProjectUrls` with `lite: false` has each page's search text. Find pages with no description, two pages with the same title, and pages that ask search engines to stay away. Check the site has an icon and a logo in `giantcontext:getProjectBranding`.

**6 Languages.** For each language the project serves, open the home page and one inner page. Look for words left in the wrong language.

**7 Forms.** `giantcontext:listContents` with `form`, then `giantcontext:getContent`. Check the labels, the required fields and the message after sending. `giantcontext:getAppSettings` on the forms app shows who gets told about an entry. If nobody does, that is a blocker. No tool here submits a form, so ask the user to send one entry from their phone, then find it with `giantcontext:listFormSubmissions`.

**8 Privacy and legal.** `giantcontext:listProjectLegalDocuments`, and the footer's links to them. `giantcontext:getWebsiteConsentSettings` and `giantcontext:getWebsiteTrackingSettings`. A site with a tag manager and no consent banner needs a person to decide. Say what you found. Don't say whether it meets a law.

**9 Chat and email.** `giantcontext:getAppSettings` on the chat app: does it show on the site, are its instructions about this business, and who is told when a visitor asks for a person? On the email app: sender name, postal address and reply address.

**10 Publishing.** `giantcontext:listWorkflowRuns` with `sort: "createdAt:desc"`. For a failed run that no later one fixed, `giantcontext:getWorkflowRun` says why. `giantcontext:listFileConflicts` lists facts that two files or pages state differently, such as opening hours.

If you can open the site in a browser, do that for the home page and the contact page, on a phone width. A preview is a picture of the saved page. It doesn't show the domain, the certificate or the chat button.

## Sort what you find

- **Fix before launch:** a visitor can't reach the site, can't contact the business, reads something false, or sees a broken or placeholder page.
- **Fix this week:** missing search text, weak alt text, a page that looks odd on one screen size.
- **Your call:** a draft that may be on purpose, a legal question, wording.

Each finding needs the page, what you saw, and the fix. “The Visit page says closed Monday, the footer says open daily” is useful. “Some inconsistencies in the content” isn't.

## Report

```markdown
**Ready to launch: yes / not yet.** <One sentence with the reason.>

## Fix before launch
1. <Page>: <what is wrong>. <The fix.>

## Fix this week
## Your call
## Checked and fine
## Not checked
```

Under “Not checked”, list what you couldn't do, such as sending a form. Don't leave a check out because it failed to run.

## Ask before you fix anything

Offer the fixes you can make, as a numbered list with old and new words, and wait for the user to pick. A save on a live page, header, footer or form shows at once. A redirect can't be edited or removed with these tools.

After the fixes, run those checks again and report only what changed.
