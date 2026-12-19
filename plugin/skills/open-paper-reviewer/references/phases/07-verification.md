# Phase 7: Verification

Purpose: check the review itself before anyone relies on it. The most damaging error an AI-assisted review makes is a citation that is misattributed, misdescribed or does not exist, stated with full confidence. The second is a finding the authors could answer from their own paper. This phase looks for both.

This phase has a fixed scope, so that it costs about the same for any paper. Spend its effort where an error would change what a reader concludes: the sources, numbers and findings behind Critical and Major findings and behind Contradicted verdicts. Read in full only the synthesis, the citations table, the registry and the scrutiny blocks of those claims; find anything else by searching the files and the paper's text. Do the mechanical checks first and the judgement steps after them. A check that finds nothing needs no further search, and the phase ends when the steps below are done: aim to finish in about forty actions.

Do this phase in a fresh context, or give it to a separate agent, that has the phase files but not the reasoning that produced them, wherever your tool allows it. A checker that remembers why a sentence was written tends to see what it expects. If it can only be done in the same context, say so in the verification log and record it in the run record: that check is weaker, and a reader should know.

## Steps

1. **Collect.** List every outside source cited anywhere in phases 1 to 6, by searching the files, and make sure each has an entry in the citations table. Then run the mechanical checks the method supplies: the record lookup on the citations table, and the claim check that matches claim texts against the paper's text and builds `claims.json`.
2. **Check each source.** Confirm every record (authors, title, venue, year, identifier), by an identifier lookup where you can. Open the source itself when a Critical or Major finding or a Contradicted verdict rests on it, or when Phase 4 recorded no supporting quotation and URL for it; for the others, confirm that the recorded quotation supports the specific statement the review attaches to it. Record the access level reached, a supporting quotation and the URL. The result is one of: valid; error (misattributed, unsupported, nonexistent or other); could not open.
3. **Decide what to do about each error.** Patch in place, if a correct source exists and the argument survives; redo the analysis that depended on it, if it does not; or drop the statement.
4. **Check the numbers.** Recompute every figure the review itself derived that a Critical or Major finding or a Contradicted verdict rests on (conversions, ratios, estimates, orders of magnitude), and up to five others chosen at random. Show each calculation. Look at a figure image again only to check a value read off it that a Critical or Major finding rests on.
5. **Check the quotations.** Every claim text and every quotation from the paper must be verbatim and correctly located. Match them against the paper's text mechanically, and check by hand only those the match cannot find that belong to Critical or Major findings: symbols, line breaks and figure captions defeat a plain text match. List the others that were not matched.
6. **Check consistency.** Each claim has the same verdict, severity and confidence in its scrutiny block, in the synthesis table and in `claims.json`. Build `claims.json` from the registry and the blocks rather than retyping it, so that the two cannot drift apart. This step and the counts are bookkeeping: spend the phase's effort on steps 2, 4 and 7.
7. **Defence pass.** For each Critical or Major finding, write the strongest reply the authors could make from the paper itself. If the review does not already answer it, either answer it with evidence or lower the verdict. Then re-rate its severity on the rubric's tests alone, as if you had not seen the rating given: a caveat the paper already states, or a gap that leaves every conclusion standing, is Minor. A lower verdict or severity must name the passage of the paper that answers the objection, by its location, and say why the conclusion survives. Log each change of severity with its reason and that passage.
8. **Repair.** Make every correction everywhere it applies, re-judge any verdict that leaned on an error, and log what changed. Then search all the phase files to confirm that no source marked as an error is still in use.
9. **Finalize.** Write `claims.json` and `citations.json` following the `claims-and-citations` template. Each claim's summary is the Summary line of its block. Set each source's status as the rubric defines it: confirmed, corrected, removed or unverified. Set the citation-verification line in the synthesis to `all`, `partial` or `none`. Complete `run.json`.

## What unverified means for the review

A statement that rests on an unverified source stays marked as such in the synthesis. A verdict of Contradicted, or a severity of Critical, may not rest on an unverified source: verify it, find another basis, or lower the verdict.

Without web access every outside source is unverified, the verification line is `none`, and the synthesis says so in its first lines. Never describe a recalled citation as checked.

Write the log to `07_verification.md` using the `verification` template.
