# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the downloaded sources, but not the reasoning that produced them)
Web access: yes (limited: arxiv.org, export.arxiv.org and api.crossref.org reachable; publisher sites mdpi.com, journals.iucr.org, nature.com and wiley.com refused)

## 1. Sources

Collection: every C-0nn id in phases 1–6 (C-001 to C-009), plus five paper references that the review leans on or names without a citation id: [54] (ordering protocol "established", 05_methods and synthesis §2), [33] (benchmark for P-27, D-04), [17] and [27] (benchmark for P-28, F-01) and [39] (correction notice, Phase 1 and synthesis §6). These received C-010 to C-014. `verify_citations.py` on `citations.json`: 14 of 14 records match (authors, year, title, venue); one notice, the correction on [39].

Sources opened in this phase: C-001 ([21], arXiv full text; every quotation used in B-01, C-01, C-07 and the synthesis found verbatim, including "there is no portion of the sample which looks exactly like a MSFR", "a large number of possible MSFRs which would converge on a minimum of the objective function", "the large degeneracy of possible solutions", "hysteresis-like effects can impact the fidelity", and the 5.8° range of its phantoms); C-003 ([65], full text; the bulk-DMI tube quotation behind G-02 Contradicted found verbatim, line-break hyphen aside); C-004 ([66], full text; decay quotation found, and the statement in G-01 that a skyrmionium was imaged in the FeGe plate checked: "A skyrmionium is imaged as a bright circular halo surrounding a dark spot"); C-002 ([55], full text; Fig. 7 caption quotation found); C-005, C-006, C-007, C-009 (Crossref abstracts fetched again; each recorded quotation is in the abstract). C-008 ([43]): Phase 4 had only its record; this phase reached its Crossref abstract. C-010 and C-012 were reached as arXiv abstracts (1810.07631v1, 1402.1721v1, journal references matching), C-011 and C-013 as Crossref abstracts.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Tang et al., Nat. Nanotechnol. 16, 1086 (2021) [39] | metadata | could not open | — | keep: cited only for the correction notice on its record, which the record lookup confirms; stays unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013 (13 sources). C-008 is valid for what the review uses it for (a bulk cubic-helimagnet calculation the paper credits); its abstract does not mention skyrmioniums, and the review now says so (G-02, F-07, ref_43, synthesis §6). No source was misattributed, unsupported or nonexistent.

## 2. Numbers

Major findings and the two Contradicted verdicts, then five others (A-04, C-03, C-06, E-01 / Topic 5, Ewald term).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, C-01, I-1: depth constraint at ±10° | qz ≤ 9.0 µm⁻¹; ≈ 0.35 µm | 9.03 µm⁻¹; 0.348 µm | 0.0052 Å⁻¹ × sin 10° = 0.0052 × 0.17365 = 9.03 × 10⁻⁴ Å⁻¹ = 9.03 µm⁻¹; π / 9.03 = 0.348 µm | yes |
| B-01, synthesis §7: ±5° axis | 0.69 µm | 0.693 µm | 0.0052 × sin 5° = 4.53 × 10⁻⁴ Å⁻¹ = 4.53 µm⁻¹; π / 4.53 = 0.693 µm | yes |
| B-01: detector edge | 211 µm⁻¹ ≈ 4 q0; 85 nm | 211 µm⁻¹; 4.06 q0; 85.6 nm | 64 × 3.3 = 211.2 µm⁻¹; 211.2 / 52 = 4.06; 211.2 × 0.17365 = 36.7 µm⁻¹; π / 36.7 = 0.0856 µm | yes |
| B-01, C-01, I-1: skyrmions per slice | ≈ 210 | 213 | 1.90² = 3.61 µm²; cell = (√3/2) × 0.140² = 0.01697 µm²; 3.61 / 0.01697 = 212.7 | yes |
| B-01, I-1: skyrmions per layer in the beam | ≈ 7 × 10⁸ | 7.4 × 10⁸ | 4 mm diameter aperture (Supp. p. 11): π × (2000 µm)² = 1.257 × 10⁷ µm²; / 0.01697 = 7.4 × 10⁸ | yes |
| C-01, I-1: 72 nm height in voxels | ≈ 5 voxels | 4.8 | 72 / 14.87 = 4.84 | yes |
| D-02, I-2: mean regional |Q| (Supp. Table I) | 0.195, 0.136, 0.033, 0.140 | 0.195, 0.136, 0.0325, 0.140 | (0.26+0.15+0.31+0.30+0.22+0.13+0.14+0.05)/8 = 1.56/8; (0.04+0.08+0.20+0.03+0.33)/5 = 0.68/5; (0.04+0+0.07+0.02)/4 = 0.13/4; (0+0.32+0+0.38+0)/5 = 0.70/5 | yes |
| F-01, I-3: required change of Q | |ΔQ| = 4 | 4 | four Q = 1 discs → one annulus Q = 0: three disc mergers (4 → 1) and one ring closure (1 → 0); each needs one unpaired Bloch point | yes |
| F-01: net charge of the five defects in Fig. 3a | −1 | −1 | colours read from fig3.png: purple S⁺ (+1), red B⁻ (−1), red B⁻ (−1), green B⁺ (+1), orange S⁻ (−1); sum −1 (if the superscript is the sign, as F-01 assumes) | yes |
| A-02 (Contradicted): scale error if the wrong λ was used | 25 % | 25 % | 10 Å / 8 Å = 1.25 | yes |
| D-01, I-2: zeros per triple-q cell | 2 vortices, 3 antivortices (+ core) | same | critical points of f = Σ cos(qᵢ·r) on the torus: 1 maximum (+1), 2 minima (+1), 3 saddles (−1); 1 + 2 − 3 = 0 = Euler characteristic | yes |
| A-04 (random) | 14.87 nm; 1.90 µm; 7.62 µm | 14.875 nm; 1.904 µm; 7.616 µm | 2π / (3.3 µm⁻¹ × 128) = 6.2832 / 422.4; × 128; × 512 | yes |
| C-03 (random): lattice constant and period | 140 nm; 121 nm | 139.5 nm; 120.8 nm | 4π / (√3 × 0.0052 Å⁻¹) = 1395 Å; 2π / 0.0052 = 1208 Å | yes |
| C-06 (random): width ratio | ≈ 2.0 | 2.04 | 285 / 140 | yes |
| E-01, Topic 5 (random): LD and μ0Ms of the simulation | 32 nm; 1.26 T | 32.0 nm; 1.257 T | 4π × 10 pJ/m / 3.93 mJ/m² = 1.2566 × 10⁻¹⁰ / 3.93 × 10⁻³ = 3.20 × 10⁻⁸ m; 4π × 10⁻⁷ × 10⁶ A/m | yes |
| B-01 (random): Ewald-sphere term at 10 Å | ≈ 0.2 µm⁻¹ | 0.215 µm⁻¹ | k = 2π / 10 Å = 0.628 Å⁻¹; q0² / 2k = 2.704 × 10⁻⁵ / 1.257 = 2.15 × 10⁻⁵ Å⁻¹ | yes |

