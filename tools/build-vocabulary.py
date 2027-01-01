#!/usr/bin/env python3
"""
Generate the parts of brc222.org that come from the relationship vocabulary.

    python3 tools/build-vocabulary.py          # write schema.json, the spec page tables and the home page list
    python3 tools/build-vocabulary.py --check  # exit 1 if any file is out of date

Source of truth: sites/www/vocabulary.json. To add a relationship, add an entry
there (name, inverse, definitions, labels, IRIs; or "symmetric": true with only
name, label, definition and IRI, for a relationship that reads the same from
either end), its family ("meaning", "mechanics" or "lineage"), optional liveEnds (the ends that
may be a live region anchor), optional pageCredit (true when a credit on the page
counts as proof; the proofTemplate then has a "credit" field) and
its proofTemplate (the argument fields a bridger fills in, the
checks a verifier runs, and checkedBy: what settles those checks; an entry with
no checks, or that does not say what settles them, is refused), and bump "version" and "dateModified", then run this
script. Nothing else on this site needs editing.

Content labels are under "labels" (name, label, definition, IRI, followsCopies,
optional mediaReview and kinds, and a basisTemplate).

Written to:
  sites/www/schema.json   tools/schema.template.json + one JSON-LD term per name
  sites/www/relationships.js   the relationship list the home page shows (labels and definitions, by family)
  sites/www/index.html    the number of relationships, in each <span data-rel-count>
  sites/www/spec/index.html    between <!-- vocabulary:table:start --> and ...:end -->,
                          between <!-- vocabulary:proof-table:start --> and ...:end -->,
                          and between <!-- vocabulary:label-table:start --> and ...:end -->
  docs/briefing-bridge-schema.md   between <!-- vocabulary:briefing-table:start --> and ...:end -->
"""

import html
import json
import re
import sys
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOCAB = ROOT / "sites/www/vocabulary.json"
TEMPLATE = ROOT / "tools/schema.template.json"
SCHEMA = ROOT / "sites/www/schema.json"
PAGE = ROOT / "sites/www/spec/index.html"
HOME = ROOT / "sites/www/index.html"
HOME_RELS = ROOT / "sites/www/relationships.js"
BRIEFING = ROOT / "docs/briefing-bridge-schema.md"

START, END = "<!-- vocabulary:table:start -->", "<!-- vocabulary:table:end -->"
P_START, P_END = "<!-- vocabulary:proof-table:start -->", "<!-- vocabulary:proof-table:end -->"
B_START, B_END = "<!-- vocabulary:briefing-table:start -->", "<!-- vocabulary:briefing-table:end -->"
L_START, L_END = "<!-- vocabulary:label-table:start -->", "<!-- vocabulary:label-table:end -->"
PAIR_FIELDS = ("name", "label", "definition", "inverse", "inverseLabel", "inverseDefinition", "iri", "inverseIri")
SYMMETRIC_FIELDS = ("name", "label", "definition", "iri")
FAMILIES = ("meaning", "mechanics", "lineage")
# proofTemplate.checkedBy: what settles a relationship's checks, as the spec page says it
CHECKED_BY = {
    "words": "Reading both passages, with who made each and when",
    "comparison": "Comparing the two items; a person where only picture or sound can settle it",
    "credit": "A credit on the page; with none, a person",
    "person": "Always a person",
}
INVERSE_FIELDS = ("inverse", "inverseLabel", "inverseDefinition", "inverseIri", "inverseAliases")


def norm(s: str) -> str:
    """Matching key: lower case, letters and digits only."""
    return re.sub(r"[^a-z0-9]", "", s.lower())


def check_text_map(where: str, m) -> None:
    if not isinstance(m, dict) or not m:
        raise SystemExit(f"vocabulary: {where} must be a non-empty object of field: description")
    for k, v in m.items():
        if not re.fullmatch(r"[a-z][A-Za-z0-9]*", k) or not isinstance(v, str) or not v.strip():
            raise SystemExit(f"vocabulary: {where} field {k!r} needs a camelCase name and a description")


