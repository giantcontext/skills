# Moving a page by hand

## Contents

- Save the pictures
- Make the draft
- Add the body
- Point the links
- Publish

## Save the pictures

Collect the address of each picture the old page shows: its images, its featured image and its share image. Then call `giantcontext:saveFilesFromUrls` with up to 50 at a time:

```json
{
  "items": [
    { "url": "https://old-site.example/uploads/rye-loaf.jpg", "name": "rye-loaf.jpg", "isPublic": true },
    { "url": "https://old-site.example/uploads/shop-front.jpg", "name": "shop-front.jpg", "isPublic": true }
  ]
}
```

- Send `isPublic: true` for a picture a page prints. A private file can't go live.
- The server fetches each one: public https addresses only, up to 25 MB, images, PDF, SVG and video.
- The results come back in the order sent, each with `ok`, and a `file` or an `error`. Keep each `file.ref`, written `file:<id>`, beside its old address. Report each one refused, with its reason.
- An address saved before answers its earlier file with `deduped: true`, so a second run saves nothing twice.
- For a share image, send `transform` as `{ "width": 1200, "height": 630, "fit": "cover", "format": "webp" }`.

Then give each picture the old site's alt text with `giantcontext:updateFile`, sending `altText` only. A gallery that lists the project's files prints it, and so does a draft that picks the picture later. The alt text on a page's own image is set on the page, below.

## Make the draft

Read a page here of the same kind first: `giantcontext:listContents` with `website_page` or `website_post`, then `giantcontext:getContent` on the closest one. Follow its `layoutId`, its sections and the shape of its `seo`.

Call `giantcontext:createContent` with `website_page` or `website_post`, the website app's id, and `fields`:

```json
[
  { "key": "name", "value": "About" },
  { "key": "slug", "value": "about" },
  { "key": "status", "value": "draft" },
  { "key": "title", "value": { "en": "About the bakery", "fr": "À propos de la boulangerie" } },
  { "key": "seo", "value": { "title": { "en": "..." }, "description": { "en": "..." } } },
  { "key": "layoutId", "value": "<the similar page's layoutId>" }
]
```

- Send `status` as `draft` each time. A page made without one can come out live.
- Use the old slug when this site doesn't already use it, so the address stays the same. A slug is lowercase letters and digits in words joined by `-` or `/`.
- Take `seo.title` and `seo.description` from the old page's `<title>` and `<meta name="description">`.
- Send `title` in each language the project serves. The server stores it as sent.
- A post also takes `excerpt`, `authorName`, `tags`, `featuredImageUrl` as `file:<id>`, and `publishDate`, the old post's date as an ISO time with its time zone. Reuse tags the site's posts already have, from `giantcontext:listWebsiteTags`.

If the slug is taken, ask the user which page keeps it.

## Add the body

Call `giantcontext:getSiteSectionCatalogue` with `host` set to the site's address, without `https://`, once. It lists the sections, the theme's classes and the rules a save enforces. Ask for the ones you will use by id in `sections`.

Add the body with `giantcontext:insertElement`, one section at a time. With no `afterId`, `beforeId` or `intoId`, it goes at the end.

**A post or a page of plain prose:** the `markdown` section, with the old text as markdown in its `body` setting, one value per language. The site import moves prose the same way. Keep the old headings, lists, links and pictures. Write a picture as `![<alt text>]({{ '<file id>' | file }})`.

```json
{
  "contentType": "website_post",
  "contentId": "<post id>",
  "type": "markdown",
  "settings": [{ "key": "body", "value": { "en": "Our dark rye returns...", "fr": "Notre seigle noir revient..." } }]
}
```

**A designed page:** a library section the site already uses, by `type`, with `words` by language, then by the keys the catalogue lists, and `lists` for its rows. Or your own markup in `html`, one element with everything inside it:

```html
<section class="py-16 px-6">
  <div class="mx-auto max-w-3xl">
    <h2 class="text-h2" data-gc-key="">Our story</h2>
    <p class="mt-4" data-gc-key="">We opened in a converted boathouse and still bake there.</p>
    <img class="mt-8 rounded-box" src="{{ '<file id>' | file }}" alt="{{ 'story.picture' | t }}" />
  </div>
</section>
```

- Put an empty `data-gc-key` on each element that holds words. Alt text is a word too: write it as `{{ '<key>' | t }}` and send its words.
- Send `words` for each language the project serves. A key with no words is refused with `SECTION_WORDS_MISSING`, which names it.
- Use the theme's classes from the catalogue, such as `bg-base-200` and `text-primary`, never the old site's colours or pixel sizes.
- The header and footer come from the layout. Leave the old site's menu and footer out of the body.
- No scripts, no inline event handlers and no style tags. An embed the old page had, such as a map or a booking widget, goes in the report for the user to decide on.

When a save is refused, the message names what is wrong. Fix that and send it again.

## Point the links

A link to another page of the old site should point at that page here, as `{{ '<content id>' | link }}`, with the id from `giantcontext:listContents` or `giantcontext:listProjectUrls`. A page not moved yet has no id: note the link and set it once the page exists, with `giantcontext:updateElement` and `attributes` as `[{ "key": "href", "value": "{{ '<content id>' | link }}" }]`.

A link to another website stays as it was.

## Publish

Picture the draft with `giantcontext:getContentPreview` on `desktop` and `mobile`, and read its words with `giantcontext:getContentText`. Show it with the old page's address. After a yes, `giantcontext:publishContent`, then `giantcontext:listWorkflowRuns` with `sort: "createdAt:desc"` until the run finishes. If it failed, `giantcontext:getWorkflowRun` says why.
