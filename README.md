# BRC-222

BRC-222 is an open format for **bridges**. A bridge is a typed link between two pieces of content, each pinned to an exact passage, image region or moment, that says how one relates to the other: "this claim *is qualified by* that later note". Anyone can write one, and anyone can check it.

The schema is JSON-LD. It describes the two ends of a bridge, the relationship between them, an optional proof of why that relationship holds, and the attestations of people or agents who checked it. It also covers matches between knowledge graphs (`CrosswalkBridge`) and labels on a single item (`ContentLabel`). A bridge can be inscribed on Bitcoin, but does not need to be.

- **Home:** https://brc222.org
- **Spec:** https://brc222.org/spec/
- **Schema (JSON-LD context):** https://brc222.org/schema
- **Vocabulary:** https://brc222.org/vocabulary.json
- **New to bridges:** the [bridge learning pad](https://desirableproperties.org/pads/learn/bridges)
- **Building something that reads, writes or shows bridges:** the [developer briefing](docs/briefing-bridge-schema.md)

This repository holds the vocabulary, the schema and the brc222.org site.

## Relationship vocabulary

[`sites/www/vocabulary.json`](sites/www/vocabulary.json) is the single source of truth for bridge relationships. Each one is either:

- **an inverse pair**, such as `isSupportedBy` / `supports`. "A isSupportedBy B" and "B supports A" are the same bridge, seen from opposite ends. It is stored once, in the canonical form (the entry's `name`); or
- **symmetric**, such as `contradicts`, which reads the same from either end.

There is no direction field: the relationship's name and the order of the two ends already say it.

Relationships come in three families:

| Family | What it says | Examples |
|---|---|---|
| `meaning` | How one passage bears on the other | `isSupportedBy`, `isRefutedBy`, `contradicts` |
| `mechanics` | What one item does with the other | `cites`, `reactsTo`, `repliesTo` |
| `lineage` | Where an item came from | `clipsFrom`, `translates`, `updates` |

The [spec](https://brc222.org/spec/#relationships) lists and defines them all. The same file also lists the content labels.

### An example

A 2013 study's best-known number, and its authors' later note on what the number means:

```json
{
  "@context": "https://brc222.org/schema",
  "@type": "OrdinalBridge",
  "@id": "https://example.org/bridges/1",
  "from": {
    "@type": "WebPage",
    "@id": "https://www.oxfordmartin.ox.ac.uk/downloads/academic/future-of-employment.pdf",
    "content": {
      "@type": "TextQuoteSelector",
      "exact": "According to our estimates, about 47 percent of total US employment is at risk."
    }
  },
  "to": {
    "@type": "WebPage",
    "@id": "https://www.oxfordmartin.ox.ac.uk/blog/automation-and-the-future-of-work-understanding-the-numbers",
    "content": {
      "@type": "TextQuoteSelector",
      "exact": "Our study wasn’t even a prediction."
    }
  },
  "relationship": "isQualifiedBy",
  "explanation": "The estimate stands, but not as the forecast it is often taken for. It says which jobs technology could do, not how many will go or when."
}
```

Swap `from` and `to`, write `qualifies`, and it is the same bridge. A maker can add a [`proof`](https://brc222.org/spec/#proof) with the argument for the relationship; this example leaves it out.

## Proposing a relationship

Anyone can propose one, or a change to one.

- **To discuss an idea first**, [open an issue](https://github.com/Bridgit-DAO/brc222/issues/new). Give the name and its inverse, a one-sentence definition of each, two real passages it would connect, and why no existing relationship fits.
- **If you have the entry ready**, open a pull request into `staging` that follows the steps below.

### Adding a relationship

1. Add an entry to `sites/www/vocabulary.json`, using a similar one as a model:

   | Field | What goes in it |
   |---|---|
   | `name`, `inverse` | The canonical name and its inverse |
   | `family` | `meaning`, `mechanics` or `lineage` |
   | `label`, `inverseLabel` | How each reads in a sentence |
   | `definition`, `inverseDefinition` | One or two sentences each |
   | `iri`, `inverseIri` | A [CiTO](http://purl.org/spar/cito/) IRI when the meaning matches, otherwise `https://brc222.org/schema#<name>` |
   | `aliases`, `inverseAliases` | Other spellings accepted on input |
   | `proofTemplate` | `fields`: the argument a bridge maker fills in, each answerable from the two passages and their dates, or from a credit on the page. `verifierChecks`: what a verifier tests. `checkedBy`: what settles those tests, `words`, `comparison`, `credit` or `person`. An entry without them is refused |
   | `liveEnds` (optional) | `["target"]`, `["source"]` or both: the ends, in the canonical form, that may be a live region anchor. Leave it out when every region end must be a snapshot |
   | `pageCredit` (optional) | `true` when a credit on the page counts as proof. The proof template then needs a `credit` field |

   For a **symmetric** relationship, set `"symmetric": true` and leave out every `inverse…` field.

2. Bump `version` and `dateModified` at the top of the file.
3. Run `python3 tools/build-vocabulary.py`. It needs only Python 3, and refuses duplicate names, alias collisions, reused IRIs, and a relationship with no test or that does not say what settles it. It writes `schema.json`, `relationships.js`, the tables on the spec page and the table in the developer briefing, so don't edit those by hand.
4. Run `python3 tools/build-vocabulary.py --check`, commit the generated files with your entry, and open the pull request.

Content labels are the `labels` list in the same file, and the same script checks and publishes them.

Projects that use the vocabulary keep their own copy, so a new relationship works in them only after they sync. Maintainers run `bash scripts/sync-vocabulary.sh` in Bridge Registry and `node scripts/sync-bridge-vocabulary.mjs` in Canopi.

## How a change goes live

1. A pull request is merged into `staging`, and https://staging.brc222.org updates by itself within a few minutes.
2. A maintainer opens a release: a `release/<date>` branch at the staged commit, with a pull request into `main`. The owner merges it with "Create a merge commit".
3. Production deploys `main` by itself once staging has served the same files.

To see which version is live: `curl -s https://brc222.org/vocabulary.json | grep -m1 '"version"'`

`deploy-www.sh` and `deploy/scripts/` publish to a retired copy, not to the public site.

## What is where

```
sites/www/          the site: home page, vocabulary.json (source), schema.json (generated)
sites/www/spec/     the spec page
tools/              build-vocabulary.py and the schema template
docs/               developer briefing, site notes, history
deploy/             server configuration
```

Editing the site's pages? Read the [site notes](docs/site-notes.md) first.

## Licence

Everything in this repository, including the schema, the vocabulary and the scripts, is released under [CC0 1.0](LICENSE): use it for anything. The one exception is the fonts in `sites/www/fonts/`, which keep their own licences, beside them.

By opening a pull request, you agree to release your contribution under CC0 too.