def load_vocabulary() -> dict:
    vocab = json.loads(VOCAB.read_text(), object_pairs_hook=OrderedDict)
    common = vocab.get("proofCommonFields")
    check_text_map("proofCommonFields", common)
    seen: dict[str, str] = {}
    iris: dict[str, str] = {}
    for rel in vocab["relationships"]:
        symmetric = rel.get("symmetric") is True
        for f in (SYMMETRIC_FIELDS if symmetric else PAIR_FIELDS):
            if not isinstance(rel.get(f), str) or not rel[f].strip():
                raise SystemExit(f"vocabulary: {rel.get('name', '?')!r} is missing {f!r}")
        if rel.get("family") not in FAMILIES:
            raise SystemExit(f"vocabulary: {rel['name']!r} needs a family, one of {', '.join(FAMILIES)}")
        for f in ("aliases",) if symmetric else ("aliases", "inverseAliases"):
            if not isinstance(rel.get(f), list):
                raise SystemExit(f"vocabulary: {rel['name']!r} needs a list {f!r}")
        if symmetric:
            extra = [f for f in INVERSE_FIELDS if f in rel]
            if extra:
                raise SystemExit(f"vocabulary: {rel['name']!r} is symmetric, so it is its own inverse; remove {extra}")
        elif norm(rel["name"]) == norm(rel["inverse"]):
            raise SystemExit(f"vocabulary: {rel['name']!r} and its inverse match; mark it symmetric instead")
        keys = [rel["name"], *rel["aliases"]] if symmetric else [rel["name"], rel["inverse"], *rel["aliases"], *rel["inverseAliases"]]
        for key in keys:
            if norm(key) in seen:
                raise SystemExit(f"vocabulary: {key!r} (in {rel['name']!r}) collides with {seen[norm(key)]}")
            seen[norm(key)] = f"{key!r} (in {rel['name']!r})"
        proof = rel.get("proofTemplate")
        if not isinstance(proof, dict):
            raise SystemExit(f"vocabulary: {rel['name']!r} needs a proofTemplate (fields, verifierChecks)")
        check_text_map(f"{rel['name']!r} proofTemplate", proof.get("fields"))
        clash = set(proof["fields"]) & set(common)
        if clash:
            raise SystemExit(f"vocabulary: {rel['name']!r} proofTemplate repeats common fields {sorted(clash)}")
        checks = proof.get("verifierChecks")
        if not isinstance(checks, list) or not checks or not all(isinstance(c, str) and c.strip() for c in checks):
            raise SystemExit(f"vocabulary: {rel['name']!r} proofTemplate needs a non-empty list 'verifierChecks'")
        how = proof.get("checkedBy")
        if how not in CHECKED_BY:
            raise SystemExit(f"vocabulary: {rel['name']!r} proofTemplate needs checkedBy, one of {', '.join(CHECKED_BY)}")
        if "pageCredit" in rel and rel["pageCredit"] is not True:
            raise SystemExit(f"vocabulary: {rel['name']!r} pageCredit is true or left out")
        if ("pageCredit" in rel) != ("credit" in proof["fields"]):
            raise SystemExit(f"vocabulary: {rel['name']!r} needs both pageCredit and a proofTemplate field 'credit', or neither")
        if how == "credit" and "pageCredit" not in rel:
            raise SystemExit(f"vocabulary: {rel['name']!r} is checked by a credit, so it needs pageCredit")
        if "pageCredit" in rel and how not in ("credit", "person"):
            raise SystemExit(f"vocabulary: {rel['name']!r} has pageCredit, so checkedBy is 'credit' or 'person'")
        live = rel.get("liveEnds", [])
        if (not isinstance(live, list) or len(set(live)) != len(live)
                or not set(live) <= {"source", "target"} or ("liveEnds" in rel and not live)):
            raise SystemExit(f"vocabulary: {rel['name']!r} liveEnds must be a non-empty list of 'source' and/or 'target'")
        for iri in (rel["iri"],) if symmetric else (rel["iri"], rel["inverseIri"]):
            if iri in iris:
                raise SystemExit(f"vocabulary: IRI {iri} used by {iris[iri]!r} and {rel['name']!r}")
            iris[iri] = rel["name"]
    for lab in vocab["labels"]:
        if lab["name"] in (k["name"] for k in lab.get("kinds", [])):
            raise SystemExit(f"vocabulary: label {lab['name']!r} has a kind with its own name")
        if not isinstance(lab.get("followsCopies"), bool):
            raise SystemExit(f"vocabulary: label {lab['name']!r} needs followsCopies, true or false")
        basis = lab.get("basisTemplate") or {}
        check_text_map(f"label {lab['name']!r} basisTemplate", basis.get("fields"))
        checks = basis.get("verifierChecks")
        if not isinstance(checks, list) or not checks or not all(isinstance(c, str) and c.strip() for c in checks):
            raise SystemExit(f"vocabulary: label {lab['name']!r} basisTemplate needs a non-empty list 'verifierChecks'")
        for item in (lab, *lab.get("kinds", [])):
            for f in SYMMETRIC_FIELDS:
                if not isinstance(item.get(f), str) or not item[f].strip():
                    raise SystemExit(f"vocabulary: label {item.get('name', '?')!r} is missing {f!r}")
            if norm(item["name"]) in seen or item["iri"] in iris:
                raise SystemExit(f"vocabulary: label {item['name']!r} reuses a name or IRI")
            seen[norm(item["name"])] = f"label {item['name']!r}"
            iris[item["iri"]] = item["name"]
    return vocab


