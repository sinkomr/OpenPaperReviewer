---
name: open-paper-reviewer
description: Review a scientific paper claim by claim. Use when the user asks to review, referee, critique, fact-check or audit a research paper, preprint or manuscript, or asks whether a paper's claims are supported by its evidence and citations. Extracts every claim verbatim, checks each against the paper's own evidence, the literature, alternative explanations and standard practice, assigns a verdict from a fixed rubric, verifies the review's own citations, and records the model, effort and prompt used.
license: MIT
metadata:
  short-description: Claim-by-claim review of a scientific paper
  version: "0.2.6"
---

# OpenPaperReviewer

Review a scientific paper claim by claim. Every claim is quoted, checked four ways and given a verdict from a fixed rubric, and the review's own citations are verified before anything is delivered.

The method lives in this skill's `references/` folder. Paths below are relative to the folder that holds this file.

## Before you start

1. Read `references/rules.md`. Those rules hold in every phase.
2. Read `references/rubric.json`: every value, limit and rule the method uses.
3. Locate the paper: a PDF, a text or LaTeX file, or a URL or identifier you can fetch. Many claims rest on what a figure shows, so view the pages or images where your tool can, and do not rely on extracted text alone. Check that the paper actually reached you: a read of a very large PDF can come back empty without an error. If you received no text, or no page images, get a readable copy first (read it in page ranges, render the pages to images, or ask for a smaller file). Never review from the title, the abstract or memory. Download an arXiv paper with `scripts/open_copies.py pdf` where scripts run.
4. Choose the output folder: `opr-review-<short-paper-name>/` in the working directory, unless the user names one. If it already holds phase files, this is a resumed run. Continue from the first phase whose output is missing and do not redo finished phases.

## Phases

Run the phases in order. Read each phase file when you reach it, and read a template when a phase names it (`references/templates/<name>.md`).

| Phase | Instructions | Output |
|---|---|---|
| 0 Intake and extraction | `references/phases/00-intake-and-extraction.md` | `run.json`, `prompt.md`, `00_extraction.md` |
| 1 Checklist and reference triage | `references/phases/01-checklist-and-references.md` | `01_checklist_and_references.md` |
| 2 Claims registry | `references/phases/02-claims-registry.md` | `02_claims_registry.md` |
| 3 Per-claim scrutiny | `references/phases/03-per-claim-scrutiny.md` | `03_scrutiny/group_<letter>.md` |
| 4 Reference deep-dives | `references/phases/04-reference-deep-dives.md` | `04_references/ref_<number>.md` |
| 5 Methods deep-dive | `references/phases/05-methods-deep-dive.md` | `05_methods.md` |
| 6 Synthesis | `references/phases/06-synthesis.md` | `06_synthesis.md`, images in `figures/` if any |
| 7 Verification | `references/phases/07-verification.md` | `07_verification.md`, `claims.json`, `citations.json` |

The core checklist cards for Phase 1 are listed in `references/checklists/INDEX.md`.

After Phase 2, tell the user in a few lines what you found: how many claims in which groups, which techniques got ad hoc checklist items, which references are on the reading list, and any supplementary material that is missing. Then carry on without waiting for a reply.

## The intake question

Phase 0 opens with the intake question. Ask it in the phase file's words, then stop and wait for the answer before doing anything else, unless the phase file says not to ask.

## Sub-agents

Read the paper's text in full once, in Phase 0. After that, find passages by searching the text file and reread only the passage you need: every call re-reads the whole conversation, so a second full read costs again on every later step.

Do Phases 0 to 6 in one agent. Every sub-agent starts by reading the rules, the phase file and the paper again, so splitting a typical paper costs about twice as much without finding more. Where your tool can run sub-agents:

- Phase 7: a fresh sub-agent that has not seen the reasoning behind the review. Do this for every paper, and start it so that your call returns only when it has finished (in Claude Code, the Agent tool with `run_in_background: false`), not in the background with polling. Record in `run.json` whether Phase 7 was done separately or in the same context.
- Phases 3 and 4, only for a long paper (more than about 60 claims, or more than about 15 references to deep-dive): one sub-agent per claim group or per two or three references, up to about four at a time.

