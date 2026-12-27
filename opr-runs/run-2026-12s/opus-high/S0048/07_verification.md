# Verification log

Done in a fresh context: yes (a separate sub-agent that had the phase files but not the reasoning that produced them; its model was inherited from the session, so the `models` entry in `run.json` covers Phase 7 unchanged)
Web access: yes

Mechanical checks run first: `verify_citations.py` on `citations.json` (16 entries: 16 `matches`, no correction or retraction notice on any record; the "title not found" remarks for C-002, C-006, C-011, C-013, C-014 come from subscripts and markup in the record titles, and the titles agree when compared by hand). Then `build_claims.py --paper paper_plain.txt --write` (57 claims; 50 exact, 4 matched as words only, 3 not found; 0 problems).

## 1. Sources

Fifteen sources were cited in phases 1–6 (C-001 to C-015). One more was added in this phase: C-016, the DOI record behind the paper's ref. [7], on which the synthesis's cosmetic point about that reference rests. No source was found to be in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Budniak et al., Small 16, 1905924 (2020) [ref 30] | abstract | could not open (closed access; the abstract does not address the cited points) | — | kept as unverified; D-08 and E-02 stay Cannot Evaluate |
| C-006 | Nguyen et al., J. Mater. Chem. C 12, 12468 (2024) [ref 40] | abstract | could not open (one-sentence abstract) | — | kept as unverified; no verdict rests on it |
| C-016 | Fang et al., Science Bulletin 60, 156 (2015), doi:10.1007/s11434-014-0628-4 | metadata | record only (no abstract available) | — | kept as unverified; it supports only a cosmetic point about ref. [7]'s printed authors, which the record itself settles |

Valid: C-001, C-003, C-004, C-005, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015 (13 sources).

Checked in the source text in this phase (the sources behind Critical or Major findings): C-001 (Fąs et al., full text: the 140 K minimum, "primarily of structural origin", the X1 behaviour and the X4 field slope), C-003 (Kim et al., full text: "dominant below 100 K", "P is negligible above 150 K", the ≈ 10 meV barrier, ≈ 32 meV and B7 at 256.6 cm⁻¹, the 5 meV 0-0 shift), C-004 (Baral et al., full text: "remain ferromagnetically correlated to 100 K", correlation length zero by 200 K), C-011 (Calder et al.: exchange constants and the Hamiltonian), C-012 (Mugiraneza and Hallas: the Curie–Weiss quotation), C-015 (Buccoliero et al.: abstract; a supporting quotation was added, since Phase 4 recorded none). For the abstract-level sources C-005, C-007, C-008, C-009, C-010, C-013 and C-014, the recorded quotation was found in the abstracts fetched from OpenAlex, and each supports the statement the review attaches to it.

