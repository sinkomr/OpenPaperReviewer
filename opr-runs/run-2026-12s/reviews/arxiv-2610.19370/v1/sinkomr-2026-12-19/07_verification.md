# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the review files and the paper, but not the reasoning behind them)
Web access: yes

Mechanical checks run first: `verify_citations.py` (8 matches, 4 mismatch, 4 no identifier before the check; the four mismatches C-001 to C-004 are only the arXiv posting year against the journal year, see citations.json), `build_claims.py --write` (34 of 36 claim texts exact; A-03 differs from the paper only by a reference superscript "32" inside the sentence; F-01 differs only by a line-break hyphen "even-/layer"; both checked by hand), then `validate_review.py`.

## 1. Sources

Opened by the checker: C-001, C-002, C-003, C-004 (arXiv PDFs, text extracted and searched), C-006 (arXiv abstract and PDF), C-005 (Crossref record with its abstract). That is 6 sources opened, all six of which carry a Major finding or a Contradicted-level basis. Record-only lookups added: C-009, C-012, C-014, C-016 (Crossref title search found a DOI for each; they stay unverified).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009, C-012, C-014, C-016 | records without an identifier in the draft | metadata | valid record found, not opened | none | identifiers and URLs added to citations.json; status stays unverified |
| C-007, C-008, C-010, C-011, C-013, C-015 | records matched by DOI | metadata | could not open (record only) | none | stay unverified; no verdict rests on them |

No source was found to be misattributed, unsupported or nonexistent.

Valid (opened, recorded quotation verbatim, supports the statement attached to it): C-001 (Fermi function: "direct photoemission probes only the occupied electronic states"), C-002 (photoemission intensity = spectral function x matrix elements x Fermi-Dirac; chemical-potential shift of +60 meV "measurable in photoemission"; no intensity above E_F), C-003 ("overall energy resolution better than 10 meV"; Fermi-Dirac cutoff included in the fit; chemical-potential shift), C-004 (T_C = 190 K; "nearly impossible to distinguish from a Peierls charge density wave"; condensate "in different bands ... rather than in different layers"), C-005 (abstract: "the two-dimensional limit for its 2 × 2 × 2 CDW order"), C-006 (abstract: lattice distortions "hamper the spontaneous formation of the exciton by introducing a CDW gap"; bulk ab initio study). 6 sources. C-005 and C-006 are confirmed at abstract level only; the statements the review attaches to them (bilayer as 2D limit of the 2 x 2 x 2 order; a CDW gap hampers exciton formation in bulk) are what the abstracts say.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, C-05, D-03 | 10-90 % Fermi width 4.394 k_B T, 2.197 k_B T | 4.394, 2.197 | 2 ln 9 = 4.3944; ln 9 = 2.1972 | yes |
| C-02 | 3.8 meV at 10 K | 3.79 meV | k_B T = 0.8617 meV x 4.394 | yes |
| C-05 | E10% thermal limit about +2 meV at 10 K | 1.89 meV | 2.197 x 0.8617 meV | yes |
| C-05 | k_B T = 0.86 meV; f(+0.1 eV) = exp(-116) at 10 K | 0.8617 meV; exp(-116.05) = 4.0e-51 | 0.1 eV / 0.8617 meV = 116.05 | yes |
| C-05 | f(+0.1 eV) = 0.02 at 300 K | 0.0205 | 1/(exp(0.1/0.025852)+1) | yes |
| D-03 (Fig. 3g legend) | dark line is 4.394 k_B T, light line 2.197 k_B T, labels interchanged | at 300 K (k_B T = 25.85 meV): 113.6 and 56.8 meV | dark dashed line ends near 113, light near 57 in the 500 dpi crop of Fig. 3g; legend calls dark "E10%", light "W" | yes (labels do look interchanged) |
| A-02 | 1L lattice constant recomputes to 3.514 Å | 3.514 Å | Eq. S2: (62.3 / 97.9) x sqrt(2) x 3.905 Å = 0.6364 x 5.5225 | yes; the printed 3.57 ± 0.03 Å is 0.056 Å (about 2 sigma) away. The other-thickness value 3.54 would need L_TiSe2 near 97.2, not 97.9 |
| E-02 | model k_F = sqrt(0.1) a^-1 = 0.089 Å^-1 | 0.0893 Å^-1 | SI p. 9 states momenta in units of a^-1 with a = 3.540 Å: 0.3162 / 3.54 | yes; measured k_F 0.25-0.3 Å^-1 (Fig. 3e,f captions: EDCs at M - 0.25 and M - 0.20 Å^-1), ratio about 3 |
| C-03, C-08 | width ratios 3.8, 4.1, 1.4 | 3.75, 4.08, 1.40 | 135/36, 147/36, 123/88 | yes (rounded) |
| C-05, D-04, Fig. 3g | E10%(2L) 10 K about +0.106 eV; W(2L) 141 meV at 10 K, 117 at 70 K, 123 at 230 K, 96 at 250 K, 108 at 300 K | read again: E10% 105, W 141, 117, 123, 96, 108 meV | 500 dpi crop of Fig. 3g, reading error about ±3 meV | yes |
| C-01, C-05 | 2L, 4L EDCs still 10-20 % of maximum at +0.14 eV; E10% near +0.11 eV; 135 and 147 meV arrows | seen | page 5, Fig. 2k, m at 300 dpi; the 10 % arrow ends at about +0.11 eV and the curve has not reached a flat baseline in the window | yes |
| E-02 | calculated VB apex about -0.33 eV (Fig. 4e) | about -0.3 eV | page 8 at 300 dpi; the apex of the bright band is at the -0.3 eV tick (±0.03) | yes within reading error; the ARPES panel is diffuse so the offset of "0.1-0.2 eV" stays a rough figure |
| E-02 | Fig. 4f window 0.9-1.15 Å^-1 | 0.9-1.15 | axis of Fig. 4f | yes |

