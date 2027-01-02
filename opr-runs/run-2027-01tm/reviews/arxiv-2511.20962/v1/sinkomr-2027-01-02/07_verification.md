# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-024 | Kumar, Joy and Date, Physica B 269, 356 (1999), ref. [48] | metadata | could not open | — | stays unverified; no verdict rests on it (B-06 says it could not be read) |

Valid: C-001 to C-023 (23 sources).

Record lookup (`verify_citations.py`): 24 of 24 entries in `citations.json` match; 66 of 66 reference DOIs match.

Supporting quotations: the 13 abstract-level quotations were fetched again from OpenAlex where the recorded URL is an OpenAlex record, and matched. Full-text quotations were matched against the arXiv texts; C-001, C-003 and C-010 did not match a plain search because of the two-column layout and were confirmed in reading-order text.

Contradicted verdicts resting on abstracts only (B-08, B-09): the abstracts do say what is attributed to them. B-09: the abstract of [12] names the a and b axes as two easy axes. B-08: the abstract of [52] reports reversal at 50 Oe and none above 1000 Oe, and the paper's data are at 2 kOe; [53] concerns tunnelling spin polarization. Both stay Contradicted, Minor, Medium. A reader could argue for Partially Supported on B-08, since negative zero-field-cooled magnetization has been reported at low field; no conclusion changes either way.

Figure 3d of Miyasato et al. was read again from the image: αxy at 140 K is about 0.18 of the plotted maximum (a single point near 60 K) and about 0.21 of the value near 80 K. The review's reading holds.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, I-4 | S = [V/(l_y ΔT)]·l_z | same | (V/l_y)/(ΔT/l_z); the plotted unit nV mm⁻¹ K⁻¹ is V/(l_y ΔT) | yes |
| C-06 | density 6.47 g/cm³; slab 0.07 emu/mm³ | 6.475; 0.071 | 236.69 g/mol ÷ N_A ÷ (3.93 Å)³; 11 emu/g × 6.47 ÷ 1000 | yes |
| C-06 | slab about 3 times the 10 nm film | 3.2 | 0.071 ÷ 0.022 | yes |
| A-04 | critical thickness below 1 nm at f = 0.049 | 0.74 nm | self-consistent solution of the block's formula | yes |
| A-04 | "only a few nm" at f = 1% | 9.2 nm | same formula | no; corrected |
| B-03 | shift of order millikelvin | 3 mK | (0.4/800)^(1/0.7) × 160 K | yes |
| C-02 | 18% and 65% of maximum at 140 and 100 K | 18%, 65% | pixel heights 85/476 and 311/476 | yes |
| D-08 | 55 K signal about 7% of 145 K | 7.4% | 5.5 ÷ 74 | yes |
| D-03 | coercivities differ by about 25% | 24% | (1.05 − 0.8) ÷ 1.05 | yes |
| D-04, D-05 | σxx about 10³–10⁴ S/cm | 1.2×10³ to 7×10³ | 1/ρ with ρ read from Fig. 1 (850, 400, 240, 140 µΩcm) | yes |

Values read from Figs. 1–4 that Critical and Major findings rest on (peak heights, 145 K and 55 K amplitudes, coercivities, the sign of the 800 nm zero-field-cooled curve) were checked against the figure images and agree within the stated reading uncertainty.

## 3. Quotations

All 40 claim texts were matched by `build_claims.py` against the reading-order text: 37 matched exactly. B-04, B-10 and C-09 did not; B-04 and C-09 were confirmed by hand (hyphenation at line ends). B-10 was confirmed by hand: its sentence runs across the page break between pp. 2 and 3. One paper quotation in the synthesis (I-1) was not verbatim and was corrected. One quotation attributed to [57] in C-02 used the paper's wording and was corrected.

## 4. Consistency

No difference in verdict, severity or confidence between the scrutiny blocks, the synthesis table and `claims.json` before the changes below; all three agree after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | Strain is known to change Berry curvature [13], and the samples expected to differ in anisotropy give different signals (pp. 1–2, 5) | yes | none | — |
| E-03 | The (111) films and the slab differ strongly | yes | none | — |
| E-04 | Literature in the introduction establishes orientation and strain effects (pp. 1–2) | yes | none | — |
| E-05 | ANE is an accepted Berry-curvature probe [59, 64] | yes | none | — |
| D-08 | The wording is hedged and the topological origin is said to need study (pp. 4–5) | partly: the conclusion (p. 5) goes on to claim a probe of topological effects | none | — |
| A-02 | Ref. [37] shows (111) growth on c-sapphire | yes | none | — |
| A-03 | Thick films normally relax | yes | none | — |
| A-04 | Films can stay coherent beyond the equilibrium thickness | partly | caveat added; estimate at 1% corrected | — |
| C-02 | The sentence is a side comparison; [57]'s text says the materials behave alike | the second point yes | severity lowered to Minor | abstract and conclusion (p. 5): neither uses the comparison with bulk αxy; the account of the slab's mechanism rests on Fig. 4a,b (p. 4), so every conclusion stands with the sentence removed |
| C-05 | Both films are on c-cut sapphire under the same 10 K, so their ratio is like for like (p. 1, Fig. 2) | no | answered in C-05 and I-4; severity kept, since the slab ratios and all coefficient values stay unknown | — |
| C-06 | Lower magnetization is one of three reasons offered; the pellet may be porous | partly | severity lowered to Minor; porosity answered in C-06 | p. 3 lists orientation averaging and grain-boundary scattering as further reasons, and neither the abstract nor the conclusion (p. 5) uses the magnetization reason |
| C-09 | The peak stands well above the signal at higher temperature, and films are near saturation at 140–145 K (Fig. 3a,b) | yes: the narrower statement keeps the peak | none; wording of the block corrected | — |
| D-02 | Amplitude depends on electronic structure and M | yes | none | — |
| D-04, D-05 | Skew scattering scales with M [1, 63] | yes | none | — |
| D-07 | Intrinsic terms can be nonlinear in M [64] | yes | none | — |
| D-10 | Orthorhombic films are uniaxial and trigonal films easy-plane in the literature (pp. 2–3) | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 rated Major though no conclusion rests on it | Minor; issue I-7 moved to the minor points | group_C, synthesis, claims.json | C-02 | no |
| 2 | C-06 rated Major though no conclusion rests on it | Minor; moved from I-4 to the minor points; full-density assumption stated | group_C, synthesis, claims.json | C-06 | no |
| 3 | A-04 said a 1% misfit gives a few nm | about 9 nm; equilibrium caveat added | group_A, synthesis | A-04 | no |
| 4 | Film-to-film comparison not weighed in C-05 | added | group_C, synthesis | C-05 | no |
| 5 | C-04 did not mention the loose resemblance in the 10 nm film | added; "clear scaling" still fails | group_C | C-04 | no |
| 6 | C-09 said the film loops "do not close at saturation" | reworded | group_C | C-09 | no |
| 7 | Two quotations not verbatim (see 3) | corrected | group_C, synthesis | C-02, E-01 | no |
| 8 | B-10 had no basis entry | C-007 added | group_B, claims.json | B-10 | no |
| 9 | Reading note for [57] listed findings loosely | findings named | ref_57 | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-024 (ref. [48]); no verdict or finding rests on it.
