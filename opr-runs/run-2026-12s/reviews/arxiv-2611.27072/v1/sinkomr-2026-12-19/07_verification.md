# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 was done by a separate agent that had the phase files, the review folder and the paper text, and had not seen how the review was produced. Order followed: `verify_citations.py` on `citations.json`, then `build_claims.py --paper paper_raw.txt --write`, then reading, then repairs, then `build_claims.py --write` again, then `validate_review.py`.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Montgomery, J. Appl. Phys. 42, 2971 (1971) | metadata | could not open (record matches in Crossref; content not open access) | none | Stays `unverified`. Used only as a named benchmark for an ad hoc checklist item (P-28) and in the methods note on resistivity anisotropy (D-05, Minor). No verdict rests on it. |
| C-008 | Sheldrick, Acta Cryst. C 71, 3 (2015) | metadata | could not open (record matches in Crossref; the hosts that carry the open-access text were not reachable from this session) | none | Stays `unverified`. Used only for the remark that refinement practice follows SHELXL (methods Topic 2). No verdict rests on it. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-009, C-010, C-011 (9 sources). Access level per source is in `citations.json`.

Record lookup (`verify_citations.py`): 9 match, 2 differ in year only (C-004, C-005: arXiv year 2024, journal year 2025, as the review already noted). No correction or retraction notice was reported.

Sources re-opened in this phase (arXiv PDF text, searched and the passages read):

- **C-001** (2603.02835v2): ρxx 135 µΩ cm at 300 K to 12 µΩ cm at 4 K, "RRR ... of about 11"; MR "nearly 80% at 6 T and 3.5 K"; Table III RRR/MR (at 6 T, below 10 K): 5/15, 7.3/16, 8.9/45, 11/80 (plus two thin films, 1.7/0.1 and 4.3/1.25); "Clearly, higher-RRR samples exhibit larger MR."; Rietveld a = 4.12 Å; Sb self-flux Cr:Sb 45:55; hexagonal crystals up to 2 × 2.5 × 1 mm³. Every statement the review attributes to it is correct. One qualification added to the log, not changed in the review: its MR values are at 6 T, C-005's at 7 T, C-004's at 9 T, the paper's at 9 T; MR rises with field (C-001: MR ∝ B^1.58), so the lower values of the paper's CVT crystal are, if anything, understated against the 6-7 T literature values, and the argument on spread is not weakened.
- **C-002** (2502.02231v2): "almost coinciding resistivity values and similar residual resistivity ratios (RRR ≈ 3.7)"; low-field Hall coefficient negative for B ∥ c, positive for B in the plane, at all temperatures, defined by the low-field slope; Seebeck negative in plane, positive along c; TN about 703 K; 2% V doping removes the pattern; CVT crystals, hexagonal plates up to 1 mm thick and 5 mm wide. The quotation recorded in `ref_31.md` is verbatim. Confirmed.
- **C-004** (2409.14855): "can reach 27% at 10 K and 9 T"; Kohler's rule obeyed; Hall coefficient negative at low field and positive at high field at low temperature, "reproduced in multiple samples (supplementary Fig. S4)" (the supplement was not read); CVT with iodine, 1173 K / 973 K, 7 days. It reports no RRR. Confirmed.
- **C-005** (2412.12263v1): TN = 712 K; ρxx(300 K) = 57.5 µΩ cm, ρxx(5 K) = 6.43 µΩ cm, RRR = 8.94 (57.5/6.43 = 8.942); MR 52.6% at 6 K and 7 T; nonlinear Hall resistivity from the multi-band structure, not an AHE; polycrystalline XRD a = 4.126(4), c = 5.469(3) Å (the lattice values quoted in the group B literature line). Confirmed.
- C-003 (2403.19233): quotation "exceeding 30% at low temperatures", Sn flux, four carrier types: confirmed against the PDF.
- C-009, C-011: arXiv abstracts re-read (0.6 eV; 0.93 eV). C-010: abstract and the introduction of the full text read; the introduction states "The spin-splitting is as large as 1200 meV" (see section 6, change 8). C-006: Crossref abstract re-read; the quotation in the review lacked the word "intermetallic" (section 6, change 1). The neutron-diffraction attribution of claim C-03 to [37] could not be checked; C-03's Supported rests on C-002 and C-005 (full text), which both state the moment direction along c and TN, so it does not depend on C-006.
- Major findings E-05, F-10, G-01, G-02, G-03, G-04 lean on C-001, C-002, C-004, C-005 and on the paper; all four are confirmed at full text. The Contradicted verdict B-06 rests on the paper only (Table I, p. 3, against Sec. II, p. 2; both viewed in the page image), not on an outside source.