Two descriptions were sharpened, though neither source was in error (Corrections 3 and 4).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-07, Methods Topic 7 (Critical) | interface shift 5–40 cm⁻¹ | 5–40 cm⁻¹ | film ≈ 96 nm ≈ 100 layers; 0.1 × 100/2 = 5; 0.4 × 100/1 = 40 | yes |
| D-04, D-09, Methods Topic 5 (Critical, Major) | ΔQ must grow ≈ 1.8× | 1.79 | S ∝ ΔQ²; √(0.8/0.25) = √3.2 = 1.79 | yes |
| D-05, Methods Topic 5 (Major) | spacings at 40 K: 33.4, 34.5, 28.9 meV | 33.5, 34.5, 28.9 meV | centres re-read from Fig. 5(b) at 300 dpi: 912, 935, 960, 982 nm → 1.3595, 1.3260, 1.2915, 1.2626 eV (E = 1239.84/λ) | yes |
| D-06 (Major) | 29 meV = 233.9 cm⁻¹; A4 26.8, B4 28.9, B5 32.0, A5 33.5 meV | 233.9 cm⁻¹; 26.8, 28.9, 32.0, 33.5 meV | 29/0.123984 = 233.9; 216 × 0.123984 = 26.8; 233 → 28.9; 258 → 32.0; 270 → 33.5 (low-temperature frequencies) | yes |
| D-03 (Major) | S = 0.27–0.38 at 200–300 K | 0.24–0.38 | Fig. 5(f) re-read: 0.27 (200 K), 0.34, 0.38, 0.24 (300 K) | no; corrected (Correction 5) |
| D-03 (Major) | step between 140 and 170 K | between 140 and 170 K | last high point at 139 ± 3 K by its pixel position on the axis (150 K and 180 K ticks 62 px apart at 300 dpi); next point at 170 K | yes |
| A-04, A-05, Methods Topic 4 (Major) | C_g ≈ 5.3 × 10⁻⁴; μ_eff ≈ 0.94 μ_B; ×17 | 5.27 × 10⁻⁴; 0.944 μ_B; 16.8 | (300 − 63)/4.5 × 10⁵; × 211.2 g/mol = 0.111; √(8 × 0.111) = 0.944; 1.875/0.111 = 16.8 | yes |
| A-05, Methods Topic 4 (Major) | mean-field θ_CW ≈ +83 to +98 K | 83.4 and 98.2 K | Σ zJ = 2.96 + 2.09 + 2(0.51) − 2(0.16) = 5.75 meV (6.77 with four J3); θ = S(S+1)/3 × Σ zJ = 1.25 × 5.75 meV = 7.19 meV = 83.4 K; 1.25 × 6.77 = 8.46 meV = 98.2 K | yes, given the stated coordination numbers. If the sums in [25]'s Hamiltonian count each bond twice, θ halves to ≈ 42–49 K. A note was added to Methods Topic 4; the argument uses the +63 K read from the paper's own inset |
| B-09 (Contradicted) | \|λ\|S² = 3.09 (A3), 0.24 (B1), 0.56 (B3), 0.14 (B4), 1.69 (A11) | 3.09, 0.236, 0.563, 0.135, 1.69 | 2.25 × 1.375, 0.105, 0.25, 0.06, 0.75 (Table 1); Fig. S6 re-read at 4 K: A3 ≈ 3.75–3.9, B1 −0.31, B3 −0.62, B4 ≈ −0.18 | yes |
| B-05, Methods Topic 2 (random) | Γ(300)/Γ(0) = 9.7 (B1), 3.7 (B4) | 9.7, 3.7 | 1 + 2/(e^x − 1), x = ħω/2kT; B1 ω ≈ 86 cm⁻¹: x = 0.207 → 9.7; B4 ω ≈ 233: x = 0.559 → 3.67 | yes |
| Methods Topic 5 (random) | Bose factor 0.06 (120 K), 0.16 (170 K) | 0.064, 0.16 | 1/(e^(29/10.34) − 1); 1/(e^(29/14.65) − 1) | yes |
| F-05 (Critical), values read off Fig. 8 | widths at 10–40 K: 104 cm⁻¹ 1.12–1.20 (isolated) vs 0.92–1.23 (overlap); 90 cm⁻¹ 1.93–2.07 vs 1.70–2.45; fit Γ(0) 1.12 / 0.87 and ≈ 2.0 / ≈ 1.2 | same | Fig. 8(a–d) re-read at 300 dpi | yes. The largest pointwise difference below 110 K is ≈ 0.2 cm⁻¹ (104 cm⁻¹ mode at 50 K: 1.09 vs 1.28), so "within ≈ 0.1 cm⁻¹" became "within ≈ 0.1–0.2 cm⁻¹" (Correction 7) |
| F-04 (Major), values read off Fig. 7 | 27 cm⁻¹: 27.75 vs 27.71 at 10 K; 104 cm⁻¹: 105.28 vs 105.21; departures "≈ 1σ" | 27.75 vs 27.70; 105.28 vs 105.21. The 104 cm⁻¹ departure at 10–20 K (≈ −0.1 to −0.13) is several times its plotted error bars (± 0.02–0.03), but as large as the departures at 70 and 90 K | Fig. 7(a, c, d, f) re-read at 300 dpi | values yes; "≈ 1σ" wrong for the 104 cm⁻¹ mode, corrected (Correction 6) |
| B-04 (Critical), values read off Fig. S5 | B5 −0.2 to −0.35; A4 ≈ −0.2; A10 ≈ −0.15; A5, B7, A2 on their baselines | B5 ≈ −0.25 to −0.3; A4 ≈ −0.2; A10 ≈ −0.15, within its ≈ ± 0.25 error bar; A5, B7, A2 within ≈ 0.1 | Fig. S5 re-read at 300 dpi | yes, except that A10 is not a significant departure; corrected (Correction 1) |
| B-03 (Major), values read off Fig. S6 | Δω ≈ 0 at ≥ 120 K for every mode | A3 ≈ +0.4 at 120 K, inside a scatter of −0.55 to +0.6 at 140–300 K | Fig. S6 (A3) re-read | yes, within the scatter; wording made explicit (Correction 8) |

