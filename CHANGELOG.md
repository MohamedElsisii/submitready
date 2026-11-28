# Changelog

## Beta (2026-11-28)

The first public beta. Everything below works and has been tested on real material (see [TESTING.md](TESTING.md)).

**Commands**

- `/submitready:find`: journals that publish papers like yours, filtered by access model, fee, MEDLINE, Scopus and SJR quartile, with every number sourced.
- `/submitready:submit`: the whole job for one journal in one go, ending in a submission package.
- `/submitready:lock`: fingerprints every sentence and proves later that nothing changed.
- `/submitready:prepare`: reads the journal's live guidelines and formats a copy.
- `/submitready:refs`: checks every reference against Crossref and PubMed (retractions, swapped names, DOIs with web junk, duplicates, preprints now published).
- `/submitready:check`: the final audit, with a to-do list grouped by where the work happens.
- `/submitready:next`: after a rejection, the next journal on your list.
- `/submitready:revise`: the decision letter as numbered comments and a response table; what changed between versions; which comments still need an answer, also in a response letter in your own layout.

**Journals**

- 15 journal profiles and 22 publisher families, every rule quoted from its guideline page with the date it was checked.
- A monthly check on GitHub re-reads the saved guideline pages and opens an issue when a quoted rule is gone.
- [COVERAGE.md](COVERAGE.md) shows how many rules are measured for each journal.

**Inputs**

- Word (.docx) with live Mendeley Cite, Zotero or EndNote citations, or typed references.
- LaTeX with .bib files, inline `thebibliography`, or typed references.

**Free to run**

- Crossref, PubMed, OpenAlex, Europe PMC and journal pages are free. SubmitReady never uses a paid tool unless you say yes.
