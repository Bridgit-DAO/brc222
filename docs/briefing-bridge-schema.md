# Briefing: the BRC-222 bridge schema

For any project that needs to **read, write, display or reason about bridges**. Self-contained; written 2026-10-07, last updated 2027-01-01 for vocabulary **2.4.2**. The authoritative sources are linked at the end. If this document and those disagree, they win.

## 1. What a bridge is

A **bridge** is a typed, verifiable relationship between two pieces of content, each pinned to an exact passage, image region or moment (a *context anchor*). "This sentence is refuted by that investigation." It is the unit of the Overweb's Bridge Registry and of Canopi's bridge flow.

**BRC-222** is the public format: JSON-LD, released CC0, at https://brc222.org. Inscribing a bridge on Bitcoin is optional; a bridge is fully useful without it. Verification (by agents plus enrolled, compensated human verifiers, no fees or stakes) covers **both anchors and the relationship**, and is recorded as signed attestations inside the bridge (`validation`).

**A bridge never grants permission** (2.4.2). It records how two things relate; it does not authorize anyone, or any agent, to use, change, share or act on either end, and "verified" does not mean that anything is allowed. The full rule: https://brc222.org/spec/#no-permission.

There are two kinds:

- **Content bridge** (`OrdinalBridge`): passage to passage, with a relationship. Almost everything is this.
- **Crosswalk bridge** (`CrosswalkBridge`): a node in one knowledge graph to the matching node in another (a Wikidata item and its library-authority record). Different shape; see section 6. The registry does not store these yet.

## 2. The shape of a content bridge

```json
{
  "@context": "https://brc222.org/schema",
  "@type": "OrdinalBridge",
  "@id": "bitcoin:inscription:<id>",
  "from": {
    "@type": "WebPage",
    "@id": "https://example.org/post",
    "content": { "@type": "TextQuoteSelector", "exact": "the quoted words", "prefix": "text before ", "suffix": " text after" }
  },
  "to": { "@type": "WebPage", "@id": "https://example.org/report" },
  "relationship": "isSupportedBy",
  "explanation": "Optional, human-readable.",
  "validation": [ { "@type": "ValidationEntry", "validator": "https://v.example/profile.json", "timestamp": "2026-10-07T00:00:00Z", "signature": "..." } ]
}
```

- `from` is the **claim** (or the thing being described); `to` is the related material. `@type` of an end may be `WebPage`, `Video`, `Image`, `Audio`, `DigitalArtifact`, `Inscription`, `Sat` or `Claim`.
- **Part of a video or recording (2.4.0):** normally the whole video (no `content`) or a segment. For a segment, `content` is `{ "@type": "FragmentSelector", "conformsTo": "http://www.w3.org/TR/media-frags/", "value": "t=754,790", "refinedBy": { "@type": "TextQuoteSelector", "exact": "words said there" } }`, and the end's `@id` is the video's address with no time in it. One exact moment is `"value": "t=754.5", "moment": true`: the media fragment standard has no single instant (`t=754,754` is an error and `t=754` runs to the end), so never write `t=start` without `moment`, and always give a segment its end. Identity is the video plus start and end, the same three things the registry's and Canopi's `video` anchors (`videoId`, `timestampRange`) already hash; a moment has no end, which is how those anchors store a start on its own.
- `@id` of the bridge is the inscription if there is one, otherwise any stable IRI.
- `inscriptionId` (2.2.0, optional): the inscription `<txid>i<n>` that holds the bridge. The inscription body is the bridge's JSON-LD (`application/ld+json`, one `OrdinalBridge` or a `@graph`), without its own `@id`; it is that bridge when it has the same two ends (URL + selector) and the same canonical relationship. Registries show a claimed inscription as **asserted** until they have **proven** it from chain data; only a proven one becomes `@id`. See https://brc222.org/spec/#inscribed.
- **There is no `direction` field.** Version 2.0.0 removed it. If you find code that sends or expects one, it predates 2.0.0.

### Proof of relationship (2.2.0)

