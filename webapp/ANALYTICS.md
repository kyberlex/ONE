# Traffic Counting on the Portal

The portal counts visits with [GoatCounter](https://www.goatcounter.com), an open-source counter that sets no cookies. The code is `analytics.js`, loaded before GoatCounter's `count.js` in `index.html`. Nothing else on the portal counts or tracks visitors.

## What is sent

`count.js` sends, for each count: the path or event name below, a title, the referrer, the page's query string, the screen width, and a flag if the browser looks like a bot. The request reaches GoatCounter like any web request, so it sees the address and browser string of the request; this repository holds none of that. No cookie is set, no identifier is stored in the browser, and no personal data is sent by `analytics.js`.

## Page views

The portal is one page (`index.html`) with sections reached by `#` links.

| Path in the stats | Counts |
| :--- | :--- |
| `/` | a visit to the portal (first load, no section in the link) |
| `/#constitution`, `/#books`, `/#synoptic`, `/#co-stewards`, `/#gateways`, `/#benchmark`, `/#roadmap`, `/#challenge`, `/#simulator-section` | a load or a move to that section through its `#` link |

The query string never becomes part of the path. A link such as `/?audit=x` or `/?lang=it` is counted as `/`. Before 2026-12-15 GoatCounter's default path (page path plus query string) was used, which is why a link with `?audit=` once appeared as its own page.

## Events

| Event name | Counts |
| :--- | :--- |
| `constitution/open` | the constitution section was shown on screen (by link or by scrolling), once per page load |
| `constitution/ch1` … `constitution/ch11` | a chapter was opened, by its tab or by expanding it in the list |
| `constitution/all` | the "All Chapters" tab was clicked |
| `constitution/epub/<lang>` | the constitution EPUB in that language was clicked (download) |
| `constitution/pdf/<lang>` | the constitution PDF was clicked (download) |
| `book/vol<N>/<lang>/epub` | the EPUB of volume N in that language was clicked (download), from its card or its briefing window |
| `book/vol<N>/<lang>/pdf` | the PDF of volume N in that language was clicked (download) |
| `book/vol<N>/briefing` | the video briefing of volume N was opened |

`<lang>` is the language of the file actually served, taken from its file name (for example `book/vol1/it/epub`).

## Campaigns and `?ref=`

Add `?ref=<source>` to a link shared in a given place, for example `https://one-commons.github.io/?ref=kery`. The visit is counted on its normal path (`/`), and `<source>` is reported as its referrer, so it appears under Referrers, not as a page. For a named campaign, add `?utm_campaign=<name>` as well; GoatCounter then lists it under Campaigns. Use short lowercase names and never anything that identifies a person.

## What is not measured

- Reading inside a downloaded EPUB or PDF: how far anyone reads, or whether they open the file at all. A click on a download link is the last thing the portal can see.
- Downloads started from a direct link to a file (for example from the Internet Archive or a link pasted elsewhere): files cannot run the counter.
- Reading an article of the constitution beyond opening its chapter.
- The novels have no online reader on the portal; only downloads are counted for them.
- Visitors whose browser blocks GoatCounter, or who opted out (below).
- The docs hub, simulator and game at kyberlex.github.io/ONE do not load this counter.

## Excluding your own visits

Open the portal once with `#toggle-goatcounter` at the end of the address (`https://one-commons.github.io/#toggle-goatcounter`). GoatCounter shows a message and stops counting in that browser; open the same address again to turn counting back on. This must be done once in each browser. In the GoatCounter dashboard, Settings → Tracking also offers a list of ignored addresses; that setting lives in the dashboard, never in this repository.
