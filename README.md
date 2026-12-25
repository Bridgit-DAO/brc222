# brc222.org

Static site and vocabulary for **BRC-222**, the open JSON-LD format for bridges (`OrdinalBridge`, `CrosswalkBridge`) and content labels (`ContentLabel`).

- The site: https://brc222.org (what a bridge is, for everyone)
- The spec: https://brc222.org/spec/
- New to bridges: the [bridge learning pad](https://desirableproperties.org/pads/learn/bridges)
- For developers who read, write or show bridges: [`docs/briefing-bridge-schema.md`](docs/briefing-bridge-schema.md)

Harvested from Hostinger AI Builder (Sep 2026). See `docs/hostinger-harvest.md`.

## Structure

```
sites/www/          # index.html, home.css, home.js (home page), relationships.js and schema.json (generated), vocabulary.json (source)
sites/www/spec/     # index.html (the spec; its tables are generated), styled by styles.css
tools/              # build-vocabulary.py, schema.template.json
deploy/scripts/     # deploy-www.sh, apply-nginx-and-tls.sh
deploy/nginx/       # HTTP bootstrap + HTTPS vhost
```

## Two pages, one address

The spec was the home page until December 2026. It is now at `/spec/`, and an old link into it (`https://brc222.org/#proof`) opens the same place there: the home page sends any `#` it does not have itself to `/spec/`. So a section on the home page must not reuse an `id` from the spec.

The six example pairs on the home page are in `sites/www/home.js` (`EX`). The first is also written into `index.html`, for a visit without JavaScript, so change both. Read each quote on its own page before you change it.

## How a change goes live

1. Open a pull request into `staging`. When it is merged, https://staging.brc222.org updates by itself within a few minutes.
2. Open a release: a `release/<date>` branch at the staged commit, with a pull request into `main`. The owner merges it with "Create a merge commit".
3. Production deploys `main` by itself once staging has served the same files. A commit made straight on `main` waits for the next release.

`deploy-www.sh` and `deploy/scripts/` publish to a retired copy, so they succeed without changing the public site. Operator notes are kept privately.

Check what is live: `curl -s https://brc222.org/vocabulary.json | grep -m1 '"version"'`

## Relationship vocabulary

`sites/www/vocabulary.json` (published at https://brc222.org/vocabulary.json) is the single source of truth for bridge relationships. It also lists the content labels. Each relationship is an **inverse pair** (`isSupportedBy` / `supports`) or symmetric (`contradicts`, `sameItemAs`); "A isSupportedBy B" and "B supports A" are the same bridge, stored once in the canonical form (the entry's `name`). There is no direction field.

`schema.json`, `relationships.js`, the tables on the spec page and the table in `docs/briefing-bridge-schema.md` are **generated** from it. Don't edit them by hand.

### Adding a relationship

1. Add an entry to `sites/www/vocabulary.json`: `name` (canonical), `family` (`meaning`: how one passage bears on the other; `mechanics`: what one item does with the other; `lineage`: where an item came from), `inverse`, `label`/`inverseLabel`, both definitions, both IRIs (use a [CiTO](http://purl.org/spar/cito/) IRI when the meaning matches, otherwise `https://brc222.org/schema#<name>`), `aliases` / `inverseAliases` for alternative spellings accepted on input, optionally `liveEnds` (`["target"]`, `["source"]` or both: the canonical-form ends that may be a live region anchor; leave it out when every region end must be a snapshot), optionally `"pageCredit": true` (a credit on the page counts as proof; the proof template then needs a `credit` field), and a `proofTemplate` (`fields`: the argument a bridge maker fills in, each answerable from the two passages and their dates, or from a credit on the page; `verifierChecks`: what a verifier tests). Bump `version` and `dateModified`.
   A relationship that reads the same from either end (like `contradicts`) is **symmetric**: give it `"symmetric": true` and only `name`, `family`, `label`, `definition`, `iri` and `aliases`. It is its own inverse and has no inverse fields.
2. `python3 tools/build-vocabulary.py` (it refuses duplicate names, alias collisions and reused IRIs). `--check` verifies the generated files are current.
   Content labels are the `labels` list in the same file (`name`, `label`, `definition`, `iri`, `followsCopies`, `basisTemplate`, optionally `kinds` and `mediaReview`); the same script checks and publishes them.
3. Commit, then follow "How a change goes live".
4. Pull the new file into the consumers, which vendor a copy and need no code change:
   - Bridge Registry: `bash scripts/sync-vocabulary.sh`
   - Canopi: `node scripts/sync-bridge-vocabulary.mjs`

Test a relationship before committing it by adding the entry to a scratch copy of the repo.
