---
name: giant-context-brand
description: Changes the colours, fonts, logo, favicon, button and card style, widths or share card of a Giant Context site's brand, keeps text readable in light and dark mode, and checks the pages after the save. Use when someone has a new brand or logo, wants the site's colours or fonts changed, or wants buttons, corners or shadows to look different across the whole site.
---

# Change the look of a Giant Context site

You read the brand the site wears, show each value you would change, save after a yes and look at the pages. A brand has no draft and no history. A save is live at once, and the values you read first are the only way back.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project and its brand

1. Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one.
2. `giantcontext:listProjectApps`. The website app's `brandingId` is the brand the site wears. The knowledge base and other apps each name theirs.
3. `giantcontext:listProjectBrandings` lists the project's brands. `giantcontext:getProjectBranding` with the site's `brandingId` reads it in full.

Look the ids up each time.

Keep the whole answer from `giantcontext:getProjectBranding`. Its `resolved` lists every value the site uses, each marked `derived` when the platform worked it out rather than a person choosing it. To undo, you send back what you kept.

Choosing which brand a site wears is done in the console, in the website's settings under Design. No tool switches it.

## Work out the change

Change only what the user asked for. Leave every other value as it is.

**Colours.** `theme` holds two sets of tokens, `light` and `dark`. Send only the tokens that change, as hex such as `#1F6F54`.

| The user says | Token |
| --- | --- |
| Main colour, brand colour | `color-primary`, with `color-primary-content` for the words on it |
| Second colour | `color-secondary` and `color-secondary-content` |
| Accent, highlight | `color-accent` and `color-accent-content` |
| Background | `color-base-100`, with `color-base-200` and `color-base-300` for bands and borders |
| Text colour | `color-base-content` |

The server refuses a colour pair a reader can't read, and names the pair:

- body text, `color-base-content`, needs 4.5:1 against `color-base-100`, `color-base-200` and `color-base-300`;
- each colour's words, its `-content` token, need 3:1 against that colour.

So when the main colour changes, pick its `-content` colour too, usually white or a very dark shade of it. Ask whether dark mode changes as well. If it does, propose a dark value that keeps the same feel and passes the same floors.

**Fonts.** `fontHeading`, `fontBody` and `fontMono`, each a Google Fonts family name, spelled as Google Fonts spells it, such as `Playfair Display`.

**Logo and favicon.** `logoUrl`, `logoDarkUrl` for dark backgrounds, `faviconUrl`, and `logoAlt` for the words a screen reader says. A logo is a web address. Find the file in the library with `giantcontext:searchFiles` or `giantcontext:listFiles`, and use its `url`. It must be public (`isPublic: true`), since a site can't load a private file. If the logo is on the user's computer, giant-context-upload-files sends it to the library first, as a public file.

**Shapes.** `buttonStyle` is `squared`, `rounded` or `pill`. `inputStyle` is `outlined`, `filled` or `standard`. `cardStyle` is `flat`, `elevated` or `outlined`. `shadowIntensity` is `none`, `subtle`, `medium` or `strong`. `borderRadius` is in pixels. A button or card that sets its own class keeps it.

**Sizes.** `contentWidth` and `wideWidth`, `headingSizes`, `fontScale`, `spacingScale`, `headingWeight`, `bodyWeight`, `lineHeight` (`tight`, `normal`, `relaxed`) and `letterSpacing` (`tight`, `normal`, `wide`). The wide width can't be narrower than the content width.

**Share card.** `shareCardTemplateUrl` is the picture each page's share card is drawn on, cropped to 1200 by 630: a public file as `file:<id>`, or an `https` address.

Sending `null` for a value returns it to derived.

Take colours, fonts and the logo from the user or their files. Don't invent a brand colour. If the user names a colour in words, such as "forest green", propose a hex value and show it.

## Ask before you save

Always ask. Show:

- the brand's name, and which apps wear it;
- each value, old and new, in light and dark;
- the contrast of each changed pair, as you work it out;
- what the save does: the site's stylesheet and the pages that print the logo publish again on their own, and a new share card publishes every page.

No tool shows a brand before it is saved. The user can try a theme in the console, under Branding, which previews it before saving. Then wait for a yes. One yes covers the values you showed.

## Save

Call `giantcontext:updateProjectBranding` with the `brandingId` and only the values that change:

```json
{
  "theme": [
    { "key": "light", "value": [
      { "key": "color-primary", "value": "#1F6F54" },
      { "key": "color-primary-content", "value": "#FFFFFF" }
    ] }
  ],
  "buttonStyle": "squared"
}
```

If it is refused for contrast, the message names the pair. Pick a value that passes, show it to the user, and ask again: it is a new choice.

## Check the result

1. `giantcontext:getProjectBranding` again. Compare each value with what you sent.
2. Wait for the publish. Call `giantcontext:listWorkflowRuns` with `sort: "createdAt:desc"`. If a run made after your save is still going, look again in 20 seconds. If one failed, `giantcontext:getWorkflowRun` names the step and the reason. Report both.
3. `giantcontext:getContentPreview` on the home page, the page with the most buttons, and a post, with `viewport` set to `desktop` and then `mobile`. Get their ids from `giantcontext:listProjectUrls`. Look at headings, buttons, words on coloured bands, links, the logo in the header and footer, and the forms.
4. Open the live site. If you can, look at it in dark mode too. If you can't, say you checked the preview and not the live site.

If something looks wrong, show the user. To undo, send the old values you kept, with `null` for each value that was derived before.

## Report

- Each value changed, old and new.
- Pages you looked at, and anything that looked wrong.
- What needs the console: switching which brand a site wears, trying a theme before it is saved.
