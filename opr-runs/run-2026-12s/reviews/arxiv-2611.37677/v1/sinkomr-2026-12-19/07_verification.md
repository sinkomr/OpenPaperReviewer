# Verification log

Done in a fresh context: yes (a separate sub-agent that had the phase files and the skill but not the reasoning that produced them; 2026-12-19)
Web access: yes (arXiv, export.arxiv.org and Crossref reachable; publisher pages return HTTP 403 and were not tried again)

Order followed: `verify_citations.py` on `citations.json`, then `build_claims.py --paper --write`, then the checks below, repairs, a second `build_claims.py --write` after the blocks changed, and `validate_review.py`.

## 1. Sources

`citations.json` has 29 entries (C-001 to C-009 were named in Phases 1 to 6; C-010 to C-029 are sources the phase files cite without an id). Record lookup: 27 records match (first author, year, title; titles with MathML markup compared by eye), 2 have no identifier ([19] unpublished, [22] a web page). Only addendum notice on a record: Wilkinson et al. (C-011), not a correction of the review's use of it. No retraction or correction notice on any other record.

Sources opened in this phase: [13], [14] and [15] of the paper from https://arxiv.org/pdf/2608.30628v1, https://arxiv.org/pdf/2308.15418v1 and https://arxiv.org/pdf/2404.06083v2, and Hogg et al. from https://arxiv.org/pdf/1008.4686.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Hogg, Bovy, Lang, arXiv:1008.4686 (checklist benchmark for P-24) | full text | error | unsupported | Phase 5 had it as the benchmark for "a stated criterion for the number of components". It treats parameter uncertainties (Sec. 4) and goodness of fit (Sec. 6) and says model comparison "go[es] beyond the scope of this document". Statement narrowed to parameter uncertainties and alternative models in 05_methods.md (Topic 2), 03_scrutiny/group_A.md (A-03), 01_checklist (P-24) and the synthesis; status corrected. No verdict rested on it |
| C-004 | [5] Chellu et al., APL Mater. 9 (2021) | metadata | could not open | - | stays unverified; HTTP 403, not on arXiv; no verdict rests on it |
| C-005 | [24] Schliwa et al., PRB 76, 205324 (2007) | metadata | could not open | - | stays unverified; HTTP 403, not on arXiv. E-05 (Partially Supported, Minor) rests on the paper's missing switch-off calculation, not on [24]; the characterisation of [24] was reduced to what its title shows |
| C-006, C-007, C-009 | Raymond et al. (= ref. [16]), Sidor et al. (= ref. [18]), Vurgaftman et al. (checklist benchmarks) | metadata | could not open | - | unverified; only P-22, P-23, P-25, P-27 (judgement items) lean on them |
| C-010, C-011 | JCGM 100:2008, Wilkinson et al. (named in checklist cards and Topics 7 and 8 of 05_methods.md) | metadata | could not open | - | unverified; no claim rests on them |
| C-012 to C-023 | refs [9], [10], [27], [28], [29], [31], [32], [12], [33], [34], [35], [36] (named in B-04, F-06, F-10, F-11) | metadata | could not open | - | unverified; B-04 now says that [27, 28, 10, 29] are the paper's attributions, not findings of this review |
| C-024 to C-027 | refs [21], [23], [17], [30] (Phase 1 triage) | metadata | could not open | - | unverified; background only |
| C-028, C-029 | ref. [22] (web page), ref. [19] (in preparation) | none | could not open | - | unverified; the calculation was not repeated; [19] unavailable |

Valid (opened, supports what the review attaches to it): C-001 [13], C-002 [14], C-003 [15] (3 sources). What I checked in them:

- C-001 [13] (arXiv:2608.30628v1): abstract gives -4.4 meV/In% measured and -4.3 simulated, -2.0 meV/ML measured and -2.1 simulated, "unprecedented inhomogeneous broadening well-below 7 meV". Table I: a(GaSb) 6.08174, a(AlSb) 6.1277, a(InSb) 6.46896 Å, m_e(GaSb) 0.039, exactly the values used in B-05 and C-02. Fig. 4b (re-read at 400 dpi): the e-h minus exciton energy for sigma = 0 is 12.1 meV at 15 nm height and 10.4 meV at 17 nm (±1 meV). The review had "about 11-12 meV"; corrected to 10-12 meV with the two readings (B-01 stands: the paper's 8.9-11.2 meV offsets are 0-3 meV below these values, for a different geometry; the excitonic correction of the paper's own geometry was not computed, as the review says).
- C-002 [14] (arXiv:2308.15418v1, title differs from the published one): AFM density 2.6e7 cm^-2, diameter ~50 nm, depth 12 nm; "The nanohole depth ... directly determines the physical height of the GaSb QDs"; Gamma-electron GS and first ES below the L GS in larger QDs; the crossover moves rapidly with QD depth and diameter. Not in the review: its best-matching cone (against its own PL) is 12 nm deep and 24 nm in diameter. Added to ref_14.md and B-04. The published version was not compared.
- C-003 [15] (arXiv:2404.06083v2): the Xc line PLE agrees with the quasi-continuous positive-trion absorption "due to low separation of hole states"; the dominant X* line agrees with the negative-trion simulation instead; 1.5 % LH admixture in the hole GS; HH-LH mixing is raised only as a possible cause of the fine-structure splitting and "heavy-light hole mixing enhanced due to low biaxial strain". The review's use is accurate. Judgement kept: F-04 stays Supported (Medium) because the paper hedges the mixing with "possibly"; [15] does not show HH-LH mixing contributing to excited-state absorption.

No negative verdict (Partially Supported, Unsupported) rests on an unverified source. The three Major findings cite C-001 (D-01) and C-003 (D-04) only, both opened.

## 2. Numbers

Values read off a plot were re-measured from fresh crops made in this phase at 600 dpi (Fig. 4a,b,c,d; Fig. 5a; Fig. 6d-f, page 7) and 400 dpi (Fig. 4b of [13]), with the axis calibrated on the major ticks. Reading uncertainty as the review states it.

