# Phase 3: Per-claim scrutiny

Purpose: give every registered claim the same four checks and a verdict from the rubric.

Work through the groups in order, foundations first, writing one file per group in `03_scrutiny/` (`group_A.md`, `group_B.md`, …). Before each group, re-read the passages, figures and tables its claims point to. Verdicts written from the memory of a first reading are where reviews go wrong.

## The four checks

1. **Internal evidence.** What in the paper supports the claim: which figure, table, number or derivation. Is the evidence shown, or only asserted? Is it consistent between abstract, text, captions and supplementary material? Where it matters, look at signal against noise, whether uncertainties are given and carried through, sample size, and evidence of calibration. Recompute simple quantities yourself (unit conversions, ratios, values read from a plot) and say whether they agree. Look at the figures themselves: where two figures or panels are presented as separate measurements, compare them and check that they show different data, and check that the data scatter as much as the stated measurement should make them. Check quoted and plotted values against limits you know to be established. For each headline quantity, compare its values in the figures, tables and text against each other, measuring from the figure where needed and giving the reading uncertainty; a disagreement larger than that uncertainty is a finding. For each headline observation, ask two questions from first principles: whether the stated geometry and symmetry allow it at all, and whether its size is right for the mechanism claimed, from an order-of-magnitude estimate written out with units. Where one of these checks fails, describe what is seen and what it does to the claim, and say nothing about how it came about.
2. **Literature.** A citation is not itself support. Check that the references cited for this claim say what they are cited for, and that each cited result is applied within the conditions of the cited work. Check whether established work agrees, including later work that tested the claim. Give each source a citation id (`C-001`, …) and record it in the citations table with the access level you actually reached. A source you are recalling and have not opened in this run is recorded as unverified and cannot be the basis for a negative verdict. Blogs, news and forum comments can lead you to a source but are not evidence; cite the underlying work.
3. **Alternatives.** List the ordinary explanations that would produce the same observation (instrumental, statistical, artefactual, or simply a better-known mechanism), and for each say what in the paper rules it out, or that nothing does. For a claim of interpretation this is the check that matters most.
4. **Standard practice.** What a careful demonstration of this kind of claim normally includes (controls, calibration, statistics, replication) against what was done. Use the Phase 1 checklist items that apply and cite them by number. Separate what the claim needs from what would merely be good to have: a missing optional control is a note, not a reason to lower a verdict.

If a verdict turns on what a reference on the reading list says, read that reference now, following Phase 4, and write its file before you give the verdict.

## Before the verdict

State the strongest reading: the most that the evidence shown does support. If that is the claim as written, the verdict is Supported. If it is something narrower, say exactly what. Then test each objection against it: an objection that the strongest reading already answers, or that the paper answers elsewhere, is not a finding. Say what the data do establish before saying what they do not.

## Verdict block

Give the verdict, severity, confidence, blocked-by and basis defined in the rubric, in its exact words. All of the rubric's rules apply. The ones that matter most in practice:

- One verdict per claim. If part of a claim holds and part does not, go back to the registry, split the claim, and judge the parts separately.
- Severity says what the finding does to the paper's conclusions if it is right. Apply the rubric's test for each level: Critical, a headline claim does not stand in any form; Major, a headline claim or a substantial conclusion must be narrowed or given evidence it lacks; Minor, a caveat or correction after which every conclusion stands. Severity is empty when the verdict is Supported.
- Before setting a severity, ask whether a headline claim or a substantial conclusion depends on the finding. If one does, the severity is at least Major, whether or not the paper states the limitation and however small the change of wording that would fix it. Examples: a quantity the headline result is computed from, quoted without an uncertainty; "determined" or "shown" resting on a search or test that does not cover the alternatives; the one test of a model that could fail, argued only in words.
- A limitation the paper itself states is Minor only when every conclusion survives it. Missing error bars, a fit with fixed parameters or an unreplicated run are Minor unless a conclusion depends on the precision they would show.
- A headline claim that does not stand is itself Critical. If a narrower form of it stands, it is Major. Copy the claim's headline flag from the registry into the block, and set the severity by this rule when you give the verdict, not later. If the rule gives a severity that looks wrong for the paper, the open question is whether the claim is really headline: settle that now, in the registry and the block, and say why in the block.
- If a claim fails only because a claim it depends on fails, list that claim under blocked-by, and still judge this one on its own evidence as far as you can.
- Contradicted, or a severity of Critical, needs a basis anyone can check: a location in the paper, or a citation whose source you opened.
- Evidence that a correction or retraction notice on the paper has withdrawn counts as absent. A claim that rested on it is Unsupported, with the notice as its basis.
- Cannot Evaluate is the verdict when the evidence is said to be somewhere you cannot see, such as supplementary material that was not supplied. Do not guess what it shows.
- For any verdict other than Supported, name the one experiment, analysis or piece of information that would most directly settle the question.

Supported is an ordinary verdict, and most routine claims in most papers earn it. A review that finds a problem with every claim has usually stopped telling strong evidence from weak.

## Form and length

Use the `claim-block` template. A routine tier-1 claim whose evidence is plain takes the short form. Other claims stay within the word budget in the rubric, with the larger budget for headline and tier-3 claims.

End each group file with its summary. If you split or merged claims, apply the same change to `02_claims_registry.md`. Then check the group against the registry: every claim has a block, every value is in the rubric's words, and every headline claim's severity follows the rule above. A problem found here costs a line to fix; found in Phase 7, it costs a pass back through the files.