## 3. Quotations

All 57 claim texts were matched mechanically against `paper_plain.txt`: 50 exact, 4 as words only (D-02, D-03, F-01, F-08; the numbers and symbols were checked by hand against the PDF text: "𝑆 = 𝐼0−1 ⁄𝐼0−0", "at~T*", "26.7 cm-1 compared to 26.4 cm-1", "In₂Se₃"), and 3 not found. The three were checked by hand. B-08: verbatim; the extraction joins "Temperature-dependent" across a line break. E-07: verbatim, on p. 22, where the PDF breaks "L-" / "edge" across lines. C-05: verbatim, p. 15, with "T-independent" broken across lines. The quotations from the paper inside the blocks of the Critical findings were also checked: the p. 14 restatement in B-04, "only phonon modes involving CrS6 octahedral vibration showed strong changes at T*", and the Table S1 assignments quoted in B-04. B-04 had shortened A2's assignment to "In-plane Cr-S translation" and B7's to "Cr-S stretching"; the full texts are "In-plane Cr-S translation, in-plane P-S translation" and "Out of phase Cr-S stretching, Out-of-phase Cr-S stretching", and they are now quoted in full (Correction 1). Every quotation and location found was correct.

## 4. Consistency

`claims.json` was built from the registry and the blocks by `build_claims.py --write`, which reported 0 problems. A script compared the Appendix A table of `06_synthesis.md` with `claims.json`, claim by claim, for tier, verdict, severity and confidence: no differences in all 57 claims. The 17 headline claims in `claims.json` are those in Section 9 of the synthesis. The counts in Appendix A (16 Supported, 22 Partially Supported, 14 Unsupported, 3 Contradicted, 2 Cannot Evaluate; 5 Critical, 18 Major, 18 Minor) match the rebuilt `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 (Critical) | The sentence names only A8 and A9 as the PS₄ examples, and these do deviate only at TN. | partly, in B-04 ("holds for the six modes chosen"). Now answered explicitly in I-1: the p. 5 inference and the p. 14 restatement are about classes of modes, and B5 and A4 are PS₄ modes by Table S1 | answered with evidence; A10 dropped as evidence (within its error bar) | — (re-rated: the CrS₆-only locus, the purpose of a headline claim, has no narrower form that its evidence supports: Critical) |
| D-04 (Critical) | The claim only says "suggests"; vibronic structure and a higher S do appear below T*, and [31] itself infers a displaced 2Eg minimum. | yes, in D-04 (change of emitting state, D-02 fit-model change); the [31] context is now stated | answered with evidence (wording of the [31] quotation corrected) | — (Critical kept: no narrower form about electron–phonon coupling stands; the observation itself is D-01) |
| F-05 (Critical) | "Deviation from anharmonicity" is defined against the fit, and the overlap data do lie above their fit below T*. | yes, in F-05: the isolated widths are the same point by point, so the gap comes from the fits; confirmed by re-reading Fig. 8 | none (wording "≈ 0.1" → "≈ 0.1–0.2 cm⁻¹") | — |
| F-06 (Critical) | The isolated control is flat (F-03), and the overlap region differs at RT (F-01) and at low T (F-04). | yes, in F-02, F-04, F-06: low-T frequencies equal the isolated ones; departures within the scatter; CrPS₄ layer not measured; no control stack | none | — |
| F-07 (Critical) | as F-06 | yes, in F-07 (rests on F-06; dilution estimate) | none | — |
| A-05 (Major) | Short-range correlations do exist above TN, so the departure does indicate them. | yes, in A-05: their existence is accepted; what fails is an onset at T* | none | — |
| B-03 (Major) | With a 20 K grid, an onset between 100 and 120 K is consistent with "~120 K". | yes, in B-03 ("not resolved above 100 K"); but at 120 K all residuals are within the scatter (Fig. S6), so "below ~130 K" is not shown | none (headline in narrower form: Major by rule) | — |
| B-05 (Major) | The two PS₄ modes shown in Fig. 3 do deviate only near TN. | yes, in the strongest reading of B-05 | none | — |
| B-07 (Major) | No new modes plus the b-axis anomaly of [29] show an isostructural distortion. | yes, in B-07 (the isostructural lattice change is accepted; its CrS₆ locus is not shown) | none | — |
| B-08 (Major) | [29]'s structural calculation fails for the A3-type line, so A3's anomaly is magnetic. | partly ("most plausibly for A3"); now stated with the [29] passage in B-08 and I-4 | answered with evidence (strengthens A3 only; the spin and lattice terms of the other modes are still not separated, and the onset is ≈ 90–100 K) | — |
| C-02, C-03 (Major) | The plateau and the photocurrent decrease are where T* is. | yes, in C-02 and C-03 (plateau ≈ 115–150 K; no photocurrent point between 100 and 150 K) | none | — |
| D-02 (Major) | I(0-1)/I(0-0) is the standard estimate of S. | yes, in D-02 (valid only where a series is resolved; the 300 K Gaussians are 86 meV apart) | none | — |
| D-03 (Major) | S does change sharply near T*. | yes, in D-03 (the step is at 140–170 K and coincides with the emitting-state crossover) | none (number corrected) | — |
| D-05, D-06 (Major) | The Fig. 5 caption gives ≈ 29 meV, which matches B4. | yes, in D-05 and D-06 (40 K spacings 33.5, 34.5, 28.9 meV, re-read; four modes within range) | none | — |
| D-09 (Major) | The ΔQ mechanism is offered as an explanation, not as a measurement. | yes, in D-09 (as an explanation it needs a ≈ 1.8× ΔQ change, and no structural datum is given) | none | — |
| E-07 (Major) | XAS is presented as corroboration, and the paper states that the LT temperature was not measured (p. 22). | partly; the conclusion still says "confirms", so the stated limitation is ignored and the rule capping such findings at Minor does not apply | none | — |
| E-09, E-10, E-11, E-12 (Major) | Short-range correlations above TN are established, as the review accepts. | yes, in each block (first link accepted; the CrS₆ and electron–phonon links and a common T* are not shown) | none | — |
| F-04 (Major) | The 104 cm⁻¹ mode's low-T departure is several error bars. | not before Phase 7; now answered in F-04: it equals the departures at 70 and 90 K, and the 10 K frequency equals the isolated layer's | answered with evidence | — |

Re-rated on the rubric's tests alone, every Critical and Major finding keeps its severity. No severity or verdict was changed. B-09 (Contradicted, Minor) was also tested. The strongest reply is that a misprinted spin factor, S(S+1) instead of S², would remove the inconsistency. Nothing in the paper indicates it (p. 6 prints S² and "S=3/2"), so the verdict stands on the equation as printed, and the alternative is now recorded in B-09.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 counted A10 (≈ −0.15) as a PS₄ departure although it lies within its plotted error bar, and called A2 a CrS₆ mode with its assignment shortened (Table S1: "In-plane Cr-S translation, in-plane P-S translation") | the contrast now rests on B5 and A4 against A5 and B7; A10 is noted as not significant; A2 is noted as mixed; assignments are quoted in full | 03_scrutiny/group_B.md; 06_synthesis.md (I-1) | B-04 | no |
| 2 | B-04 stated the X4 field-slope range of [29] as 5–150 K | 6–150 K, as in the source | 03_scrutiny/group_B.md; 04_references/ref_29.md | B-04 | no |
| 3 | "primarily of structural origin" [29] was applied to all shifts above TN; the source excludes the X1 (A3-type) line | the exception is stated | 03_scrutiny/group_B.md (B-08); 06_synthesis.md (I-4); 04_references/ref_29.md | B-08, B-10 | no |
| 4 | [31]'s "hardly affected by … electron-lattice interaction" was quoted without its context (the 5 meV thermal shift of the 0-0 peak) | context added; the D-04 argument is stated to rest on the emitting-state change | 03_scrutiny/group_D.md (D-04); 06_synthesis.md (I-2) | D-04 | no |
| 5 | S at 200–300 K given as 0.27–0.38; the 300 K point is 0.24 | 0.24–0.38 | 03_scrutiny/group_D.md (D-03); 00_extraction.md | D-03 | no |
| 6 | F-04 called the low-temperature In₂Se₃ departures "≈ 1σ"; for the 104 cm⁻¹ mode they exceed the plotted error bars, but not the scatter about the fit at 70–90 K | reworded to "within the scatter about the fits"; Summary lines of F-04 and F-08 changed accordingly | 03_scrutiny/group_F.md (F-04, F-08); 06_synthesis.md (I-3, Section 9 row F-04) | F-04, F-08 | no |
| 7 | F-05: "coincide within ≈ 0.1 cm⁻¹" (the largest gap below 110 K is ≈ 0.2 cm⁻¹, at 50 K) | "within ≈ 0.1–0.2 cm⁻¹ (one to two error bars)" | 03_scrutiny/group_F.md | F-05 | no |
| 8 | B-03/I-4: "Δω ≈ 0 at ≥ 120 K for every mode" (A3 is +0.4 at 120 K) | "≈ 0 within the scatter", with the A3 values | 03_scrutiny/group_B.md; 06_synthesis.md (I-4) | B-03 | no |
| 9 | Methods Topic 4 did not say that the mean-field θ_CW depends on the bond-counting convention of [25]'s Hamiltonian | note added | 05_methods.md | A-05 | no |
| 10 | The cosmetic point on ref. [7] rested on a record not listed among the sources; C-015 had no supporting quotation | C-016 added (unverified, record only); C-015 quotation added | citations.json; 06_synthesis.md (Section 6, Appendix B) | — | no |

`claims.json` was rebuilt after these edits (the Summary lines of F-04 and F-08 changed).

Final sweep: no source was marked as an error, so no phase file can still be using one. A search of every phase file for the corrected statements ("5 to 150 K", "≈ 1σ", "0.27–0.38") found no remaining instance, except "≈ 1σ" for the 27 cm⁻¹ mode in F-04, where it is correct.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-002 (Budniak et al. [30]): D-08 and E-02, both Cannot Evaluate (Minor); the synthesis says so in Section 4 and Appendix C.
- C-006 (Nguyen et al. [40]): no verdict rests on it; it is listed as not checked for what it reports above TN.
- C-016 (DOI record behind ref. [7]): only the cosmetic point that ref. [7]'s printed authors do not match its record. The record lookup itself settles that point, but no abstract or full text was opened.
