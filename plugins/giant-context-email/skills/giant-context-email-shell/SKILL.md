---
name: giant-context-email-shell
description: Changes the header or footer that the emails from a Giant Context project wear, such as the logo, the words and links, the social icons, and the postal address and contact lines printed at the foot. Use when someone wants their emails' header, footer, logo, address, sign-off or unsubscribe area changed. The website's header and footer are giant-context-site-shell.
---

# Change the email header and footer

An email header or footer is one document shared by every email that names it. A save is live at once: the next send of each of those emails wears it, Mind's planned sends included. Below the footer, every campaign and Mind send also prints the sender's details and an unsubscribe link from the email app's settings.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Note its `defaultLocale` and `enabledLocales`. Get the `email` app's id from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

## Find where the change belongs

| The user wants to change | It lives in |
| --- | --- |
| The logo, words or links at the top | the email header |
| Words, links, a sign-off or the social icons at the bottom | the email footer |
| The sender's name, postal address, phone or other contact, or the line saying why a reader gets the mail | the email app's settings, printed below the footer |
| The unsubscribe link | the platform. It prints on every campaign and Mind send, and can't be removed or reworded |
| Which accounts the social icons show | the Socials app's links, under Socials > Settings > Links in the console. No tool edits them |

The product's own emails, such as sign-in links and invitations, print neither the sender's details nor the unsubscribe link.

Don't put an unsubscribe link or the postal address in the footer itself. The foot already prints them, so they would show twice.

## Read before you change

1. `giantcontext:listContents` with `contentType` `email_header` or `email_footer` and the email app's id.
2. `giantcontext:listContents` with `contentType` `email`. Each row's `headerId` and `footerId` say which emails wear which. Count them, and note any with `requiredByCode` true, which the product sends.
3. `giantcontext:getContent` with `contentType` `email_footer` (or `email_header`) and its id. `html` has a `data-gc-id` on every element and the default language's words in place. `locales` holds the other languages. Keep the whole answer. It is your way back.
4. `giantcontext:getContentPreview` on one email that wears it, at `desktop`, to see it in place.

For the foot lines, `giantcontext:getAppSettings` on the email app. Keep the values you read.

When several footers exist and the user names none, ask which. When emails wear different ones, say which emails each change reaches.

## Ask before you change

Show the user:

- each element or setting that changes, with the old words and the new, in every language
- which emails wear it, by name, and that the change reaches their next send, Mind's planned sends included
- whether the product's own emails wear it

Then wait for a yes. One yes covers what you showed. Skip the question when the user gave the exact new words for one language-free value, such as a phone number, and there is nothing left for you to choose. A translation you wrote is a choice, so show it.

Take facts from the user, the site or its files. Don't invent an address, a phone number, opening hours or a handle.

## Change words or a link

`giantcontext:updateElement` with `contentType` `email_footer`, the footer's id, the element's `data-gc-id` as `elementId`, and only what changes:

```json
{
  "contentType": "email_footer",
  "contentId": "<footer id>",
  "elementId": "<data-gc-id>",
  "words": [
    { "key": "en", "value": [{ "key": "<its data-gc-key>", "value": "Open Tuesday to Sunday, 7am to 3pm" }] },
    { "key": "fr", "value": [{ "key": "<its data-gc-key>", "value": "Ouvert du mardi au dimanche, de 7 h à 15 h" }] }
  ]
}
```

Send the words for every language in `enabledLocales`, or the others keep the old text.

For a link, set `href` in `attributes`: a page on the site as `{{ '<content id>' | link }}`, with the id from `giantcontext:listProjectUrls`, and another site by its full address.

## Change the logo

Find the logo's image element in the header. If its `src` names `brand:logo`, it shows the brand's logo, and a new logo in the brand changes it in every email and on the site. The giant-context-brand skill does that.

To change it in emails only, set `src` on that element with `giantcontext:updateElement` to `{{ '<file id>' | file }}`. Find the picture with `giantcontext:searchFiles`, and check it is public with `giantcontext:getFile`, since an email can't print a private file. Set its alt text in the same call when the words change.

## Add or remove a section

`giantcontext:getSiteSectionCatalogue` lists the sections whose ids start with `email-`. Ask for one by id in `sections` to see its keys. Useful ones here are `email-text`, `email-social-icons`, `email-logo`, `email-button` and `email-divider`.

`giantcontext:insertElement` with `contentType` `email_footer`, the `type`, `words` in each language, and `afterId` or `beforeId` to place it. A section goes beside another, never inside one. Nothing goes inside a guided section.

`email-social-icons` prints one icon for each link under Socials > Settings > Links. With no links there it prints nothing, so check with the user first.

`giantcontext:deleteElement` with the section's root id removes it and its words.

If a save is refused, the message names what is wrong. Fix that and send it again.

## Change the sender's details

`giantcontext:updateAppSettings` on the email app with only the keys that change. Each is one value per language, sent whole:

```json
{
  "settings": [
    { "key": "senderAddress", "value": { "en": "...", "fr": "..." } }
  ]
}
```

| Key | What prints |
| --- | --- |
| `senderName` | who the mail is from |
| `senderAddress` | the postal address, which anti-spam law asks for |
| `senderContact` | one more way to reach the sender, such as a phone number |
| `senderReason` | why the reader gets the mail. Optional |
| `replyTo` | where a reply goes. One email address, not per language |

A send is refused while the name, the address, the contact or the reply address is empty. Never clear one of those.

If the footer also has the old address typed in, it prints twice. Offer to take it out of the footer.

## Give some emails a different footer

1. `giantcontext:createContent` with `contentType` `email_footer`, the email app's id, and a `name`.
2. Add its sections as above.
3. After a yes, `giantcontext:updateContentMeta` on each email with `contentType` `email` and `footerId` set to the new footer's id. A published email wears it from its next send.

## Check the result

1. `giantcontext:getContent` on the header or footer. Compare the element with what you sent, in each language.
2. `giantcontext:getContentPreview` on an email that wears it, at `desktop` and then `mobile`. It pictures the email as an inbox shows it, in the default language. Say you read the other languages and didn't see them.
3. For a setting, `giantcontext:getAppSettings` again.

No tool sends a test. The user sends one to themselves from any email in the console, under Email > Emails, with Send test email.

If something went wrong, `giantcontext:listContentVersions` with `contentType` and `contentId` lists the saves, and `giantcontext:restoreContentVersion` puts one back, live at once. For a setting, send the old values you kept.

## Report

- What changed, old and new, in each language.
- Which emails wear it, and that their next send carries it.
- What is left for the console: the social links, a test send.