The Major findings that rest on a plotted value (I-1: E10% at 10 K; I-3: apex and k_F) were looked at again as images; none changed.

## 3. Quotations

All 36 claim texts were matched against the paper text by `build_claims.py` (34 exact; A-03 and F-01 as explained above, both verbatim by hand). Locations of the claim texts for B-02, B-03, B-06, C-01, C-05, C-06, D-05, E-01 (Intro p. 3), E-03, E-05 were checked by page: all on the page given. E-02, E-04, F-01 and F-02 are in the abstract (page 1) and the cited Results or Conclusions pages. Twenty quotations from the paper and the SI used in the scrutiny blocks and the synthesis (for example "to account for the ARPES data", "we can not obtain the CDW gap", "the existence of the 4L holes and 6L islands", "is still lacking", "may need further evidences") were searched in the text: all found, except one: E-05 quoted the SI as "due to the broadening VB and CB"; the paper reads "due the broadening VB and CB resulted by the exciton". Corrected in group_E.md. Quotations from outside sources: all six recorded quotes verified (section 1). Not matched mechanically and not checked further: none that belong to Major findings.

## 4. Consistency

Verdict, severity, confidence and tier of all 36 claims were compared between the scrutiny blocks, the Appendix A table of 06_synthesis.md and claims.json (rebuilt from the blocks): no differences remain. The one change made in this phase (E-01) was applied in all three places. The headline table in section 9 of the synthesis is unaffected (E-01 is not a headline claim). Group E and the counts of verdicts in claims.json were updated: 18 Partially Supported, 11 Unsupported, 6 Supported, 1 Cannot Evaluate.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| I-1: B-06, C-05, C-06 (intensity above E_F) | The paper itself offers a second reading, a "chemical potential lift of the CB" predicted by the BCS-like theory [22, 25] (p. 6, Fig. 2n); the CB is the hybridized band of an exciton condensate with finite weight above E_F; and the odd-layer edge shows the same analyser gives a normal edge | yes: C-07 (the cited theory gives a rigid shift, which moves the CB against E_F, with the intensity above E_F still cut by f) and C-05 (f(+0.1 eV) = exp(-116); S3 panel label; no reference edge) | none | p. 6 of the paper and Fig. 2n (the "lift"); C-002 Sec. III (+60 meV shift, with the Fermi-Dirac factor in the intensity). The reply does not explain intensity at +0.11 eV at 10 K, so Major stands |
| B-03 (free holes) | "The holes residing on the VB top are all hybridized to low-energy electrons around the Fermi surface" (p. 9): the extra holes mean pairing-induced depletion, not free carriers; and the odd layers' "full-filling state of the VB indicates no free holes" (p. 4) | yes: the review notes the VB apex lies below E_F in all films and in the model, and the paper's own p. 4 sentence speaks of "free holes" | none | p. 4 ("formation of extra free holes"), p. 9; the abstract reads "extra holes (notched VB)". Major stands because the conclusion uses the holes as one of the two partners of the pair |
| B-06 (charge transfer) | Fig. 2n and the exciton picture show the weight moving to the CB at k ± Q | yes (hybridization moves weight, not charge; no pocket-area count) | none | p. 5 "charge conservation ... have to transfer"; p. 9 hybridization |
| D-05 (250 K = recombination) | The CDW is also present in 3L (Fig. 2d, folding arrow) yet 3L has no notch and no broad edge, so the CDW loss at 250 K cannot be the cause | partly: the review noted parity and the 2 x 2 x 2 stacking alternative but not this specific reply; now added to the D-05 and E-05 blocks | answered with evidence | SI part F and SI p. 7: CDW gap cannot be extracted for 2L and 4L, folded-band intensity not given by thickness; the 2 x 2 x 2 order (p. 2) has a two-layer period (SI p. 9: one layer along c per cell), so a parity-dependent CDW effect is not excluded by 3L. C-004: excitonic and CDW order "nearly impossible to distinguish" |
| E-01 | Eq. (S17) is the linearized mean-field instability criterion; Fig. S9 shows it satisfied at finite |Q| near k_F at kappa = 5; the exciton gap is then fixed by the LO ansatz | no (the block called it Unsupported although its own "strongest reading" states that the criterion is met) | verdict lowered: Unsupported to Partially Supported, confidence High to Medium; severity stays Major | SI part G2, Eq. (S17) and the Fig. S9 caption ("indicates that the instability occurs at a finite ordering wave vector |Q|"). The conclusion survives only in the narrower form: no gap equation, Delta_eff = 0.2 eV is an input, the CDW is not in the calculation, so "demonstrate formation ... on top of a CDW state" must be narrowed; E-02 and E-04 lean on it, so Major |
| E-02 | The SI is open about the phenomenological damping, and the comparison is called "comparable" and "good agreement", with the qualitative features (notch, broad CB) reproduced | yes (inputs listed; apex energy, k_F and window differ) | none | SI G4 ("to account for the ARPES data"; microscopic rate "beyond the scope") shows the limit is stated in the SI, but p. 9 ("confirms the scenario") and the abstract go on to ignore it, so the rubric's exception applies and Major stands |
| E-03 | The theory panel is A(k, w), not an intensity; the ARPES panel of Fig. 4f is dark above E_F, so the comparison is only about the broad CB | yes (no Fermi factor, input damping, unstructured image) | none | p. 9 "in accordance"; Fig. 4f; Major stands as part of the E-02 headline claim |
| E-04 | The model for the bilayer plus Fig. 4g is offered as a schematic; interlayer coupling is the only difference between 2L and 3L | yes (no 3L, 4L calculation; unpaired layer choice assumed; 2 x 2 x 2 alternative) | none | p. 10 ("for generic even layer cases ... the top layer would be left unpaired"), Fig. 4g |
| E-05 | The 1L overlay (Fig. 4c) and 3L (CDW folding, no broadening) show that a CDW only renormalizes bands; "In principle" marks it as a general statement | partly: 3L point added to the block (see D-05) | answered with evidence | Fig. 2d (3L folding), SI p. 7, C-002 (weight transfer from Gamma to backfolded bands); the 3L reply removes a thickness-independent CDW effect only, so Major (Medium) stands |
| F-01, F-02 | The paper cites the VT series, the folded-band loss and the model together, and the abstract states that direct observation "is still lacking" before claiming "direct evidences" of formation, i.e. spontaneous formation seen in ARPES | yes | none | Abstract sentences 2 and 7; p. 10 "clearly evidence". A single-particle spectrum read through a model is not a pair-specific probe; narrower form survives, so Major (not Critical) |