| Where in the review | Value stated | Recomputed or re-read | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 (iii)/I-1, Fig. 6d, A, 9 T sigma+ | fitted ES 859.5 / 867.3 / 880.0 meV; strongest calc. 859.0 and 873.0 | 859.6 / 867.3 / 879.8; strongest 859.0 and 873.1 | 53 px/meV zoom of the right edge, ticks 880 and 870 meV as anchors | yes (≤0.2 meV) |
| same, Fig. 6e, B | 867.0 / 873.9 / 888.7; strongest calc. 865.0 | 867.0 / 873.4 / 888.8; strongest 865.0 | as above, ticks 890, 880, 870, 860 | yes (≤0.5 meV) |
| same, Fig. 6f, C | 865.1 / 876.2 / 890.1; strongest 862.7 and 874.1 | 865.0 / 876.1 / 890.0; strongest 862.6 and 874.0 | as above | yes (≤0.1 meV) |
| D-01 | lower fitted component above the strongest calc. transition by 0.5, 2.0, 2.4 meV | 0.5, 2.0, 2.4 | 859.5 - 859.0; 867.0 - 865.0; 865.1 - 862.7 | yes |
| D-03 | outer fitted separation 20.5, 21.7, 25.0 meV (±1.5) | 20.5, 21.7, 25.0 | 880.0 - 859.5; 888.7 - 867.0; 890.1 - 865.1 | yes |
| D-03 | strongest calc. transitions about 14 (A), 11 (C) meV apart | 14.0, 11.4 | 873.0 - 859.0; 874.1 - 862.7 | yes |
| D-01 (iv) | upper component on "weaker" transitions | in A no large circle within ±3 meV; in B and C circles of about half to three quarters of the strongest symbol size lie within 1-2 meV | visual, symbol size only | yes in A; in B and C "weaker" means weaker than the strongest, as the paper's "comparable intensities" also says. Wording kept |
| D-01, C-02, I-1 | hbar*omega_c = 26.7 meV at 9 T, m* = 0.039 | 26.7 meV | hbar e / m0 = 0.11577 meV/T; 0.11577 x 9 / 0.039 = 26.72 | yes |
| C-02, Fig. 5a, 9 T | lz about -1 lines end near 20 and 23, rising lines 42-46; split 22-25 meV (±1.5) | 19.6, 22.7; 42.4, 45.5; mean-to-mean 22.8, outer 25.9, inner 19.7 | tick calibration 17.1 px/meV | yes |
| C-01, Fig. 5a | bright GS +2.0-2.3 meV; grey GS lines end at about 2 and 4 | bright GS +2.0; lines end at about 1 and 4 | 1183 px = 0 meV, 17.1 px/meV | GS shift yes; "2 and 4" corrected to "1 and 4" |
| C-03, Fig. 5a | bright circles 35 and 37.5 meV; offsets 2-4 meV from electron lines | 35.3 and 38.2; blue sigma- lz = -1 circle 27.2 against lines at 19.6/22.7 | as above | offsets corrected to 1-5 meV (conclusion unchanged) |
| B-01 (random pick), [13] Fig. 4b | e-h minus exciton about 11-12 meV for heights 15-17 nm | 12.1 meV at 15 nm, 10.4 at 17 nm | black 848.7, blue 836.6; black 834.3, blue 824.0; 8.29 px/meV | not quite: 10-12 meV; corrected, B-01 stands |
| B-05 (random pick) | mismatch 0.24 % and -0.52 %, InAs/GaAs -6.7 % | 0.2418 %; -0.518 % (relative to the dot) or -0.521 % (relative to the matrix); -6.685 % | a(matrix) = 0.32 x 6.1277 + 0.68 x 6.08174 = 6.09645 Å; a(dot) = 0.12 x 6.46896 + 0.88 x 6.08174 = 6.12821 Å; (6.09645 - 6.12821)/6.12821. InAs/GaAs from recalled lattice constants (5.6533, 6.0583 Å) | yes; the InAs/GaAs value is recall, as B-05 says; the paper uses the nextnano database, not [13]'s table |
| A-01 | 833.0 and 838.2 meV predicted | 833.0, 838.2 | 841 + 2.0 x 2.6 - 4.4 x 3 = 833.0; 841 - 2.0 x 1.4 = 838.2 | yes |
| E-04 | 12 x 4.4 = 52.8 meV; inset about -53 | 52.8; inset about -53 at 12 % | | yes |
| B-04 | volumes 9.4e3 and 7.9e3 nm^3, ratio 1.2; height ratio 2.6; width ratio 0.68 | 9382, 7854, 1.19; 2.58; 0.68 | pi r^2 h/3 with r = 17, 25 nm and h = 31, 12 nm | yes |
| F-06 (random pick) | thermal energy 0.34 meV at 4 K | 0.345 meV | 8.617e-5 eV/K x 4 K | yes |
| B-03, Fig. 4a | GS band 849-853; calc. GS at 34 x 31 nm 849.7 meV | 848.9-853.0; 849.7 | 860 at y 211, 850 at 440 px, 22.85 px/meV; at 34 nm: 850.5 (h = 30), 854.3 (h = 25), so 849.7 at h = 31 | yes |
| B-03, Fig. 4b | ES-GS band 31-37; at 34 x 31 nm: \|lz\| = 1 about 33-37, lz = 0 about 35 meV | band 31.0-37.0; \|lz\| = 1 about 31 and 34, lz = 0 about 34 | 26.5 px/meV; at 34 nm: dashed groups 33.7 and 30.7 (h = 30), solid 34.9 (h = 30), 40.0 (h = 25) | no: the \|lz\| = 1 values were 2-3 meV too high; corrected, conclusion (inside the band, one branch at its lower edge) unchanged |
| B-06, Fig. 4b (random pick) | dashed about 35 (30 nm) to 23 (50 nm); solid 20 nm: 48 to 39; 35 nm: 31 to 26 across 30-50 nm | dashed 34-38 and 21-23; solid 47.5 to 39.5; 35-nm curve 30.2 to 25.9 and starts at 35 nm | | yes, with the width range of the 35-nm curve corrected |
| B-02, Fig. 4 | about 34 ± 3 nm width, 31 ± 4 nm height | width ±3.0-3.3 nm (6 meV band / 0.9-1.0 meV per nm); height depends on the branches required: with both ES branches ±3-4 nm, with the GS band and \|lz\| = 1 alone the anti-correlated line (dh/dw = -1.5/0.76 = -2) allows about ±6 nm for ±3 nm of width | slopes read from Figs. 4a,b | partly: height range was too narrow for the weaker requirement; flagged in B-02 as a rough estimate |
| E-01, Fig. 4d | levels at 0 and 12 %; mean spacing 1.6 and 2.3 meV; gap top-to-next 2.4 and 7.2 meV; span below the top 7.0 and 6.7 meV | levels agree within 0.3 meV; mean spacing 1.57 and 2.35; overall spread 9.4 and 14.1 | (118.2 - 108.8)/6; (144.3 - 130.2)/6 | readings yes; the span comparison was not like for like (top level at 0 %, top pair at 12 %). Corrected: below the two lowest levels 5.6 and 6.9 meV; second-to-third gap 1.4 and 7.2 meV. Verdict unchanged |
| E-05 (not random), Fig. 4c | three excited levels span about 5 and 10.5 meV | 4.9 and 10.3 meV; adjacent spacings 2.1, 3.0 and 4.6, 5.8 meV | 9.37 px/meV | yes; spacings added so the claim holds whichever two levels are the p-like pair |