## 2. Numbers

Values read from figures were re-read from 300 dpi crops of pp. 3, 7, 8, 9 and the 200 dpi p. 14: Fig. 4 (RRR labels 6.4/6.7, 4.0/2.6, 6.3/6.7; ρ(300 K) 70/58, 136/95, 66/125 µΩ cm; ρ(1.8 K) 11/9, 34/37, 10.5/18.5), Fig. 5(a)-(f) (1.8 K, 9 T: 20, 6.3, 20, 15.8, 3.6, 17%; Fig. 5(b) 10 K: 8.5%), Fig. 6 (ρyx at 300 K and 9 T: −0.42, −0.55, −0.32 µΩ cm; ρxz: +0.43, +0.55, +0.43), Fig. 7 (RRR 10.8; ρ(300 K) ≈ 68; MR ≈ 90% at 9 T). Table I shows 250.00 for the CVT temperature. All agree with `00_extraction.md`.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, E-05, F-07, G-01 (Major) | RRR factor within Sb flux 1.6-1.7 | 1.61-1.69 | 10.8/6.7 = 1.61; 10.8/6.4 = 1.69 | yes |
| same | MR factor within Sb flux 5.6 | 5.6 (4.5 against the 20% of the other geometry) | 90/16 = 5.63; 90/20 = 4.5 | yes (same-geometry comparison is 90/16) |
| I-1, E-05, E-04 | RRR factor Bi flux against Sb flux 1.6-2.6 | 1.60 (I ∥ a), 2.58 (I ∥ c) | 6.4/4.0 = 1.60; 6.7/2.6 = 2.58 | yes |
| same | MR factor 3.2-4.4 | 3.17, 4.44 | 20/6.3 = 3.17; 16/3.6 = 4.44 | yes |
| same, "as large as" | within-route spread as large as between-route | RRR: within 1.6, between 2.6 (I ∥ c); MR: within 5.6, between 4.4 (I ∥ c) | same geometry only (I ∥ c) | partly: "as large as" holds for MR, not for RRR; wording changed to "of the same order" with both numbers given (section 6, change 4) |
| D-03 | RRR 4.0, 2.6 (Bi flux) | 4.0, 2.57 | 136/34 = 4.00; 95/37 = 2.57 | yes |
| F-06 | RRR 10.8 | 10.8 | 68/6.3 = 10.79 | yes |
| E-05 | Bi-flux ρ0 two to four times the others | 2.0-4.1 | 34/11 = 3.1; 37/9 = 4.1; 34/10.5 = 3.2; 37/18.5 = 2.0 | yes |
| I-1 | Bi-flux ρ(300 K) about twice the other crystals | 1.9-2.1 | 136/70 = 1.94; 136/66 = 2.06 | yes |
| G-02, F-10, I-1 (CVT of other labs) | RRR 3.7-8.9, MR 17-52% / "factors 2-3 and 2" | RRR factor 2.4; MR 27-52.6% elsewhere (17-20% here), factor 2.6-3.1 | 8.94/3.7 = 2.42; 52.6/20 = 2.6; 52.6/17 = 3.1 | no: factors were misstated and the MR range mixed this paper's own crystal into "other laboratories"; corrected (section 6, changes 3, 5) |
| B-02 | a spread < 0.06%; c spread about 0.67% | 0.056%; 0.667% | (4.1171−4.1148)/4.1148; (5.4527−5.4166)/5.4166 | yes |
| B-02 | c differences 11σ and 37σ | 11.2σ; 37.4σ | 0.0174/√(0.0004²+0.0015²); 0.0187/√(0.0003²+0.0004²) | yes |
| B-01 | Sb-Cr 2.7377, 2.7345, 2.7401; Cr-Cr = c/2 | 2.73768, 2.73452, 2.74015; 2.7170, 2.7083, 2.72635 | √(a²/3 + c²/16); c/2 | yes |
| B-04 | SAED within 1.3σ, −1.5σ, 2.3σ | 1.32, −1.49, 2.29 | (4.13−4.1168)/√(0.01²+0.0001²), etc. | yes |
| F-03, F-04, 05_methods | nH recomputed within 5% of Table III | −2.1% to +2.3% (individual values: 1.338, 1.021, 1.756, 1.307, 1.021, 1.307 ×10²² against 1.330, 1.043, 1.783, 1.344, 1.032, 1.277) | n = B/(e ρ) with B = 9 T and ρ = 0.42, 0.55, 0.32 (yx); 0.43, 0.55, 0.43 (xz) µΩ cm | yes |
| F-04 | CVT/Sb-flux nH ratio 1.34; 0.5 carriers per Cr | 1.34; 0.52 | 1.783/1.330; 1.3×10²² / 2.5×10²² (Cr per cm³ from V = 79.76 Å³, 2 Cr per cell) | yes |
| D-05 | ρzz/ρxx 0.83, 0.70, 1.9; CVT ρzz 2.2 times Sb-flux ρzz | 0.83, 0.70, 1.89; 2.16 | 58/70; 95/136; 125/66; 125/58 | yes |
| E-02 | "within about 5%" | 6.3% (17 against 16) | 17/16 = 1.0625 | no: changed to "about 6%" (section 6, change 6) |
| ref_30 | RRR 8.94 | 8.94 | 57.5/6.43 | yes |
| B-06 / 250 K and 120 K | Table I 250.00 K for CVT; Sec. II 120 K | 250.00 K and 120 K in the page images | read on p. 3 and p. 2 | yes |