A bridge may carry an optional `proof`, supplied by its maker, that shows why the relationship holds. It has three parts: an **anchor proof** for each end (`exactSha256` of the quote, `retrievedAt`, and a `snapshot`, Wayback Machine first and the Overweb's snapshot service as fallback); a **relationship argument** that fills in the relationship's `proofTemplate` from `vocabulary.json` (every field answerable from the two passages and their dates alone, named by role so it survives the canonical swap); and a **BIP-322 signature** by the maker's Bitcoin address over the RFC 8785 canonical JSON of the bridge minus `@id`, `validation` and `proof.signature`. Verifiers check the hashes, then test each field with the template's `verifierChecks`; a pass becomes a `validation` entry, a failure a dispute naming the field. Full shape: https://brc222.org/spec/#proof. Canopi and the registry should store `proof` as given and return it in the JSON-LD form.

## 3. Relationships: inverse pairs

Every relationship is an **inverse pair**, or is **symmetric** (its own inverse, because it reads the same from either end: `contradicts` and `sameItemAs`). **"A R B" and "B inverse(R) A" are the same bridge**, written from opposite ends, so a bridge can be constructed from either end. It is stored **once**, in the **canonical form** (the first column), with the claim as `from`. A symmetric relationship needs no swap: "A contradicts B" is "B contradicts A".

<!-- vocabulary:briefing-table:start -->
| Canonical | Family | Inverse | Canonical form means | Maps to |
|---|---|---|---|---|
| `cites` | mechanics | `isCitedBy` | The source quotes or references the target. | CiTO |
| `isSupportedBy` | meaning | `supports` | The target gives evidence or argument in favour of the source, which is typically a claim. The target need not be independent of it. | CiTO |
| `isCorroboratedBy` | meaning | `corroborates` | The target independently confirms the source: a separate account, dataset or investigation reaching the same result. | BRC-222 |
| `isConfirmedBy` | meaning | `confirms` | The target settles the source as true: a primary record, a replication or a decisive check. It is conclusive, which supports and corroborates are not. | CiTO |
| `contradicts` | meaning | *(symmetric)* | The source and the target are in tension, or inconsistent with each other. It does not say which of the two is right. It reads the same from either end. | BRC-222 |
| `isRefutedBy` | meaning | `refutes` | The target shows the source to be false, with evidence. | CiTO |
| `isQualifiedBy` | meaning | `qualifies` | The target limits, conditions or distinguishes the source: it holds, but not as broadly or as simply as stated. | CiTO |
| `extends` | meaning | `isExtendedBy` | The source builds on the target, taking its idea, method or finding further. | CiTO |
| `isMemberOf` | mechanics | `hasMember` | The source belongs to the collection, series, set or group the target describes. | BRC-222 |
| `reactsTo` | mechanics | `hasReactionFrom` | The source plays, shows or quotes the target and responds to it. It does not say whether the source agrees. | BRC-222 |
| `repliesTo` | mechanics | `hasReplyFrom` | The source answers the target: it speaks to the target's maker, or answers what the target asked or said about the source's maker. | CiTO |
| `clipsFrom` | lineage | `isClippedBy` | The source shows a piece of the target as itself: footage, sound, an image or text copied from it, cut or uncut. | CiTO |
| `samples` | lineage | `isSampledBy` | The source builds a slice of the target's own recording into a new recording. | BRC-222 |
| `usesAudioFrom` | lineage | `audioUsedBy` | The source plays the target's sound, such as a song, a voice or a track, under or with content of its own. | BRC-222 |
| `remixes` | lineage | `isRemixedBy` | The source is a new version of the target as a whole, made from the target's own sound, picture or text. | BRC-222 |
| `alters` | lineage | `isAlteredBy` | The source takes the target and changes what it shows, or what someone says or does in it. It does not say why, or whether viewers were told. | BRC-222 |
| `recreates` | lineage | `isRecreatedBy` | The source makes the target again: it copies the work, but not the recording or file itself. | BRC-222 |
| `continues` | lineage | `isContinuedBy` | The source is the next part of the target: it picks up where the target stopped. | BRC-222 |
| `translates` | lineage | `isTranslatedBy` | The source gives the same words as the target in another language or form: a dub, subtitles, a transcript. | BRC-222 |
| `summarizes` | lineage | `isSummarizedBy` | The source retells the target in shorter form, in its own words. | BRC-222 |
| `updates` | lineage | `isUpdatedBy` | The source is a newer version of the target, meant to take its place. | BRC-222 |
| `reuploads` | lineage | `isReuploadedBy` | The source is a later copy of the whole target, posted by someone else, even with a new title or thumbnail. It does not say whether they had permission. | BRC-222 |
| `sameItemAs` | lineage | *(symmetric)* | The source and the target are the same item in two places, such as a joint post on two channels or one episode on two services. It does not say which came first. It reads the same from either end. | BRC-222 |
<!-- vocabulary:briefing-table:end -->

Read each as "`from` *relationship* `to`". Full definitions for both forms: https://brc222.org/spec/#relationships.

**Why these and not others.** A relationship is in the list only if a verifier can judge it **from the two anchored passages and their dates alone**, or, for the five marked `pageCredit`, from a credit on the page. The set escalates on two axes. Positive: `supports` gives evidence for; `corroborates` adds that the evidence is *independent*; `confirms` adds that it is *conclusive* (a primary record, a replication, a decisive check). Negative: `contradicts` says two passages conflict without saying who is right; `refutes` says one is false, with evidence. Independence and conclusiveness are different things: one primary record can confirm without being independent corroboration, and two blogs can corroborate each other without confirming anything. `qualifies` says the target holds, but not as broadly as stated.

**Three families (2.4.0).** `meaning` relationships say how one passage bears on the truth, scope or idea of the other. `mechanics` relationships (`cites`, `isMemberOf`, `reactsTo`, `repliesTo`) say what one item does with the other, whatever it thinks of it. `lineage` relationships (`clipsFrom` and eleven more) say where an item came from: it was made from the other, or is a copy or version of it. Families divide the relationships between passages; a crosswalk bridge (section 6) is a different kind of bridge and has none. A bridge carries one relationship, so a reaction that also takes a position is two bridges, one for each, each anchored where it holds and verified apart. Never replace one with the other: "reacts to" and "contradicts" can both be true. Between the same two ends use the most specific mechanics relationship that holds: `repliesTo`, else `reactsTo`, else `cites`; lineage bridges stand beside them.

`reactsTo` passes the test that `amplifies` failed: that B plays A and responds to it can be seen in the two passages. How far A spread still cannot, so it is counted from bridges, never claimed in one.

**Lineage: which one.** Copied whole and unchanged: `reuploads` (posted later by someone else, even with a new title or thumbnail), or `sameItemAs` (one item in two places, or the dates do not settle it). A piece shown as itself: `clipsFrom` (cuts allowed, named in `changes`). Same item with something replaced, added or reordered: `alters` (needs an original; a fake made from nothing is `isRefutedBy` the evidence). New work from its material: `samples` (a slice in a new recording), `usesAudioFrom` (its sound under other content), `remixes` (a new version of the whole). Made again without the recording: `recreates`. Same content another way: `translates`, `summarizes`. Came next: `continues`, `updates`. None of them says whether it was allowed or honest.

**A credit on the page counts as proof (2.4.0).** Entries with `"pageCredit": true` (`samples`, `usesAudioFrom`, `remixes`, `alters`, `recreates`) often cannot be judged from words. A credit by the maker or the platform, on the page of the item that did the using, that names or links to the item used is proof of the use. It goes in the `credit` proof field. With no credit (`'none'`), a person must look or listen, so an AI judge that reads only captions must not attest. A credit never shows permission, and for `alters` it shows only which item is the original.

**Considered for 2.4.0 and left out.** Reviews: `reactsTo` plus a meaning bridge says it. Collaborates with: a joint video on two channels is `sameItemAs`, and who made it belongs to the item. Uses the same sound: both have `usesAudioFrom` to one track, so it is found by following them. Trailer for: `clipsFrom`, or `isMemberOf` its campaign. Same event: it holds between too many things. Parodies, inspired by, copied from, impersonates: they claim an intent that the passages cannot show; use `recreates`, `alters` or `reactsTo` for what can be seen.

**Retired, and why.** Do not add these back, and reject them on input:

- `amplifies`: reach and repetition depend on audience size and the author's process, neither of which is in the passages. Spread is shown by *counting* `isCitedBy` and `hasReactionFrom` bridges on a source.
- `contextualizes`: "background needed to understand" is subjective and became a catch-all. `qualifies` is sharper.
- `timeline`, `related`, `relates to`: they named no specific relationship. `related` holds between any two things, so it cannot be verified.
- `isContradictedBy` / "contradicted by": contradiction is mutual, so `contradicts` is symmetric and has no passive form. There is no alias for the old passive spelling.

### The one algorithm every consumer needs

Normalise the input (lower-case, keep only letters and digits), look it up among every `name`, `inverse` and alias in the vocabulary, and get back the canonical name plus whether it was the inverse. If it was, **swap `from` and `to`** (URL, anchor, content type, hash) before storing or comparing. A symmetric relationship (`contradicts`, `sameItemAs`) is its own inverse and never reports a swap.

```python
import re
def norm(s): return re.sub(r"[^a-z0-9]", "", (s or "").lower())
# lookup: norm(key) -> (canonical_name, swapped), built from each entry's name, inverse (absent when symmetric), aliases, inverseAliases
name, swapped = lookup[norm(raw)]        # KeyError / None => reject with 400
if swapped: src, dst = dst, src
```

```js
const norm = (s) => String(s ?? '').toLowerCase().replace(/[^a-z0-9]/g, '');
const hit = lookup.get(norm(raw));      // { name, swapped } or undefined => reject
if (hit?.swapped) [src, dst] = [dst, src];
```

Matching ignores case and punctuation, so `is-supported-by`, `Is Supported By` and `isSupportedBy` are the same. Aliases (for example the old Canopi label "supported by") are accepted on input only and never output. The old "contradicted by" is not an alias: `contradicts` is symmetric and has no passive form.

## 4. The vocabulary is data: do not hardcode names

`https://brc222.org/vocabulary.json` is the **single source of truth**. The schema (`/schema`) and the table on the page are generated from it. Each entry holds: `name`, `family`, `inverse`, `label`, `inverseLabel`, both definitions, both IRIs, `aliases` / `inverseAliases`, and `"pageCredit": true` where a credit on the page counts as proof. A symmetric entry has `"symmetric": true` and only `name`, `family`, `label`, `definition`, `iri` and `aliases`; it has no inverse fields.

- **Vendor a copy** and drive validation, UI, error messages and filters from it. The Bridge Registry and Canopi both do. Nothing in their code names a relationship, so adding one is a new JSON entry.
- Each vendored copy needs a `--check` that fails when it falls behind the published file.
- **To add a relationship:** add one entry to `sites/www/vocabulary.json` in the `brc222` repo, bump `version` and `dateModified`, run `python3 tools/build-vocabulary.py` (it refuses duplicate names, alias collisions and reused IRIs), release it, then sync each consumer. Details in that repo's README.
- A relationship must pass the test in section 3 before it goes in.

## 5. RDF

BRC-222 is JSON-LD, so a bridge expands to RDF. `relationship` is typed `@vocab`, so its value is an **IRI**, not a string: `isSupportedBy` becomes `http://purl.org/spar/cito/isSupportedBy`. CiTO (the Citation Typing Ontology) IRIs are used wherever the meaning matches; `corroborates`, `contradicts`, `isMemberOf`, `reactsTo` and every lineage relationship except `clipsFrom` (and their inverses) use `https://brc222.org/schema#<name>`. Crosswalk `match` values expand to SKOS IRIs.

Caveat: `TextQuoteSelector` is in the BRC-222 namespace (`https://brc222.org/schema#TextQuoteSelector`), **not** the W3C Web Annotation one (`http://www.w3.org/ns/oa#TextQuoteSelector`). Same shape, different IRI, so RDF tools will not treat them as the same thing.

Fetching the context from Python: brc222.org (behind Cloudflare) returns 403 to the bare `Python-urllib` user agent. `requests`, `rdflib`, Java, Go and Node are fine.

## 6. Crosswalk bridges

Link entities, not passages. Ends are `KnowledgeGraphNode` (`@id`, `graph`, optional `identifier`, `label`). The link is a **required** `match`, read "`from` *match* `to`": `exactMatch`, `closeMatch`, `broadMatch` (`to` is broader), `narrowMatch` (`to` is narrower), `relatedMatch`. These are the SKOS mapping properties, in the SKOS direction (2.3.1 corrected this; earlier text had broad and narrow reversed). There is no default and no `direction`: swap the ends and a `broadMatch` becomes a `narrowMatch`; exact, close and related read the same either way.

### Content labels: one end, not a bridge (2.4.0)

`ContentLabel` is a signed claim about one item: `about` (one bridge end), `labelType` (`appearsFake`, `verifiedAuthentic`, `satire`, `madeWithAI` or `withdrawnByMaker`), `fakeKind` with `appearsFake` (`deepfake`, `shallowFake`, `wrongStory`, `methodUnknown`), `explanation`, `basis`, `labeler`, `timestamp`, `signature`, and `responses` that back or dispute it. The list is `labels` in `vocabulary.json`. No registry stores labels yet.

- The label is what people dispute. `alters` records only that one item is a changed copy of another. Evidence is an ordinary bridge from the label (`isSupportedBy`, `isRefutedBy`).
- Never show an unbacked label on the item, never decide by vote count or by a detection tool, and word a fake as "appears to be".
- `verifiedAuthentic` means an unaltered file and a named person who vouches for its source. It does not mean true or unstaged. A camera signature is one way to check the file. A missing one means nothing.
- `satire` and `wrongStory` are about how one post presents itself, so they do not follow a copy.
- `madeWithAI` says how an item was made, never that it misleads. `withdrawnByMaker` needs the maker's own statement; a deleted item is not enough.
- Never make sexual fakes searchable, and never inscribe a label.

## 7. Where bridges live and how to use them

| What | Where |
|---|---|
| Spec page and definitions | https://brc222.org/spec/ |
| JSON-LD context | https://brc222.org/schema (also `/schema.json`) |
| Vocabulary (source of truth) | https://brc222.org/vocabulary.json |
| Bridge Registry (open, public API; writes need a token) | https://registry.brc222.org/api/v1/ (canonical since 15 Nov 2026; registry.theoverweb.org serves the same database during the transition, then becomes the Overweb verified registry) |
| Canopi (where people make bridges) | `POST /v1/bridges` at https://api.canopi.live, signed-in users only |
| Canopi public feed (bridge posts) | `GET https://api.canopi.live/api/meta/feed?tag_type=bridge` |

**Duplicates are endorsements.** A bridge is its two ends plus its canonical relationship, so "A `isSupportedBy` B" and "B `supports` A" are one bridge, and so are "A `contradicts` B" and "B `contradicts` A". The first submission is the bridge; every later one is recorded as an **endorsement** with its own author, time and explanation. `endorsements` is the number of **distinct people** behind a bridge (one person submitting twice counts once). An end is identified by its anchor identity hash; an anchor without one falls back to a hash of its URL and anchor, so two passages on one page are never merged. Endorsements are registry data and are **not part of the JSON-LD bridge**.

**Reading.** Registry: `GET /api/v1/bridges` (each bridge carries `endorsements`; filters `relationship` (either form), `status`, `source_hash`, `target_hash`, `limit`, `offset`), `GET /api/v1/bridges/<id>` (adds `endorsers`, every submission, originator first), `?format=jsonld` for the BRC-222 form, `GET /api/v1/bridges/export` for NDJSON bulk export (`?since=<ISO>`). The public address is **read-only**: writes are refused at nginx because the registry's `POST` has no authentication yet. A filter or write with an unknown relationship returns 400 listing every accepted name.

**Writing.** Go through Canopi. (The registry's own `POST` returns **201** for a new bridge and **200** with `duplicate: true` when it was an endorsement.) Send any accepted form of the relationship; it is stored canonically with the ends swapped if needed. A request that carries `direction` is rejected, with any value. In Canopi's bridge panel a person says what they mean in either of two ways: pick the **inverse form** of the relationship (the picker shows each pair side by side), or **swap** the two anchors (a Swap control, shown once both are chosen; the panel reads "Source *relationship* Target" so the statement is plain before submitting). Both end up as the same stored bridge. The registry fills itself from Canopi's public feed (incremental sync every 15 minutes, plus an hourly reconcile that adds missing and removes no-longer-public bridges). Only bridges Canopi already shows publicly are synced.

**Displaying.** Show a bridge **in the voice of the page it appears on**: "supported by B" on the claim, "supports A" on the evidence; use `label` / `inverseLabel`; a symmetric relationship shows the same label on both. Do not show raw identifiers. To show how far a claim spread, count `isCitedBy` bridges on its source.

## 8. Status (2026-12-24) and known gaps

- **What the published site has:** check `version` in https://brc222.org/vocabulary.json. 2.4.0 adds the mechanics and lineage relationships, times in video and audio, and content labels.
- **Consumers lag the spec.** The Bridge Registry, the Overweb registry and Canopi each vendor a copy of the vocabulary, so a new relationship works there only after that copy is synced. Send a new name to a consumer that has not synced and it is refused.
- **Times in the registry's JSON-LD:** until the registry supports 2.4.0, its `?format=jsonld` output leaves out the time of a video end.
- **Content labels** are specified here. No registry stores them yet, and who reviews a disputed label is not decided.
- **Judging a mechanics or lineage bridge:** an AI judge that reads only captions cannot see a silent reaction or hear a sample. Use a credit on the page where `pageCredit` is true, or a person. Since 2.4.1, `proofTemplate.checkedBy` says what settles each relationship: `words`, `comparison`, `credit` or `person`.
- **Deduplication is live.** The same bridge submitted again, from either end, is an **endorsement** of the first, not a second bridge (section 7). Endorsement counts are not used for ranking or verification.
- **Crosswalk bridges** are specified. Check the registry's own docs for what it stores.

## 9. Do and don't

- **Do** vendor `vocabulary.json` and resolve through it; **do** swap the ends for inverse forms; **do** treat unknown names as errors.
- **Don't** hardcode relationship names, invent new ones outside the vocabulary, or reintroduce `direction`, `amplifies`, `contextualizes`, `isContradictedBy`, `timeline` or `related`.
- **Don't** tolerate `direction` for "older clients". There are none worth keeping, and silently ignoring `to-from` would invert a bridge's meaning.
- **Don't** treat a bridge as proof. It is a *claim* that one passage relates to another; it is verified only when it carries attestations.
- **Don't** treat a bridge, a label or an attestation as authorization. Permission comes from whoever has the right to give it. A bridge may point to evidence of it, such as a license or a vote: check that at its source.
- **Don't** state a fake as a fact about a person. A label says "appears to be", with a name and reasons.
- **Don't** put personal data in a bridge or inscribe one without the author's consent: inscription is public and permanent.

## 10. Links

- Spec and definitions: https://brc222.org
- Vocabulary: https://brc222.org/vocabulary.json
- Repos: `Bridgit-DAO/brc222` (spec and generator), `Bridgit-DAO/bridge-registry` (registry), `Bridgit-DAO/canopi` (bridge creation)
- CiTO: http://purl.org/spar/cito/ · SKOS mapping properties: https://www.w3.org/TR/skos-reference/#mapping
- Changelog: https://brc222.org/spec/#changelog