The values read from plots on which a Major finding rests (Fig. 6d-f, 9 T sigma+; Fig. 5a; Fig. 4a,b,d) agree with the review's readings within the stated reading uncertainty, apart from the Fig. 4b readings in B-03 (a Minor finding) and the E-01 comparison above (a Supported claim).

## 3. Quotations

All 34 claim texts were compared with the paper by `build_claims.py --paper` (32 exact, 2 flagged) and again by my own page-aware matcher on the per-page text of the PDF. The two flagged: D-04 (the passage runs across the page break between p. 1 and p. 2) and F-11 ("magneto-optical" is hyphenated at a line end in the PDF; the layout text shows "magneto-" / "optical"). Both are verbatim.

All quoted strings of 4 or more words in phases 0 to 5 and the references were matched against the paper (and, for [13], [14], [15], against the source texts). Not found and corrected: (1) the supporting quotation of [13] ("-4.4 meV/In-percentage"; the source reads "−4.4 meV/In%"); (2) the quotation from [14] with "Gamma" for "Γ"; (3) B-02's summary quoting "constrain an effective geometry" (the paper has "constrain an effective confinement geometry"); (4) "two components were insufficient" in 05_methods.md and the synthesis (the paper has "Two ES components were insufficient"). The rest of the unmatched strings are ellipsis quotations, the review's own wording in quotation marks, or run-record text.

Locations (page numbers as printed): wrong and corrected in the registry and the blocks: A-05 (p. 2, not 3); C-03 (p. 5, not 6); D-01 (Sec. I, p. 1, not 2); D-04 (p. 1-2). In the review text: the multi-carrier discussion is on p. 6 and 8, not 7 (D-04, F-05, 05_methods Topic 1); "10 electron states span about 60 meV / 18 hole states within about 10 meV" is on p. 5, not 6 (00_extraction.md). All other claim locations were checked against the page text and are right.

## 4. Consistency