def build_schema(vocab: dict) -> str:
    schema = json.loads(TEMPLATE.read_text(), object_pairs_hook=OrderedDict)
    ctx = OrderedDict()
    for key, value in schema["@context"].items():
        ctx[key] = value
        if key == "explanation":
            ctx["relationship"] = OrderedDict([("@id", vocab["namespace"] + "relationship"), ("@type", "@vocab")])
            for rel in vocab["relationships"]:
                ctx[rel["name"]] = rel["iri"]
                if rel.get("symmetric") is not True:
                    ctx[rel["inverse"]] = rel["inverseIri"]
    for key in ctx:
        if key != "relationship" and list(ctx).count(key) != 1:
            raise SystemExit(f"schema: duplicate term {key!r}")
    for lab in vocab["labels"]:
        for item in (lab, *lab.get("kinds", [])):
            if item["name"] in ctx:
                raise SystemExit(f"schema: label {item['name']!r} is already a term")
            ctx[item["name"]] = item["iri"]
    schema["@context"] = ctx
    schema["version"] = vocab["version"]
    schema["dateModified"] = vocab["dateModified"]
    return json.dumps(schema, indent=2, ensure_ascii=False) + "\n"


def build_table(vocab: dict) -> str:
    esc = html.escape
    rows = []
    for rel in vocab["relationships"]:
        if rel.get("symmetric") is True:
            tail = '<td colspan="2"><em>Symmetric: its own inverse, the same from either end.</em></td>'
        else:
            tail = f"<td><code>{esc(rel['inverse'])}</code></td><td>{esc(rel['inverseDefinition'])}</td>"
        live = ", ".join(f"<code>{'from' if e == 'source' else 'to'}</code>" for e in rel.get("liveEnds", [])) or "Snapshot only"
        rows.append(f"      <tr><td><code>{esc(rel['name'])}</code></td><td>{esc(rel['family'].capitalize())}</td><td>{esc(rel['definition'])}</td>{tail}<td>{live}</td></tr>")
    return (
        f"{START}\n  <div class=\"table-wrap\">\n  <table>\n"
        "    <thead><tr><th>Canonical</th><th>Family</th><th>Definition</th><th>Inverse</th><th>Definition of the inverse</th><th>Live end</th></tr></thead>\n"
        "    <tbody>\n" + "\n".join(rows) + "\n    </tbody>\n  </table>\n  </div>\n  " + END
    )


def build_proof_table(vocab: dict) -> str:
    esc = html.escape
    common = ", ".join(f"<code>{esc(k)}</code>" for k in vocab["proofCommonFields"])
    rows = []
    for rel in vocab["relationships"]:
        t = rel["proofTemplate"]
        name = f"<code>{esc(rel['name'])}</code>"
        if rel.get("pageCredit") is True:
            name += '<br><a href="#credit">Credit counts</a>'
        fields = "<br>".join(f"<code>{esc(k)}</code>: {esc(v)}" for k, v in t["fields"].items())
        checks = "<br>".join(esc(c) for c in t["verifierChecks"])
        rows.append(f"      <tr><td>{name}</td><td>{fields}</td><td>{checks}</td><td>{CHECKED_BY[t['checkedBy']]}</td></tr>")
    return (
        f"{P_START}\n  <p>Every argument also states {common}.</p>\n  <div class=\"table-wrap\">\n  <table>\n"
        "    <thead><tr><th>Relationship</th><th>Argument fields</th><th>What a verifier checks</th><th>What settles it</th></tr></thead>\n"
        "    <tbody>\n" + "\n".join(rows) + "\n    </tbody>\n  </table>\n  </div>\n  " + P_END
    )