Give each sub-agent `references/rules.md`, `references/rubric.json`, the phase file, the templates that phase names, and the earlier outputs it needs: the paper, `00_extraction.md`, the checklist and the registry for Phases 3 and 4; the paper text and the output folder for Phase 7, which reads from it what its phase file says. In a run nobody is watching, run sub-agents in the foreground, or do not end your turn until all of them have finished: the session can stop when your turn ends, and their work is lost. Wait for a sub-agent's result rather than polling its files. This matters most for Phase 7, the last thing a run does. Read what each sub-agent wrote, and correct any value that is not in the rubric. Add a sub-agent that ran on a different model or effort to `models` in `run.json`, with its phases.

## Scripts

The scripts need only Python 3 and its standard library.

- `scripts/build_claims.py <output folder> [--paper <text file>] [--write]` does the bookkeeping. It reports claims without a block, values not in the rubric, headline claims whose severity breaks the headline rule, and differences between the blocks and `claims.json`; with `--paper`, a text extraction such as `pdftotext paper.pdf paper.txt` makes, it also lists claim texts it cannot find in the paper, for a hand check. Run it once after each Phase 3 group and once in Phase 7, where `--write` builds `claims.json` from the registry and the blocks, and again only after you change a block. It is a check, not a step to repeat after every edit.
- In Phase 7, run them in this order before any reading: `verify_citations.py` on `citations.json`, then `build_claims.py <folder> --paper <text file> --write`; finish with `validate_review.py`.
- `scripts/validate_review.py <output folder>` checks the finished folder against the method's rules. Run it at the end of Phase 7 and fix everything it reports. Add `--posting` for a review that will be posted publicly.
- `scripts/verify_citations.py <file>` looks up DOIs and arXiv identifiers and reports records that do not match the reference text, and any correction or retraction on them. It needs network access and sends only the identifiers. It asks for many records in one request and tries failed lookups again by itself, so give it the whole list at once and do not look up records one at a time. In Phase 1, run it once on a JSON list of the paper's references that have an identifier, `[{"id": "12", "reference": "Authors, Title, Venue (year)", "identifier": "doi:…"}]`, instead of looking up each record. In Phase 7, run it on `citations.json`. It checks records, not content: whether a source supports a statement still has to be judged by reading it.
- `scripts/open_copies.py find <file>` takes the same kind of list and reports the open copies of each work: those OpenAlex lists, then, for works with none on arXiv, candidates from an arXiv search by title words and first author. In Phase 4, run it once on all the sources whose published full text you could not open, instead of searching for each. It covers the arXiv and index searches of "Finding an open copy"; the rest of that section still applies, including confirming that a candidate is the same work.
- `scripts/open_copies.py pdf <arXiv id> <folder>` downloads a paper from the public Google Cloud copy of arXiv, and from arxiv.org only if it is not there. Use it for the paper under review and for every source you read on arXiv. Give a version (`2601.00001v2`) only when you know it, as for the paper under review. Otherwise leave it off, do not guess: the script takes the newest version and prints which one it saved.

arXiv allows one request every three seconds, counted over everything one person runs. Use the scripts rather than separate requests, and do not fetch the same arXiv page twice.

If you cannot run scripts, check the same things by hand against `references/templates/claims-and-citations.md`.

## Without web access

Run every phase. Mark every outside source as unverified, set the citation-verification line to `none`, and say in the first lines of the synthesis that no citation was checked. Verdicts of Contradicted and severities of Critical then need a basis in the paper itself.

## When you finish

Tell the user:

- where the review folder is;
- the assessment of each headline claim, and how many claims received each verdict;
- the citation-verification status and any source left unverified;
- what could not be evaluated, and why;
- that this is an AI-assisted draft for a qualified person to check.

To post the review publicly, the paper must be publicly available, and `run.json` needs the reviewer's GitHub handle, what a person checked and a conflict-of-interest statement. The steps are in `CONTRIBUTING.md` at https://github.com/sinkomr/OpenPaperReviewer.
