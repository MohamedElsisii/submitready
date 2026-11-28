# SubmitReady

<p align="center"><img src="assets/banner.png" width="720" alt="SubmitReady: your manuscript, ready to submit. Not a word changed."></p>

<p align="center"><a href="https://doi.org/10.5281/zenodo.24634818"><img src="https://zenodo.org/badge/DOI/10.5281/zenodo.24634818.svg" alt="DOI"></a></p>

**Your manuscript, ready to submit. Not a single word of your science changed.**

SubmitReady is a free, open-source Claude skill that prepares a research manuscript for a specific journal: it reads the journal's live author guidelines, checks and formats your references, prepares supplementary files, and hands you a submission package with a report proving that your text was not changed.

> **Beta.** Every command has been run on real material: 3 published manuscripts (Epigenomics, JBSD, Stress Biology), 47 Word files with live EndNote, Zotero and Mendeley citations, 10 LaTeX papers, 5 real decision letters (4 with the authors' replies), 3 before-and-after revisions, and 1,512 test files built from 36 open-access papers. Bugs found in those runs are fixed and covered by tests. Please tell us what you find (see [Feedback](#feedback)).

## Why

Preparing one manuscript for one journal takes days, and every rejection restarts the work for the next journal. Existing tools are paid, cover only one step, or rewrite your words. SubmitReady does the whole job and proves it touched nothing it shouldn't.

## See it on a real paper

We ran SubmitReady on a published, peer-reviewed review with 296 references:

> Elsisi M, Elshiekh M, Sabry N, Aziz M, Attia K, Islam F, Chen J, Abdelrahman M (2024). The genetic orchestra of salicylic acid in plant resilience to climate change induced abiotic stress: critical review. *Stress Biology* 4:31. [https://doi.org/10.1007/s44154-024-00160-2](https://doi.org/10.1007/s44154-024-00160-2)

The article is open access under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Its first author is SubmitReady's maintainer.

The online reference check took under two minutes and matched 289 of 296 references in Crossref. It found problems that passed peer review and copyediting:

- **27 DOIs with web-page junk at the end**, such as `10.2478/s11756-020-00507-w/figures/5` or `10.3389/fpls.2017.01206/bibtex`. Each one is shown with the corrected DOI, confirmed in Crossref.
- **Two references share one DOI** (Khokon 2010 and Khokon 2011).
- **A cited paper has an expression of concern**, published in April 2024 (Crossref notice 10.1016/j.chemosphere.2024.141603).
- **A citation with no reference**: "Fu et al., 2021" is cited in the text, but no Fu is in the list.
- **One entry, two citations**: Garcion 2008a and 2008b, Horváth 2007a and 2007b, and Huang 2010a and 2010b are cited, but each has only one list entry.
- **Figures cited out of order**: Figure 3 is cited before Figure 2.

Then `/submitready:prepare` reformatted the manuscript for another journal (line numbers, line spacing), and the text lock confirmed that all 1,842 sentences stayed exactly the same.

Nothing was changed in the references. Every finding is a suggestion for the authors to accept or reject.

## The five rules

1. **The text lock.** Every sentence of your manuscript (body, tables, figure legends, abstract, title, keywords) is fingerprinted before any step. Formatting is applied by plain scripts, never by AI rewriting. If a single word changes, the run stops and shows you the line.
2. **Suggest, never apply.** Typos, word-limit overruns and guideline conflicts are listed for you to fix. Only two kinds of change can be made for you, and only after you say yes to each: moving a whole section (like Funding) out of the submission copy word for word, and swapping supplementary labels exactly (like "Table S1" to "S1 Table"). The lock then proves those were the only changes.
3. **No number without a source.** Every metric, date or guideline comes with its source link and the date it was checked. If something can't be verified, SubmitReady says "not found". It never guesses.
4. **Flag, don't fix, references.** If a reference disagrees with Crossref or PubMed, you see both versions and decide. Nothing is invented or silently corrected.
5. **New text is a separate draft.** Cover letters, statements and reviewer responses are separate files, marked as drafts, never mixed into your manuscript. Your answers to reviewers are always your own words: SubmitReady only lays out the comments.

## Find the right journal

No journal yet? `/submitready:find my_paper.docx` looks for journals that published papers like yours in the last five years, screens out ones it cannot confirm as legitimate, applies your filters (open access, subscription or hybrid, a fee limit, MEDLINE) and shows 5 with the numbers that matter. Every number has its source; anything that can't be found says "not found". Pick one and it is prepared. After a rejection, `/submitready:next` moves to the next journal on your list.

Add the free SCImago and Scopus lists once a year (see [BETA.md](BETA.md)) and the list also shows SJR quartiles, Scopus status, and leaves out titles Scopus discontinued. You download these files yourself; they stay on your computer.

## What you get

One folder per paper and journal, with:

- the formatted manuscript, with proof that every sentence is unchanged
- figure files converted to what the journal wants
- a to-do list grouped by where the work happens (Word, reference manager, figure files, submission website), each item with where to find it and the guideline's own words
- with your yes, the small fixes done for you: sections the journal wants in its web form moved out of the copy, and supplementary labels and file names switched to the journal's style
- `submission_form.md`: your title, abstract, keywords, funding, competing interests, data availability and author contributions, copied word for word, ready to paste into the journal's website

## Install

In Claude Code (run `claude update` first):

```
/plugin marketplace add MohamedElsisii/submitready
/plugin install submitready@submitready
```

Then restart Claude Code and run `/submitready:submit my_paper.docx PLOS ONE`. Beta testers: see [BETA.md](BETA.md).

SubmitReady's scripts need Python 3.10+ and a few packages. On first use, Claude checks for them and asks before installing (`pip install -r requirements.txt`).

To try it from a local copy instead, see [TESTING.md](TESTING.md).

## Try it in 5 minutes

No need to risk your own paper. After installing:

1. **Get a sample manuscript.** In Claude Code, type:
   `make me a SubmitReady sample manuscript`
   Claude runs `scripts/sample.py`, which downloads a free CC BY preprint from Europe PMC and turns it into a Word file with live citations, in a new folder called `submitready_sample`. (Or run it yourself: `python scripts/sample.py`.)
2. **Lock it.** `/submitready:lock submitready_sample/sample_manuscript.docx`
   You see how many sentences are now fingerprinted.
3. **Prepare it for a journal.** `/submitready:submit submitready_sample/sample_manuscript.docx PLOS ONE`
   You get the formatted copy, a to-do list, a reference report and a copy-paste sheet for the journal website.
4. **Open the change report.** It says how many sentences were checked and that none changed.

Then try your own manuscript the same way. Your original file is never changed: SubmitReady works on copies.

## What a result looks like

The start of `SUMMARY.md` for the sample manuscript prepared for PLOS ONE (shortened):

```
# SubmitReady: NOT READY

- Text lock: 335 of 335 sentences unchanged
- Journal rules: 13 pass, 4 to fix, 6 to check yourself
- References: 41 checked, 0 errors, 22 warnings

## Your to-do (5 must fix before submitting)

### In Word (your manuscript)
- [ ] Figure captions go right after the paragraph where the figure is first cited
      (found: 7 figure captions at the end)
      Where: Now at the end: Figure 1, Figure 2, ... Figure 7
      Guideline: "Figure captions must be inserted in the text of the manuscript"
- [ ] Supporting information is labeled like "S1 Table" (found: Table S1)
      Where: 17 mentions in the text and captions
```

Every item says what was found, where to look, and the guideline's own words. The full package also has the journal checklist, the reference report, the change report and `submission_form.md`.

## Commands

| Command | What it does |
| --- | --- |
| `/submitready:find <paper>` | **No journal yet? Start here.** Finds journals that publish papers like yours, filtered your way (open access, subscription or hybrid, fee limit, MEDLINE), with fit quotes, review times and fees; then prepares the one you pick |
| `/submitready:next <paper>` | After a rejection: the next journal on your list, refreshed, then prepared once you say yes |
| `/submitready:submit <paper> <journal>` | **Journal already chosen? Start here.** Does everything below in one go and gives you one to-do list and a copy-paste sheet for the journal website |
| `/submitready:lock` | Fingerprints your manuscript and proves later that nothing changed |
| `/submitready:prepare <journal>` | Reads the journal's live guidelines, builds a checklist, formats your files |
| `/submitready:refs` | Verifies every reference against Crossref and PubMed, flags problems, tells you which style to pick |
| `/submitready:check` | Final pre-submission audit |
| `/submitready:revise <letter>` | After a revise decision: splits the decision letter into numbered comments, word for word, and makes a response table with empty Response and Where changed columns for you to fill. Shows which paragraphs you changed and which comments still need an answer, also in a response letter written in your own layout. It never writes a response for you |

## Journals

`/prepare` works with any journal: it reads the live author guidelines each time. These journals also have a checked starting profile, with a source link and date for every rule:

PLOS ONE, Frontiers in Genetics, Scientific Reports, International Journal of Molecular Sciences, PeerJ, Bioinformatics, Heliyon, BMC Genomics, Stress Biology (Original Paper and Review), Epigenomics, Journal of Biomolecular Structure and Dynamics, PNAS, eLife, Genome Research, Breast Cancer Research and Treatment.

**Families** give a checked starting point to many journals at once, when they share one guidelines document or template. Each family says which rules are shared and which must still be read from the journal's own page:

| Family | Covers | Built from |
| --- | --- | --- |
| Expert Medicine (Taylor & Francis) | 24 journals, e.g. Epigenomics, Future Oncology, Nanomedicine | the shared author guidelines PDF |
| MDPI | every MDPI journal | IJMS, Cancers, Molecules and Applied Sciences compared line by line |
| Frontiers | every Frontiers journal | the shared Frontiers author guidelines |
| BMC | every BMC journal | BMC Bioinformatics, BMC Cancer and BMC Genomics compared |
| PLOS | the 16 PLOS journals | PLOS ONE and PLOS Computational Biology compared |
| Taylor & Francis (standard) | T&F journals with the standard instructions | JBSD and Biotechnology & Biotechnological Equipment compared |
| Elsevier | Elsevier journals with the current Guide for Authors | Gene, Computers in Biology and Medicine and International Journal of Biological Macromolecules compared |
| Springer (classic) | Springer journals with the classic Instructions for Authors (SpringerOpen journals use the BMC layout) | Molecular Biology Reports and 3 Biotech compared |
| Wiley | Wiley journals with Free Format submission | Proteins, Journal of Cellular and Molecular Medicine and Journal of Cellular Biochemistry compared |
| Hindawi (Wiley) | Hindawi journals on Wiley Online Library | Oxidative Medicine and Cellular Longevity and BioMed Research International compared |
| Dove Medical Press | every Dove journal | Dove's shared author guidelines (preparation, structure, figures, references) |
| Oxford University Press | OUP journals | OUP's publisher-wide preparation checklist |
| Sage | Sage journals | Sage's publisher-wide manuscript preparation page |
| Nature Portfolio | Nature, Nature Communications, the Communications and npj journals | Nature Portfolio editorial policies, plus Nature Communications and Communications Biology compared |
| Cell Press | Cell, Cell Reports, iScience and 23 more Cell Press journals | iScience and Cell Reports compared (first submission and revision pages) |
| Spandidos Publications | the 12 Spandidos journals (Oncology Letters, Molecular Medicine Reports and others) | Spandidos' shared submission guidelines PDF |
| ACS Publications | ACS journals | Journal of Chemical Information and Modeling and Journal of Medicinal Chemistry compared (ACS Fast Format rules) |
| Royal Society of Chemistry | RSC journals | RSC Advances and RSC Medicinal Chemistry compared |
| Ivyspring | Theranostics, International Journal of Biological Sciences, International Journal of Medical Sciences, Journal of Cancer, Nanotheranostics | Theranostics and International Journal of Biological Sciences compared |
| Impact Journals | Oncotarget, Aging, Oncoscience, Genes & Cancer | Oncotarget and Aging compared |
| EMBO Press | The EMBO Journal, EMBO Reports, EMBO Molecular Medicine, Molecular Systems Biology | The EMBO Journal and EMBO Reports compared |
| EKB (Egyptian Knowledge Bank) | journals on *.journals.ekb.eg | No shared rules: each EKB journal writes its own guide, so SubmitReady reads it every time and flags fees, Arabic abstracts and similarity limits |

`python scripts/families.py find "<journal>" --publisher "<publisher>"` shows which one a journal gets. See `journals/families/`.

[COVERAGE.md](COVERAGE.md) lists, for every saved profile and family, how many rules SubmitReady measures and how many it leaves for you to check (with the guideline's own words). Rules that need judgment, such as what a title page must say or which reporting guideline applies, stay with you on purpose.

### Keeping the guidelines current

Journals change their rules. Every saved rule quotes its guideline page and says when it was checked. `python scripts/freshness.py` reads each page again and lists any quoted rule that is no longer there. A GitHub check runs it once a month and opens an issue when a rule may have changed. Some publishers block automated visits; those pages are listed as "not checked", never as changed. The script only reads: a person checks the page and writes a new dated snapshot.

Adding a journal or a family is a good first contribution. Copy `journals/_TEMPLATE.yaml` and quote the guidelines page for each rule.

## Supported inputs

- Manuscripts: Word (.docx) and LaTeX
- Live citations from **Mendeley Cite, Zotero and EndNote** stay live. SubmitReady reads the reference data inside them and tells you the exact buttons for your tool (for example Document Preferences in Zotero, the Style list in EndNote)
- References typed by hand, numbered or author-year, also work
- Library exports: RIS (all managers), BibTeX and CSL JSON (Zotero), EndNote XML. Your whole library is fine: entries this paper does not cite are counted in one line, and SubmitReady tells you when your library has newer data than the citations in Word
- If a journal wants plain text instead of live citations, the text lock still passes after Zotero's Unlink Citations or EndNote's Convert to Plain Text, as long as the visible text is the same
- Tested on real files saved by Zotero 10 in Word (APA, Vancouver, and after Unlink Citations). EndNote is tested on files built to its format; if you use EndNote, your feedback helps most
- Language: English

## Known limits

- **English manuscripts only.** Section names, abstracts and statements are recognized in English.
- **Word and LaTeX.** Other formats (Google Docs, Pages, PDF) need to be saved as .docx first.
- **Mendeley Cite, Zotero and EndNote** are tested on real files: 3 manuscripts and 47 supplementary Word files from open-access papers (30 EndNote, 11 Zotero, 7 Mendeley). LaTeX is tested on 10 real papers (Bioinformatics, PLOS, Frontiers, Springer Nature and Elsevier templates). Other set-ups may still surprise it; please report them.
- **Some publisher pages block automated reading** (Elsevier, Springer Link, Wiley, MDPI and others often do). Then SubmitReady says the page could not be read and asks you to open it or paste the text. It never fills the gap from memory.
- **Headings typed as bold text** (not Word heading styles) are recognized, but heading levels can only be counted when Word heading styles are used.
- **The journal finder ranks by similar papers**, not by prestige or acceptance chances. The journal you have in mind may rank lower than journals that publish more papers like yours; the list says why each one is there.
- **Files with tracked changes or comments are refused** until you accept or reject the changes and delete the comments. This keeps the text lock exact.

## Privacy

SubmitReady's scripts run on your computer and never change your original file. Claude reads parts of your manuscript while it works, as with anything you open in Claude Code. Outside services receive only what a lookup needs: reference titles and DOIs go to Crossref and PubMed, and guideline pages are read from the journal's website. SubmitReady collects no usage data.

**Cost.** SubmitReady is free. Crossref, PubMed, OpenAlex, Europe PMC and the journal pages it reads are free. It never uses a paid tool, such as a scraping service, unless you say yes when it asks.

## Contributing

Journal profiles are community-contributed. See [CONTRIBUTING.md](CONTRIBUTING.md) and open an "Add my journal" issue.

## Feedback

SubmitReady is in beta, so every report helps. Two ways, whichever is easier:

- **GitHub:** [open an issue](https://github.com/MohamedElsisii/submitready/issues/new/choose). There are short forms for beta feedback, bugs and journal requests.
- **LinkedIn:** comment on the post that announced the beta.

Please never attach or paste your manuscript. Say what you ran, for which journal, and what looked wrong or confusing.

## How to cite

If SubmitReady helped your paper, please cite it:

> Elsisi M (2026). SubmitReady (beta). Zenodo. [https://doi.org/10.5281/zenodo.24634818](https://doi.org/10.5281/zenodo.24634818)

GitHub's "Cite this repository" button (from [CITATION.cff](CITATION.cff)) gives the same in APA and BibTeX.

## License

[MIT](LICENSE)