Severity re-rated on the rubric's tests alone for every Major finding (12 claims: B-03, B-06, C-05, C-06, D-05, E-01, E-02, E-03, E-04, E-05, F-01, F-02): each fails the Critical test (a narrower form of a headline claim stands: the parity-dependent spectral difference and its temperature dependence) and passes the Major test (a headline claim or substantial conclusion has to be narrowed or given evidence it lacks). None is a caveat the paper states and keeps to; the stated limits (SI G4 on the damping, "may suggest" for B-03, "may need further evidences" for BEC) are followed by conclusions that go beyond them, except D-06 and F-04, which are already Minor. No severity was changed. C-05 stays Unsupported, not Contradicted: the outside sources (C-001 to C-003) say photoemission intensity carries the Fermi factor but do not report the opposite of the paper's claim about a state above E_F, which is an inference.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 verdict Unsupported although its own strongest reading and the SI (Eq. S17, Fig. S9) show the finite-Q instability criterion satisfied | Partially Supported, confidence Medium, with the narrower statement and the passage | 03_scrutiny/group_E.md, 06_synthesis.md (Appendix A, I-3), claims.json | E-01 | yes: Unsupported to Partially Supported; severity Major unchanged |
| 2 | E-05 quote "due to the broadening VB and CB" | "due the broadening VB and CB" as in SI p. 7 | 03_scrutiny/group_E.md | E-05 | no |
| 3 | Defence reply from 3L (CDW without notch) not answered | Reply and answer added to the E-05 and D-05 blocks | 03_scrutiny/group_E.md, group_D.md | E-05, D-05 | no |
| 4 | C-009, C-012, C-014, C-016 had no identifier | DOI and URL added (record only, status unverified); notes on the arXiv-versus-journal year difference added to C-001 to C-004 | citations.json | none | no |
| 5 | Synthesis said [32] resolved only to a preprint record | Journal record noted | 06_synthesis.md | none | no |
| 6 | Group E verdict counts | 4 Partially Supported, 2 Unsupported | 03_scrutiny/group_E.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Chen 2016, [17]: thickness-dependent CDW, used in the checklist and references only), C-008 (Kaneko 2018, [34]: tight-binding model behind E-01 and E-02, marked unverified there), C-009 and C-010 ([35], [36]: damping argument behind E-02, E-03), C-011 ([16]: 1L CDW, B-04 and B-05), C-012 ([8]: D-06), C-013 ([30], [31]: A-01), C-014 ([32]: bulk lattice constant in A-03), C-015 (SI ref. 8, graphene drag: dielectric function remark, cosmetic), C-016 (SI ref. 9, bulk lattice constant 3.540 Å in A-02, A-03). No Contradicted verdict and no Critical severity exists; no Major finding rests on an unverified source (they rest on the paper and on C-001 to C-006, all opened).