## 3. Quotations

Every claim text in `claims.json` (44) was matched mechanically against `paper_raw.txt`: 36 exact. The eight the script could not find were checked by hand against the paper text and the page images: A-03, B-06, D-02, D-03 and F-03 are verbatim (the mismatch is a symbol or line-break effect; they match after normalising spaces and punctuation); C-05, F-02 and F-06 are verbatim but broken by an interleaved figure caption, table or page break (C-05 "po-" / "tentially"; F-02 "pos-" / "itive", Table III between; F-06 p. 8-9). All eight locations are correct. A second pass matched every other quotation of the paper (and of the sources) inside the phase files, scrutiny blocks, references and synthesis against the paper text and the opened sources; the non-matches were: G-01's paraphrase in quotation marks "establish reproducibility" (the paper reads "establish the reproducibility"; corrected), and the C-006 abstract quotation missing "intermetallic" (corrected). The quotations by the claims on p. 9 and p. 10 (G-04, "Our results distinguish ...", Conclusion, p. 10) were located on the page images. Page numbers are the printed ones.

## 4. Consistency

All 44 claims have the same verdict, severity, confidence and tier in the scrutiny blocks, in Appendix A of `06_synthesis.md` and in `claims.json` after the rebuild (checked by a script over the table rows). The Group summaries were updated for the changed verdict (F-10). The registry/block headline flags agree (12 headline claims; the headline rule holds: every headline claim judged Partially Supported is Major).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-05 (headline, Partially Supported, Major) | The abstract sentence reports an observation on the Bi-flux crystals, measured in two geometries; p. 9 says "most samples exhibit behavior similar to that presented in Figs. 4, 5, and 3", so the Sb-flux route is reproducible, only "a subset" differs, and the Bi-flux difference is therefore a route effect. | Partly (the review did not quote "most samples"). | Answered with evidence: the p. 9 passage added to the E-05 block and the I-1 text; within-route and between-route numbers restated like for like. Verdict and severity kept: a headline claim that holds only for the crystal measured is Partially Supported and so Major by the rubric's headline rule. | The paper gives neither the number of Bi-flux crystals nor the size of the Sb-flux subset (Sec. II, p. 3; Sec. III C, pp. 8-9), so it cannot show that the one Bi-flux crystal represents its route; Fig. 7 (p. 14) shows MR 90% against 16% within Sb flux. The re-rated severity by the rubric's test (a headline claim must be narrowed to the crystal measured, and survives in that form) is Major. |
| F-10 (non-headline, was Unsupported, Major) | Fig. 7 and p. 9 ("sensitive not only to the growth method but also to sample-to-sample variations within a given growth technique") themselves show that the transport magnitude depends on the crystal grown, so "growth-dependent scattering" is shown. | Partly | Verdict lowered from Unsupported to Partially Supported; severity Major kept. | p. 9, last sentence of the Fig. 7 paragraph, and Fig. 7 (p. 14): magnitudes differ between crystals from different growth runs, which supports a broad "depends on growth"; it does not show that the route sets the magnitude, so the statement must still be narrowed (a substantial conclusion, Major). |
| G-01 (headline, Partially Supported, Major) | p. 9: "the characteristic directional Hall response is reproduced across all three growth methods, despite differences in residual resistivity and magnetoresistance magnitude"; Conclusion: "qualitatively reproduced". | yes, in the G-01 block ("Defence from the paper") | none | The same p. 9 and Conclusion (p. 10) passages narrow the claim to the Hall sign pattern; the abstract states reproducibility of "anisotropic magnetotransport" without that qualifier and the resistivity anisotropy reverses between routes (Fig. 4; p. 7), so the headline sentence must be narrowed: Major. |
| G-02 (headline, Partially Supported, Major) | The authors hedge: "potentially reflecting differences in defect concentrations" (p. 9) and state the sample-to-sample variation themselves. | yes, in the G-02 block | none | The abstract and conclusion (pp. 1, 10) state the sensitivity to growth conditions without the p. 9 hedge; Fig. 7 gives within-route variation of the same order. Major. |
| G-03 (headline, Partially Supported, Major) | p. 2: the guide is based on "desired crystal morphology, orientation, and transport characteristics"; the habit, size and orientation of the three recipes are given (Sec. II, Fig. 1). | yes (the review keeps the morphology and orientation part as established) | none | The transport part rests on one crystal per route and on conditions not equivalent between routes (Sec. II, pp. 2-3; Fig. 8, FIB device for Bi flux); no yield or spread is given. Major by the headline rule. |
| G-04 (non-headline, Partially Supported, Major) | p. 9, last paragraph, sorts the features that are shared across the three crystals from those that differ. | yes, in the G-04 block | none | The sorting is by differences between single crystals; Fig. 7 (p. 14) shows the "growth-sensitive" features varying within Sb flux, so the sentence in the Conclusion (p. 10) must be narrowed: Major (a restatement of G-02's evidence; kept because the sentence itself is a stated conclusion). |
| B-06 (non-headline, Contradicted, Minor) | A typing slip in the table: "250.00" has a different number format and "T = 120 K" is stated for "single crystal grown by each method" (Sec. II, p. 2). | yes (the block says that one of the two entries is wrong) | none | Table I, p. 3, is the paper's own data and disagrees with p. 2 for one crystal of three, so "Contradicted" has a checkable basis; the effect on conclusions is limited to the c-axis comparison (B-03), so Minor. |

Other severities were re-rated by the rubric's tests only and left unchanged: no Critical finding exists (no headline claim fails entirely: the Hall sign pattern, the morphologies and the structure stand as written); the Minor findings leave every conclusion standing after a correction or caveat.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The abstract quotation for [37] left out the word "intermetallic". | Quotation made verbatim. | `04_references/ref_37.md`; `citations.json` (C-006) | C-03 (background only) | no |
| 2 | G-01 put "establish reproducibility" in quotation marks; the paper reads "establish the reproducibility". | Quotation made verbatim. | `03_scrutiny/group_G.md` | G-01 | no |
| 3 | G-02 gave "factors of 2-3 and 2" for RRR and MR among CVT crystals; the values 3.7-8.94 and 17/27/52.6% give 2.4 and 2.6-3.1. | Numbers corrected. | `03_scrutiny/group_G.md` | G-02 | no |
| 4 | "As large as" for the within-route against between-route spread: in the like-for-like I ∥ c geometry, RRR is 1.6 within against 2.6 between, MR 5.6 within against 4.4 between. | Reworded to "of the same order" with both numbers in the E-05, F-07, G-02 blocks, the methods note (Topic 1), and I-1 and the summary of the synthesis. | `03_scrutiny/group_E.md`, `group_F.md`, `group_G.md`, `05_methods.md`, `06_synthesis.md` | E-05, F-07, G-02, G-01 | no |
| 5 | I-1 said "Other laboratories' CVT crystals alone span ... MR 17-53%"; 17-20% is this paper's own CVT crystal (the others give 27-53%); F-10 gave 52% where 52.6% rounds to 53%. | Reworded; MR field values differ between sources (6, 7, 9 T) and are noted in section 1. | `06_synthesis.md`, `03_scrutiny/group_F.md` | I-1, F-10 | no |
| 6 | The review did not state that the paper says most Sb-flux samples resemble Figs. 3-5; E-02 "within about 5%" was 6.3%. | Passage quoted in E-02 and E-05 (defence); "about 6%" in E-02 and the synthesis. | `03_scrutiny/group_E.md`, `06_synthesis.md` | E-02, E-05 | no |
| 7 | F-10 judged Unsupported although Fig. 7 and p. 9 show that magnitudes differ between crystals from different growth runs (defence pass). | F-10 changed to Partially Supported (Major kept); block, group summary, synthesis I-1 text and Appendix A updated. | `03_scrutiny/group_F.md`, `06_synthesis.md`, `claims.json` | F-10 | yes (Unsupported to Partially Supported; severity Major unchanged) |
| 8 | [17] was recorded as "could not be checked beyond the abstract"; its full text states a spin splitting "as large as 1200 meV". | Ref. [17] opened; H-01 block, ref_17, registry, synthesis (minor points, sections 6 and Appendix B/C) updated; H-01 confidence Low to Medium; C-010 `confirmed`, access `full_text`, citation verdict Supports in part; synthesis line on partial verification now names three abstract-level sources. | `03_scrutiny/group_H.md`, `04_references/ref_17.md`, `02_claims_registry.md`, `06_synthesis.md`, `citations.json`, `claims.json` | H-01 | confidence only (Low to Medium); verdict Partially Supported and severity Minor unchanged |
| 9 | `claims.json` was stale. | Rebuilt from the registry and the blocks with `build_claims.py --write` (44 claims; 28 Supported, 13 Partially Supported, 2 Unsupported, 1 Contradicted; 6 Major, 10 Minor). | `claims.json` | all | see 7 |
| 10 | No `citations.json`. | Written with C-001 to C-011. | `citations.json` | all citing claims | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none of the 11 sources is an error), no remaining "Unsupported" for F-10, no remaining "as large as", "2-3 and 2" or "could not be checked beyond the abstract" in the phase files.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Montgomery 1971; the named benchmark for contact-independent anisotropy measurement, methods Topic 4 and D-05 Minor) and C-008 (Sheldrick 2015; "refinement practice follows SHELXL", methods Topic 2). No verdict, severity or Major finding rests on either. Used at abstract level only: C-006 (the temperature dependence of CrSb lattice parameters; B-03, B-06 notes), C-009 and C-011 (H-01). Not opened: [35], [36], [38], [18], [20], [25]-[27], [23] and all background references; the supplementary figure of C-004 (replication of the Hall features); the journal versions of C-002, C-004, C-005.

Model of this phase: Claude Sonnet 5.5 (claude-sonnet-5-5), as stated by the environment; no reasoning-effort setting is visible to this agent.