`build_claims.py` builds `claims.json` from the registry and the blocks, so block and `claims.json` cannot differ. Compared by script with Appendix A of the synthesis (34 rows) and the headline table in section 9: verdict, severity, confidence and tier all agree for every claim, the counts line (20 Supported, 12 Partially Supported, 2 Unsupported; 3 Major, 11 Minor, 0 Critical) agrees with `claims.json`, and the headline table's seven rows carry the same verdicts. Headline rule: D-01, D-04 and F-01 are Partially Supported and Major; no headline claim breaks the rule. No difference was found between the blocks, the synthesis and `claims.json`. The only block changed after the first build is E-01 (summary line), and `claims.json` was re-built.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Major; headline) | "Principal" dispersions only: the abstract and Sec. IV say so, and Sec. IV states that the match is "least precise for the ascending branch". The field dependence has no free parameter beyond the rigid offsets, the lowest branch agrees within 2.5 meV and the GS within 0.3 meV, and the 25 meV splitting is reproduced. | Yes: D-01 block ("strongest reading"), I-1. The review grants the lower and middle branches and the GS shift, and says the splitting is mass-set. My fresh crops give the same 0.5, 2.0, 2.4 meV and 20.5-25.0 meV. | none | The only passage that answers part of it is Sec. IV, p. 6 ("least precise for the ascending branch"), which limits the ascending branch alone; it does not give a measure of agreement, uncertainties or a baseline. Severity by the rubric's test: the headline claim must be narrowed to a qualitative statement but survives, so Major |
| D-04 (Major; headline) | The abstract (p. 1) and conclusions (p. 8) word it as a property of the calculation ("whose calculated optical transitions ... with secondary contributions from closely spaced and mixed hole states"; "the transitions are accompanied by a dense manifold of closely spaced, mixed hole states"); Fig. 5b,c and Sec. III C (p. 6, "several transitions have comparable intensities" on the rising branch) show it, and [15] supports the dense spectrum. | Yes: the block's strongest reading is exactly this calculated-property form; the review notes that [15] is single-dot, field-free absorption. | none. Noted as wording-dependent: the registry text is the Sec. I sentence ("the principal experimental dispersions ... reflect ... hole states"), which attributes the contribution to the measured dispersions; read as the abstract words it, the claim would be a calculated property and Supported | None of the cited passages shows a hole signature in the magneto-PL data, which is the objection, so no lowering. Major kept (headline claim survives only as a calculated property) |
| F-01 (Major; headline) | The geometry is fixed by measured GS and ES energies and tested against the field data of three samples; the In trends are introduced by "Calculations further show" and hedged with "may". | Yes (I-2): the review limits the claim to the electron-shell structure at 0-3 % In. | none | Abstract (p. 1), sentence 4 labels the In trends as calculations; the closing sentence ("These findings establish an experimentally constrained description of the electronic structure") does not carry that limit. Major kept |
| B-02 (Supported; headline) | "Constrain", not "determine"; two measured energies of Sample C select a region in Fig. 4. | Yes (B-02, B-03): the claim is judged as worded; the missing range is in B-03/B-04. | none; kept Supported, Medium. The GS target band does not follow from the text (B-03), so the region is less well defined than drawn, but a constraint remains | Fig. 4a,b and p. 5 |
| E-01 (Supported; headline) | A calculation result shown in Fig. 4d and described on p. 5 ("more distinct shell-like groups"). | Yes. My re-read found one error in the review's evidence (the spread comparison); the corrected numbers still support the claim for the inter-group gaps and the overall spread, and not for spacing within a group. | evidence corrected; verdict Supported kept (a strict reader could call "more widely spaced" only partly true, which would make it Major by the headline rule; judgement call, left Medium) | Fig. 4d and p. 5 |
| E-02 (Supported; headline) | Hedged ("may") and flagged ("may depend on the idealized geometry", p. 8); Figs. 3f, 4f show it. | Yes. | none; Supported kept | p. 8, "the details of this feature may depend on the idealized geometry" |
| F-08 (Supported; headline) | A design caution resting on the calculated hole trends. | Yes. Its "magnetic properties" half rests on unopened literature for other systems (F-11 is Unsupported). | block note added; Supported kept as a caution (Medium); judgement call | p. 8 ("suggests routes", "may") |

