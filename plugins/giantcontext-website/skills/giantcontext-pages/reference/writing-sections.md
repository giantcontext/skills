# Writing sections

## Contents

- Read the catalogue
- Use a library section
- Write your own section
- Words and languages
- Rules a save enforces
- Change a section after it is in

## Read the catalogue

Call `giantcontext:getSiteSectionCatalogue` with `host` set to the site's address, without `https://`. It lists the sections, the classes the site's theme has, and the rules. Then call it again with `sections` set to the ids you plan to use. That returns their markup and the keys they print, without the rest of the library.

Each section says how it can be edited:

- `guided`: you fill in its words, settings and lists, and any of its words change later by key. Its markup stays the library's.
- `freeform`: it goes in as plain markup you can edit after.

Pick a section the site already uses before a new one, so the page looks like its neighbours.

## Use a library section

Send the section's id as `type`, and its words by language, then by key. Use the keys the catalogue gives:

```json
{
  "contentType": "website_page",
  "contentId": "<page id>",
  "type": "<section id>",
  "words": [
    { "key": "en", "value": [{ "key": "<key from the catalogue>", "value": "Bake with us" }] },
    { "key": "fr", "value": [{ "key": "<key from the catalogue>", "value": "Cuisinez avec nous" }] }
  ]
}
```

A section with rows takes them in `lists`, as plain text in the default language:

```json
"lists": [
  { "key": "questions", "value": [
    { "q": "What does it cost?", "a": "$85 a person." },
    { "q": "How many people come?", "a": "Eight at most." }
  ] }
]
```

`settings` holds the options the catalogue names.

**A library button goes in with a placeholder link**, such as `{{ 'content-id-of-the-contact-page' | link }}`. The save accepts it. After each insert, find each link in the answer and set the real one:

```json
{
  "elementId": "<the link's data-gc-id>",
  "attributes": [{ "key": "href", "value": "{{ '<content id>' | link }}" }]
}
```

Send that to `giantcontext:updateElement`.

With no `afterId`, `beforeId` or `intoId`, the section goes at the end of the page. A section goes beside another section, never inside one.

A refusal with `SECTION_WORDS_MISSING` names each key that has no words in the project's default language, such as `cta (en)`. Send that key's words in that language.

## Write your own section

Send `html` in place of `type` when no library section fits. Send one element, with everything inside it:

```html
<section class="py-16 px-6">
  <div class="mx-auto max-w-3xl">
    <h2 class="text-h2" data-gc-key="">What you'll make</h2>
    <p class="mt-4" data-gc-key="">Two loaves of sourdough to take home, and a jar of starter.</p>
  </div>
</section>
```

- Put an empty `data-gc-key` on each element that holds words, and write the words in the project's default language, the one `giantcontext:getContent` shows in place. The save gives each a name and translates it into the other languages.
- Text beside another element needs a `<span data-gc-key="">` of its own.
- Use the theme's color classes from the catalogue, such as `bg-base-200` and `text-primary`. Then the section follows the brand and dark mode.
- Give the page one `h1` and keep headings in order. Some library heroes print an `h2`, so check the markup. If the page would have no `h1`, write the opening section yourself, following the similar page.
- Size headings with `text-h1` to `text-h6`, and running text with `gc-prose`. They follow the brand.
- Give each image alt text, or an empty `alt` when it is decoration.
- Link to a page of this site as `{{ '<content id>' | link }}`. Print a file as `{{ '<file id>' | file }}`.

## Words and languages

Words in the project's default language are enough, for a library section, your own markup or a changed word. The save translates each language you leave out. To keep your own words in a language, send them in that language too. Read the translation that comes back, because it can keep an English capital or pick the wrong sense of a word.

Liquid prints inside words, so `{{ vars.phone }}` shows the site's phone number if the project has that variable. Check `vars` with `giantcontext:listCollectionItems` before you use one. Prefer a variable to a typed copy.

## Rules a save enforces

- Each text sits behind a key.
- The body holds only what goes in the page's main area. The header and footer come from the layout.
- No scripts, no inline event handlers and no style tags.
- No undefined variable, private file or private collection.
- No key without words in the default language. The other languages are translated on save.

## Change a section after it is in

`giantcontext:getContentOutline` lists the sections. `giantcontext:getContent` gives each element's `data-gc-id`.

- `giantcontext:updateElement` changes words or attributes.
- `giantcontext:moveElement` changes the order.
- `giantcontext:deleteElement` removes one. Check the id twice.
- `giantcontext:updateContent` with `html` replaces the whole document. Avoid it once the page has sections.