def build_label_table(vocab: dict) -> str:
    esc = html.escape
    rows = []
    for lab in vocab["labels"]:
        kinds = "<br>".join(f"<code>{esc(k['name'])}</code> ({esc(k['label'])}): {esc(k['definition'])}" for k in lab.get("kinds", [])) or "None"
        exceptions = [k for k in lab.get("kinds", []) if k.get("followsCopies", lab["followsCopies"]) != lab["followsCopies"]]
        follows = "Yes" if lab["followsCopies"] else "No"
        if exceptions:
            follows += ", except " + ", ".join(f"<code>{esc(k['name'])}</code>" for k in exceptions)
        fields = "<br>".join(f"<code>{esc(k)}</code>: {esc(d)}" for k, d in lab["basisTemplate"]["fields"].items())
        checks = "<br>".join(esc(c) for c in lab["basisTemplate"]["verifierChecks"])
        rows.append(f"      <tr><td><code>{esc(lab['name'])}</code><br>{esc(lab['label'])}</td><td>{esc(lab['definition'])}</td><td>{kinds}</td><td>{fields}</td><td>{checks}</td><td>{follows}</td></tr>")
    return (
        f"{L_START}\n  <div class=\"table-wrap\">\n  <table>\n"
        "    <thead><tr><th>Label</th><th>Definition</th><th>Kinds</th><th>Basis fields</th><th>What a verifier checks</th><th>Follows an unchanged copy</th></tr></thead>\n"
        "    <tbody>\n" + "\n".join(rows) + "\n    </tbody>\n  </table>\n  </div>\n  " + L_END
    )


def build_briefing_table(vocab: dict) -> str:
    rows = ["| Canonical | Family | Inverse | Canonical form means | Maps to |", "|---|---|---|---|---|"]
    for rel in vocab["relationships"]:
        source = "CiTO" if "purl.org/spar/cito" in rel["iri"] else "BRC-222"
        inverse = "*(symmetric)*" if rel.get("symmetric") is True else f"`{rel['inverse']}`"
        rows.append(f"| `{rel['name']}` | {rel['family']} | {inverse} | {rel['definition']} | {source} |")
    return f"{B_START}\n" + "\n".join(rows) + f"\n{B_END}"


def build_briefing(vocab: dict) -> str:
    text = BRIEFING.read_text()
    if text.count(B_START) != 1 or text.count(B_END) != 1:
        raise SystemExit("briefing: expected exactly one vocabulary:briefing-table marker pair")
    head, rest = text.split(B_START)
    _, tail = rest.split(B_END)
    return head + build_briefing_table(vocab) + tail


def build_page(vocab: dict) -> str:
    page = PAGE.read_text()
    if page.count(START) != 1 or page.count(END) != 1:
        raise SystemExit("spec/index.html: expected exactly one vocabulary:table marker pair")
    head, rest = page.split(START)
    _, tail = rest.split(END)
    page = head + build_table(vocab) + tail
    if page.count(P_START) != 1 or page.count(P_END) != 1:
        raise SystemExit("spec/index.html: expected exactly one vocabulary:proof-table marker pair")
    head, rest = page.split(P_START)
    _, tail = rest.split(P_END)
    page = head + build_proof_table(vocab) + tail
    if page.count(L_START) != 1 or page.count(L_END) != 1:
        raise SystemExit("spec/index.html: expected exactly one vocabulary:label-table marker pair")
    head, rest = page.split(L_START)
    _, tail = rest.split(L_END)
    return head + build_label_table(vocab) + tail


def build_home_relationships(vocab: dict) -> str:
    """The home page's relationship browser: per family, [label, inverse label or null, definition]."""
    fams = OrderedDict((f, []) for f in FAMILIES)
    for rel in vocab["relationships"]:
        fams[rel["family"]].append([rel["label"], rel.get("inverseLabel"), rel["definition"]])
    body = json.dumps(fams, indent=1, ensure_ascii=False)
    return f"// Generated by tools/build-vocabulary.py from vocabulary.json. Do not edit.\nwindow.BRC222_RELATIONSHIPS = {body};\n"


def build_home(vocab: dict) -> str:
    page = HOME.read_text()
    n = len(vocab["relationships"])
    page, found = re.subn(r"<span data-rel-count>\d+</span>", f"<span data-rel-count>{n}</span>", page)
    if not found:
        raise SystemExit("index.html: expected at least one <span data-rel-count>")
    return page


def main() -> int:
    vocab = load_vocabulary()
    outputs = {SCHEMA: build_schema(vocab), PAGE: build_page(vocab), BRIEFING: build_briefing(vocab),
               HOME: build_home(vocab), HOME_RELS: build_home_relationships(vocab)}
    if "--check" in sys.argv:
        stale = [p.relative_to(ROOT) for p, text in outputs.items() if not p.exists() or p.read_text() != text]
        for p in stale:
            print(f"out of date: {p}  (run tools/build-vocabulary.py)")
        return 1 if stale else 0
    for path, text in outputs.items():
        path.write_text(text)
    entries = vocab["relationships"]
    names = sum(1 if r.get("symmetric") is True else 2 for r in entries)
    print(f"vocabulary {vocab['version']}: {len(entries)} relationships, {names} names, {len(vocab['labels'])} labels -> schema.json, spec, home page, briefing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