The only figure value a Major finding rests on (the five defects of Fig. 3a and their colours) was checked on the 300 dpi crop.

## 3. Quotations

All 34 claim texts were matched by `build_claims.py` against `paper_raw.txt`: 33 exact. F-04 was not found because the sentence runs across the page break between pp. 4 and 5 (the page number and the panel labels of Fig. 5 fall between "benign, but" and "rather actively"); checked by hand, it is verbatim and correctly located. All other quotations from the paper in 03_scrutiny, 04_references, 05_methods and 06_synthesis were matched by a normalized text search; every one was found (among them "displayed over a height of 72 nm", "a central wavelength of 10 Å", "for a wavelength of 8 Å", the p. 5 sentence on [65, 66], the p. 6 sentence on [43], and the G-04 sentence). Quotations from sources: those from [21], [55], [65] and [66] found in the preprint texts; those from [5], [51], [57] and [67] found in the Crossref abstracts. Nothing non-verbatim or mislocated was found.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py --write` (0 problems), and rebuilt after the corrections in section 6. A script compared Appendix A of the synthesis with `claims.json`: no difference in verdict, severity, confidence or tier. Every Major claim appears in exactly one issue heading of synthesis §3 (B-01, C-01, C-02, C-07, G-01 in I-1; D-03, F-02, F-04 in I-2; F-01 in I-3; G-04 in I-4), and no Minor claim does. No Critical finding: each headline claim keeps a narrower form that the paper's evidence supports (synthesis §9), so none meets the Critical test.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | The technique was validated on digital phantoms in [21], and the free-energy regularizer makes the reconstruction physical; "uninhibited" means bulk access without the surface limits of electron methods. | yes, in B-01 (the phantoms of [21] were at 5.8°, contained no skyrmioniums, and [21] itself calls the result non-unique and representative; checked in the [21] text) | none | — |
| C-01 | The reconstruction is constrained by the measured SANS and contains a Q ≈ 0 object that minimizes the same free energy; nothing requires a second technique. | yes, in C-01 and I-1 (the paper never states non-uniqueness, repeats, χ² or a phantom with skyrmioniums; searched the text for "unique", "phantom", "resolution": none apply) | none | — |
| C-02 | The disordered 0.025 T reconstruction contains these objects and the ordered one does not; that is what "reveal" means. | yes, in C-02 (one reconstruction per state; absence in one non-unique reconstruction is not absence in the sample) | none | — |
| C-07 | Fig. 3b–g show the merging sequence slice by slice; connectivity does not need depth labels. | yes, in C-07 (no depth coordinates, three dark domains in panel b, depth constraint ≈ 0.35 µm, recurrence not shown) | none | — |
| G-01 | Hopfions [5] are different objects, and [66] imaged skyrmioniums only in 2D in a thin plate; no bulk 3D reconstruction of Q = 0 bundles exists. | yes, in G-01 (priority is granted for bulk SANS reconstructions; the Major rests on C-01, not on [5] or [66]) | none | — |
| D-02 | The claim is about "ordered states with higher topological charge saturation (Fig. 5b)—those which more closely resemble ideal triangular skyrmion lattice arrangements"; the 0.035 T state lies near the phase boundary, which the supplement names as a separate factor. The data shown, all |Q| ≤ 0.07, agree with the claim, and so does lattice geometry. | no: the block said that one ordered state contradicts the trend | severity lowered (Major → Minor); verdict stays Partially Supported | p. 5 (the scope of the claim to near-ideal ordered lattices, Fig. 5b) and Supp. p. 15 ("(1) the more ordered the state and (2) the closer the state is in field to its maximal skyrmion formation value"); with 0.035 T outside the claim, the four selected 0.025 T regions support it and geometry (D-01) predicts it, so the conclusion stands once a selection rule and uncertainties are added. The flexibility of the two-factor rule bears on D-03, F-02 and F-04, which stay Major. |
| D-03 | The inverse relation follows qualitatively from the figures: disordered states have visibly fewer, distorted skyrmions. | yes, in D-03 (no total Q or saturation is reported for any state, so there is nothing to compare) | none | — |
| F-01 | MP/AMP pairs bound the bimeron segments in height; Q need not balance within a window that is not laterally closed. | yes, in F-01 (the bookkeeping and the closed-window assumption are stated; no per-slice Q or defect sign is given, so the paper does not show the balance either way) | none | — |
| F-02 | "Mediate" refers to the 3D, spatial transition along z, and Bloch points do sit at antivortex points where Q changes in depth. | yes, in F-02 (that narrower statement is what the review grants; the presence of the vortices is geometric and the bookkeeping is open) | none | — |
| F-04 | The supplement's observation that non-trivial vortices cluster where topology changes (Supp. p. 15) is the evidence for exchange. | yes, in F-04 (static, hand-picked regions; the clustering rule has two factors over four states) | none | — |
| G-04 | "Disorder" in this sentence means skyrmion-lattice disorder, which was tuned: disordered and ordered states were prepared and reconstructed at 0.025 T, and the paragraph it closes speaks of the transition between them. | no: the block and I-4 said that disorder was never varied | verdict lowered (Unsupported → Partially Supported); severity stays Major; confidence High → Medium | p. 3 (disordered and ordered states at 0.025 T, ordering by field rotation) and p. 6 ("transition from disordered skyrmion to ordered skyrmion states at 0.025 T"); a narrower claim survives (at 0.025 T the disordered-state reconstruction contains more distorted textures and Q = 0 structures than the ordered one), but "tunable" rests on one pair with one reconstruction each and "drives … dynamics" has no measurement, so the concluding statement must still be narrowed: Major. |

Severity re-rated on the rubric's tests alone for every Major finding: D-02 changed (above); the others keep Major, because each leaves a headline claim or a concluding statement to be narrowed or given evidence it lacks, and none is a limitation the paper states.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 said one ordered state contradicts the trend; the claim as written is scoped to near-ideal ordered lattices and the supplement places 0.035 T outside it | Internal evidence and summary revised; severity Major → Minor; D-02 removed from the I-2 heading and added to §4 | 03_scrutiny/group_D.md, 06_synthesis.md (§3 I-2, §4, Appendix A), claims.json | D-02 | no (severity only) |
| 2 | G-04 said disorder was never varied; lattice disorder was varied at 0.025 T, and the sentence most plausibly refers to it | Block rewritten; verdict Unsupported → Partially Supported, confidence High → Medium, blocked by F-04 and C-01; I-4 heading and text, Topic 6 of 05_methods and §7 of the synthesis revised | 03_scrutiny/group_G.md, 05_methods.md, 06_synthesis.md (§3 I-4, §7, Appendix A), claims.json | G-04 | yes |
| 3 | [43] was recorded as metadata only; its abstract is reachable through Crossref | Access raised to abstract, quotation added, status confirmed; noted that the abstract does not mention skyrmioniums | 04_references/ref_43.md, 03_scrutiny/group_G.md, 03_scrutiny/group_F.md, 06_synthesis.md (header, §6, Appendices B and C), citations.json | G-02, F-07 | no |
| 4 | [54], [33], [17], [27] and [39] were used without citation entries | Entries C-010 to C-014 added; abstracts of [54], [33], [17], [27] read and their uses tagged with the ids; [39] left unverified | 01_checklist_and_references.md, 03_scrutiny/group_D.md, 03_scrutiny/group_F.md, 05_methods.md, 06_synthesis.md (§2, §6, Appendices B and C), citations.json | D-04, F-01 | no |
| 5 | Appendix B carried "Statuses are provisional until Phase 7." | Line removed; Appendix B matches citations.json | 06_synthesis.md | — | no |

Final sweep: no source was marked as an error, so none remains in use; a search of every phase file for C-0nn ids found only ids present in citations.json.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 ([39], Tang et al. 2021), which supports only the statement in Phase 1 and synthesis §6 that its record carries a correction notice; no verdict rests on it. Sources read only as abstracts (C-005 to C-013) support the narrow statements attached to them; confidence on the claims that use them already reflects that.
