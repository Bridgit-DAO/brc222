# Site notes

For anyone editing the pages of brc222.org.

## Two pages, one address

The spec was the home page until December 2026. It is now at `/spec/`, and an old link into it (`https://brc222.org/#proof`) opens the same place there: the home page sends any `#` it does not have itself to `/spec/`. So a section on the home page must not reuse an `id` from the spec.

## The menu and footer

`sites/www/site.css` holds the fonts, colours, menu and footer that every page shares. `home.css` and `styles.css` (the spec) add only what their own page needs. After a CSS change, bump the `?v=` on the stylesheet links in both pages, so nobody gets an old copy with a new page.

The bridge pages (`/bridges`, `/styles`, `/bridge/`, `/registry`) come from [bridge-registry](https://github.com/Bridgit-DAO/bridge-registry), which has its own copy of the menu and footer in `src/templates/pages/`. Change both together.

The "Follow us at" links come from the estate's shared list, through `desirableproperties.org/estate/follow-row.js`. Change accounts there, not here.

## The example pairs on the home page

The six example pairs are in `sites/www/home.js` (`EX`). The first is also written into `index.html`, for a visit without JavaScript, so change both. Read each quote on its own page before you change it. The example in the README uses the first pair too.

## History

The site was first harvested from Hostinger AI Builder in September 2026. See [hostinger-harvest.md](hostinger-harvest.md).