Headline-claim rule: the seven headline claims are B-02, D-01, D-04, E-01, E-02, F-01, F-08; the three that are Partially Supported are Major, as the rubric rule requires. Headline status of D-02 (Phase 3 changed it from headline to non-headline so that its stated-limitation severity, Minor, applies): kept as a judgement call; the abstract's "following distinct electron orbital families" is covered by D-01 and D-04, which are Major, and under the rule D-02 would also be Major, with no change to what the synthesis says. Supported verdicts of B-02, E-01, E-02 and F-08: none changed; E-01 and F-08 are the weakest and are flagged above.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Citation list incomplete (9 entries; sources named elsewhere had no entry) | `citations.json` written with 29 entries; Appendix B and header line of the synthesis redone | citations.json, 06_synthesis.md | all | no |
| 2 | Hogg et al. attached to "a stated criterion for the number of components"; the source says model comparison is beyond its scope | Narrowed to parameter uncertainties and alternative models; status corrected, error unsupported | 05_methods.md, 03_scrutiny/group_A.md, 01_checklist_and_references.md, 06_synthesis.md, citations.json | A-03 (no dependence) | no |
| 3 | Excitonic correction read from [13] Fig. 4b as "about 11-12 meV" | 12.1 meV at 15 nm, 10.4 meV at 17 nm | 03_scrutiny/group_B.md (B-01 check and summary), 04_references/ref_13.md | B-01 | no |
| 4 | Supporting quotation of [13] not verbatim ("In-percentage"); quotation of [14] with "Gamma" for "Γ" | made verbatim | 04_references/ref_13.md, ref_14.md | - | no |
| 5 | Fig. 4b readings at 34 x 31 nm ("\|lz\| = 1 about 33-37, lz = 0 about 35") 2-3 meV too high | \|lz\| = 1 about 31 and 34, lz = 0 about 34; "inside the band, the lowest at its edge" | 03_scrutiny/group_B.md | B-03 | no |
| 6 | B-02: summary misquoted the claim; the height range of "31 ± 4 nm" holds only when both ES branches are required | quotation corrected; rough-estimate caveat added; synthesis wording softened | 03_scrutiny/group_B.md, 06_synthesis.md | B-02 | no |
| 7 | E-01: span of the excited hole levels compared with different level sets at 0 % and 12 % ("unchanged") | like-for-like numbers; text and summary now say what grows (lowest pair separates, inter-group gaps, overall spread) and what does not (spacing within a group) | 03_scrutiny/group_E.md, 00_extraction.md, claims.json (summary) | E-01 | no (Supported kept) |
| 8 | Page locations wrong or imprecise (A-05, C-03, D-01, D-04; "p. 7" for the population discussion; Fig. 5 text values) | corrected | 02_claims_registry.md, 03_scrutiny/group_C.md, group_D.md, group_F.md, 05_methods.md, 00_extraction.md, claims.json | A-05, C-03, D-01, D-04 | no |
| 9 | "Two ES components were insufficient" quoted in lower case and shortened | quoted as in the paper | 05_methods.md, 06_synthesis.md | A-03 | no |
| 10 | Fig. 5a readings: grey GS lines "2 and 4" meV, offsets "2-4 meV"; Fig. 4c spans; B-06 width range of the 35-nm curve | re-read values put in | 03_scrutiny/group_C.md, group_E.md, group_B.md | C-01, C-03, E-05, B-06 | no |
| 11 | B-04 repeated the paper's attributions to [27, 28, 10, 29] as if they were findings; E-05 and ref_24 called [24] a study of "strongly strained" dots (not read) | attributions marked as the paper's; "strongly strained" marked as recall | 03_scrutiny/group_B.md, group_E.md, 04_references/ref_24.md | B-04, E-05 | no |
| 12 | [14]'s own best-matching cone (12 x 24 nm) not mentioned | added to ref_14.md and B-04 | 04_references/ref_14.md, 03_scrutiny/group_B.md | B-04 | no |
| 13 | F-08 block did not say that the "magnetic properties" half rests on unopened literature | note added | 03_scrutiny/group_F.md | F-08 | no |
| 14 | Synthesis did not mention that the introduction contains two versions of the same two sentences | Cosmetic point added to section 4 | 06_synthesis.md | - | no |

Final sweep: after the corrections, a search of every phase file (00 to 06) for Hogg and C-008 finds only the narrowed statement; a search for the old readings ("11-12 meV", "In-percentage", "33-37", "p. 7", "constrain an effective geometry", "two components were insufficient") finds no remaining use. No source marked as an error (C-008, in its earlier use) is still in use in its old form.

Not changed, for the record: the 350-word budget for non-headline blocks is exceeded by A-03, B-03, B-04 and D-02 (362 to 457 words); not a validator rule and not shortened.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: 25 of 29. None supports a Critical or Major finding or a Contradicted verdict (there are none of the latter two). Statements that mention them: P-22 to P-28 benchmark judgements (C-006, C-007, C-009), E-05's attribution to [24] (C-005), B-04's attributions to [10], [27], [28], [29] (C-013 to C-016), the AFM size "15 nm" cited to [5] (C-004, only as an inconsistency of the paper with itself), F-06 and F-11 background ([12], [31]-[36]), and the companion study [19] and documentation [22] (could not be reached).
