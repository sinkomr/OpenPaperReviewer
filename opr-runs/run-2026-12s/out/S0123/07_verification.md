# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 was done by a separate agent that was given the phase files, the review folder and the paper, and none of the reasoning that produced the review. Sources were opened through Crossref, OpenAlex (abstracts) and arxiv.org (Cocker et al., full text; Prokofiev et al., v1 preprint). Publisher pages were not tried (blocked by bot checks, per the task); the Cambridge and HKUST repository copies were refused by the network proxy.

## 1. Sources

All twenty entries of `citations.json` have a record that matches Crossref (`verify_citations.py`: 20 matches; C-020 carries a published addendum, which does not concern the abstract used). Entries C-016 to C-020 were added in Phase 7: they are named in Phases 1–6 (C-06, C-08, G-04, C-07, Topic 10) without a citation entry.

Only sources whose result is error or could not open are listed.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Scholz et al. 2019 | abstract | error (statement) | unsupported | D-07 and I-1 had taken "carrier densities larger than 5×10¹⁸ cm⁻³" in the abstract as the range of Scholz's own data; the phrase refers to the bimolecular mechanism suggested earlier. Reworded: Scholz's range is the paper's 10¹⁹–10²⁰ cm⁻³ (unverified); the verdict of D-07 stands on the paper's own 65× ratio. k₃ = (2.3 ± 0.6)×10⁻²⁹ cm⁶ s⁻¹ and the third-order conclusion are confirmed. |
| C-003 | Liu, Xiang, Zhou 2025 | abstract | error (statement) | other | Phases 3–6 called 1.44×10¹⁷ W m⁻³ K⁻¹ "the bulk value of a simulation at 6.9×10²¹ cm⁻³". The abstract gives it as the "bulk counterpart value" of a polycrystalline simulation with 6.9×10²¹ cm⁻³ carriers and does not state the concentration of the bulk case. Reworded in C-01, C-05, ref_47, synthesis. |
| C-011 | Sakata et al. 1997 | abstract | error (statement) | unsupported | Phases 3–6 said the abstract shows electron and hole drift mobilities differ. It says only that their ratio was determined. The ambipolar argument in F-02 now rests, for that point, on recollection and is marked so. |
| C-012 | Ferlauto et al. 2002 | abstract | error (statement) | unsupported | The Phase 1 benchmark for P-31 said E_t-type parameters are "matching points" of the expression; the abstract does not say so. Reworded: E_t is the joining energy by the paper's own Eq. (1d). |
| C-013 | Hack et al. 1982 | abstract | error (statement) | other | G-05 called the ≈ 210 nm length "trap-limited ambipolar"; the abstract gives a zero-field minority-carrier diffusion length from collection efficiency. Reworded. |
| C-019 | Wang et al. 2019 | abstract | could not confirm | — | The abstract gives no a-Si:H mobility values, so the paper's use of it as a mobility source is neither confirmed nor refuted. No verdict rests on it. Status unverified. |

Not confirmed beyond the abstract (they remain statements about the abstract): Esser's value B = (6 ± 0.5)×10⁻⁹ cm³ s⁻¹ and ~20 ps window (C-001); Scholz's 10¹⁹–10²⁰ cm⁻³ and ~100 ps ranges (C-002); the full text of Atta-Fynn et al. (C-004) and of the journal version of Prokofiev et al. (C-016).

Quotations were checked against the abstract text retrieved in this run for all of C-001 to C-018 and C-020 (substring match after normalizing typography); Cocker's quotation was matched in the arXiv full text.

Valid (the source says what the review attaches to it, at the access level given in `citations.json`): C-001, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-014, C-015, C-016, C-017, C-018, C-020 (14 sources). Corrected after the statement was reworded: C-002, C-003, C-011, C-012, C-013 (5). Unverified: C-019 (1).

New finding from opening C-016: the abstract of the second source for τ_pl gives a 1–10 ps optical-phonon decay time for Si nanocrystals, so C-06 changed from Cannot Evaluate to Partially Supported (see section 6).

## 2. Numbers

Recomputed in this run (python, standard constants). Items marked * are those that Major findings or Contradicted verdicts rest on; the last five rows are the random sample of others.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| *C-09 / I-2: C_S at 5 ps | ≈ 0 at 5 ps, −0.4 only near 100 ps | C_S(5 ps) ≈ 0.0, (10) −0.06, (20) −0.18, (30) −0.26, (50) −0.34, ≈ −0.4 from ≈ 100 ps | Fig. 6a re-read by pixel extraction at 600 dpi (±0.1 K): ΔT_p = 3.17, ΔT_l ≈ 0 at 5 ps; ΔT_p,norm = (T_p − T_l)/3.17; C_S = −0.4(1 − ΔT_p,norm); e.g. 10 ps: (2.89 − 0.20)/3.17 = 0.85 → −0.06. Depth of Fig. 6a not stated; normalization may be per depth. | yes (the review's 0.97 vs 1.0) |
| *F-06 (Contradicted, Minor): N at 200 nm in Fig. 6c | ≈ 0.95×10¹⁸ at 1 ps, decreasing; contrast ≈ 7 | 0.58 → 0.81 → 1.03 → 0.42 ×10¹⁸ at 1, 10, 100, 1000 ps; contrast 7.0/0.58 = 12 | Fig. 6c re-read at 600 and 1200 dpi, axis calibrated on the 0/1/3/5/7 ticks (±0.1×10¹⁸). Q_abs(205 nm) = 0.33×10⁻³ nm⁻¹ (Fig. 2d) vs 6.1×10⁻³ at the surface = 18× lower. Independent reproduction of Eq. (4a) (2 nm mesh, Table II, D(t) from Fig. 6b): 0.54, 0.87, 0.95, 0.35×10¹⁸ at 205 nm; surface 6.9, 4.2, 1.49, 0.37×10¹⁸ vs 7.0, 4.2, 1.55, 0.4 read from the figure; D = 0 gives 0.44 → 0.40 (no rise). | **no — review wrong; verdict changed to Supported** |
| *F-02 / F-01 / I-3: contrast max/min at 100 ps | D = 0: 3.25; D(t): 1.64; D = 0.026 cm² s⁻¹: 1.70; D = 5×10⁻⁴: 2.86 | 3.78; 1.64; 1.66; 3.39 | same reproduction (table in group_F.md). Mean density from 1 to 100 ps with D(t): 3.07 → 1.26 = 2.44 (paper 2.4); surface 6.9 → 1.49 = 4.6 (Fig. 6c 4.5; paper ∼4). | D(t) and constant-D values agree within 2%; D = 0 and the illustrative value are 16–18% higher (within the stated 10–20%). Review's table replaced. |
| *C-05: C_e vs a carrier gas | 130–300× | 124–293× (C_e = 4×10⁴) or 134–316× (4.32×10⁴) | C_e = 0.3 ps × 1.44×10¹⁷ = 4.32×10⁴ J m⁻³ K⁻¹; 3k_BN = 3 × 1.381×10⁻²³ × 7.8×10²⁴ = 323 J m⁻³ K⁻¹ and 137 at 3.3×10¹⁸. | yes |
| *C-05: ΔT_e at surface | ≈ 20 K | 21 K | (2.384 − 1.7185) eV × 7.99×10¹⁸ cm⁻³ / 4×10⁴ J m⁻³ K⁻¹ = 8.5×10⁵ / 4×10⁴ | yes (reworded "same order as" 12–15 K) |
| *C-05 / I-2: excess energy per pair | "0.33 eV per carrier pair" | 0.67 eV per pair (0.33 eV per carrier); 3k_BT = 0.666 eV → 2.6×10³ K | 2.384 − 1.7185 = 0.6655 eV; 0.6655 × 1.602×10⁻¹⁹ / (3 × 1.381×10⁻²³) = 2576 K | label wrong, conclusion unchanged; corrected |
| *D-01 / I-1: fluence definition | B × 1.44, C × 2.1 | 1.443; 2.08 | energy / (π d²/4) = I₀/ln 2 = 1.443 I₀ for a Gaussian beam; B ∝ 1/N → 1.44; C ∝ 1/N² → 1.443² = 2.08 | yes (an "if"; the definition is not stated) |
| *D-04 N* range | 4×10¹⁷ to 1.8×10¹⁸ | 4.0×10¹⁷ to 1.8×10¹⁸; N* = 8.67×10¹⁷ | 0.8×10⁻⁹/2.0×10⁻²⁷; 1.8×10⁻⁹/1.0×10⁻²⁷; 1.3×10⁻⁹/1.5×10⁻²⁷ | yes |
| *D-06 / D-07: ratio to Scholz | 65; ≈ 70× at 7×10¹⁸ and 10¹⁹ | 65.2; 73 (7×10¹⁸), 71 (10¹⁹) | 1.5×10⁻²⁷/2.3×10⁻²⁹; (BN + CN²)/(2.3×10⁻²⁹ N²): 8.26×10¹⁰/1.13×10⁹; 1.63×10¹¹/2.30×10⁹ | yes; 10¹⁹ is an extrapolation of this paper's law and Scholz's density range is unverified (reworded) |
| *D-05: B ratio, effective second-order coefficient | 4.6×; 2.7× | 4.62; 2.72 | 6×10⁻⁹/1.3×10⁻⁹; (1.3×10⁻⁹·10¹⁹ + 1.5×10⁻²⁷·10³⁸)/10¹⁹ = 1.63×10⁻⁸ vs 6×10⁻⁹ | yes |
| *C-04: BN at the lowest density | 1.3×10⁸ s⁻¹ ≫ A = 10⁵ s⁻¹ | 1.30×10⁸ | 1.3×10⁻⁹ × 10¹⁷ | yes |
| *C-08: D at the mobility bounds; T_e ceiling | 2.5 and 18.5 nm² ps⁻¹; 12.6 K | 2.54 and 18.56; 12.6 K | μ k_BT/e at 295 K: 1 × 0.02542 cm² s⁻¹ = 2.54 nm² ps⁻¹; 7.3 × 0.02542 → 18.56; (7.3 − 1)/0.5 | yes |
| *E-01: Fermi factor in Eq. (7) | ≈ 1 (exp(−15.7) ≈ 10⁻⁷) | exp(−(2.8 − 2.384)/0.02542) = 7.8×10⁻⁸ at 520 nm; 3.4×10⁻⁶ at 500 nm | 1/(exp[(ħω − E_F)/k_BT] + 1) | yes |
| *D-02: τ_c at the surface | 10 ps at 7.8×10¹⁸ | 9.4 ps at 8.0×10¹⁸ (Q_abs(0) = 6.1×10⁻³), 9.9 ps at 7.8×10¹⁸, 12 ps at 7.0×10¹⁸ | 1/(10⁵ + 1.3×10⁻⁹N + 1.5×10⁻²⁷N²); N₀(0) = 50×10⁻⁶ J cm⁻²/3.82×10⁻¹⁹ J × 6.1×10⁴ cm⁻¹ = 7.99×10¹⁸ | yes; A-06 and D-02 used 8.0 and 7.8 inconsistently; D-02 now states both |
| *A-06 / G-01: Q_abs contrast | "6:1 surface-to-minimum" | surface/minimum = 6.5 (146 nm), 18 (204 nm), 3.0 (88 nm); minima at 88, 146, 204 nm (review: 85, 145, 215) | pixel extraction of the Fig. 2d fill at 600 dpi, 4 nm steps | **no — corrected** (no verdict changes) |
| Random: spot areas | 4.65×10⁻³ and 3.23×10⁻⁵ cm² | 4.655×10⁻³; 3.227×10⁻⁵ | π/4 (767 μm)²/cos 7°; π/4 (63 μm)²/cos 15° | yes |
| Random: pump uniformity over the probe (C-03) | 0.995 | 0.9953 | exp(−4 ln2 (31.5/767)²) | yes |
| Random: thermal diffusion length, 2 ns (E-05) | ≈ 80 nm | 82.7 nm | α = 1.6/1.87×10⁶ = 8.56×10⁻⁷ m² s⁻¹; √(4αt), t = 2×10⁻⁹ s | yes |
| Random: L_D at 2 ns (F-04) | 88 nm | 88.4 nm | τ_c = 1/(1.3×10⁻⁹·2×10¹⁷ + 1.5×10⁻²⁷·(2×10¹⁷)²) = 3.1 ns; √(2.5 nm² ps⁻¹ × 3125 ps) | yes |
| Random: mean N₀ (A-06) | 3.4×10¹⁸ vs 3.3×10¹⁸ | 3.37×10¹⁸ (A = 0.6); 3.18×10¹⁸ from the digitized Q_abs | Φ/E_s × 0.6/233 nm; mean of the digitized profile | yes |

Figure reads that a Major finding or a Contradicted verdict rests on were re-done from crops (Fig. 6a, 6c, 2d at 600–1200 dpi; Fig. 5f at 400 dpi; SM Fig. S6 at 300 dpi). Fig. 5f (0.44 vs 0.34×10⁻² at 610 nm; 0.38 vs 0.34 at 820 nm) and Fig. S6 (peak ≈ 12 vs 9×10⁻³ at 845 nm at 1 ps; 7.2 vs 5.2×10⁻³ at 100 ps) agree with the reads in E-02.

## 3. Quotations

`build_claims.py --paper paper_raw.txt`: of 46 claim texts, 39 matched exactly, 3 matched only with numbers and symbols ignored (C-02, D-06, F-04) and 4 were not found (B-01, C-05, C-06, D-08). All seven were checked by hand against `paper_raw.txt` and `supp.txt`: C-02 ("we determine B and C using a set of transient optical measurements over which the fluence is varied from 12.5 to 50 µJ · cm−2"), D-06 ("(2.3 ± 0.6) × 10−29 cm6 s−1 at carrier densities of 1019 – 1020 cm−3 , approximately 65 times lower than ours") and F-04 (L_D = √(Dτ_c), the root sign lost in extraction) are verbatim apart from symbol extraction; B-01 and D-08 are verbatim apart from a line-break hyphen ("single-wavelength" is "singlewavelength" in the extraction) and a break before "relative to the ground state"; C-05 and C-06 are quoted from the Supplemental Material (p.2), not the main text, which the paper text file does not contain, and are verbatim there. Locations were checked for the Major and Contradicted claims (C-01 p.6; C-02 p.6; C-04 p.6; C-09 p.7; D-01 Conclusions p.9; D-04, D-07 p.9 and Abstract; D-08 p.8 (checked in the page-split layout text: the sentence is on p.8, the mechanism sentence that follows on p.9); E-01 Conclusions p.9; F-02, F-07 Abstract; G-02 Abstract). Quotations from the SM in the scrutiny blocks ("although not explicitly measured or reported, was approximated"; the C_S formula; "was set to 1 × 10⁵ s⁻¹" on p.6) were matched.

## 4. Consistency

Compared across the scrutiny blocks, Appendix A of the synthesis and `claims.json` (built by `build_claims.py --write` from the registry and the blocks, then compared with Appendix A): before Phase 7 no claim differed. After the Phase 7 changes all 46 agree. The synthesis text outside Appendix A also carried the old values (I-2, §4, §9); those were corrected as listed in section 6. Header row "Citation verification" was `all` and is now `partial`, consistent with `citations.json` (one source unverified).

## 5. Defence pass

Severity re-rated on the rubric's tests alone for each of the 14 claims that were Major (and for the Contradicted ones). A headline claim judged Partially Supported is Major by the rubric rule; the headline flags were checked against the abstract and Conclusions and kept.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Contradicted, was Major) | The sentence refers to the Eq. (4) transport and thermal inputs, which the SM lists with sources; the one without a source (C_e) is stated as approximated, A is stated as set, and the spectral amplitudes are introduced as fitted where they appear. | partly (the review listed the spectral amplitudes as Eq. (4) parameters) | severity lowered to Minor; verdict kept (C_e, a, C_p and A are not previously reported, which p.6 and the SM themselves show) | SM II.A p.2 ("although not explicitly measured or reported, was approximated"); p.6 Sec. III C ("was set to 1 × 10⁵ s⁻¹"); p.8 ("we determined from fitting"). After rewording every conclusion stands; the missing propagation of inputs into the ± of B and C is carried by D-01. |
| C-02 | B and C were fitted to the data of both films, which span ⟨N₀⟩ from 8.6×10¹⁷ to 3.3×10¹⁸ cm⁻³ (p.9; SM Figs. S2–S7), and ± ranges come from "both films" (p.6). | yes ("Strongest reading") | none (Major kept: the shown data are one fluence per film and the SM says a global fit "is beyond the scope of this initial study", SM p.3–4) | — |
| C-04 | A is negligible against BN by construction (BN = 1.3×10⁸ s⁻¹ at 10¹⁷ cm⁻³) and the paper states it is set; the long-delay data would show a large first-order loss. | yes | none (Major kept: Esser's abstract reports trapping dynamics below 5×10¹⁸ cm⁻³, and no fit with A free is shown; the long-delay argument is not in the paper) | — |
| C-05 | T_e is an "effective electron temperature" (p.6); C_e is stated as approximated; τ_ep is measured (0.2 ps); T_e only enters μ(T_e). | partly | severity lowered to Minor; verdict kept | p.6 ("described by an effective electron temperature (T_e)"); SM II.A p.2; F-02 reproduction: constant D (1.66) and D(t) (1.64) give the same 100 ps contrast, so no headline value depends on C_e. |
| C-08 | D(t) is defined through the Einstein relation with a T_e-dependent mobility, and the paper says so. | no | severity lowered to Minor; verdict kept | p.8: "We define the carrier diffusion coefficient D(t) using the Einstein relation [44], noting that it evolves with time since the mobility varies with the electronic temperature T_e"; D(t) is not among the Conclusions' results. Only "we observe" (p.6) is overstated. |
| C-09 (Contradicted) | The main text says the model "evolv[es] the Smith parameter" (p.8); −0.4 is the late-time value reached as carriers localize; "after ~5 ps" is loose wording. | partly (not noted) | none; evidence added (section 2): the SM formula gives C_S ≈ 0 at 5 ps and ≈ −0.4 only from ≈ 100 ps, so "constant … after ≈ 5 ps" does not describe the fits shown; Conclusions list C_S ∼ −0.4 after ∼ 5 ps as an extracted value, so that conclusion must be reworded (Major kept) | SM III.A p.3 vs p.7 and Conclusions p.9; p.8 for "evolving the Smith parameter". |
| D-01 (headline, Partially Supported) | Table II ± from the range reproducing both films; N* inside the data's density range; fits to 233 nm good, to 355 nm acceptable. | yes | none (Major by the headline rule) | — |
| D-04 (headline) | The crossover N* = 8.7×10¹⁷ lies inside the density range, and at ⟨N₀⟩ = 8.6×10¹⁷ the two terms are comparable (p.9). | yes | none | — |
| D-07 (headline) | The paper explains the earlier values: Esser's fit used delays < 20 ps; Scholz's data at 10¹⁹–10²⁰ cm⁻³; the model retains both orders (p.9). | yes, with a misreading of Scholz's abstract (see section 1) | wording corrected; verdict kept (the 65× difference in C is the paper's own statement and is not explained by a density-dependent order, since the paper's C is a constant coefficient) | p.9 sentences quoted; the narrower form that stands is a new model-dependent estimate. |
| D-08 (was Major) | The next sentences give the mechanism ("monochromatic probes … will exhibit a faster effective 'amplitude' decay"), and the Conclusions do not rest on the claim. | no | severity lowered to Minor; verdict kept | p.9 (the sentence after "can lead to erroneous conclusions"); the claim is not in the Abstract or the Conclusions; D-07 stands on its own evidence. |
| E-01 (headline) | The model reproduces ΔR/R, ΔT/T and ΔAbs at five delays for the 233 nm film with the parameters fixed (SM Figs. S3, S6); the photonic part is exact. | yes | none | — |
| F-02 (headline) | D(t) bounds are literature electron mobilities (p.6); the paper's N(z, t) follows from them (Fig. 6c, reproduced here). | yes (and the review's argument that the D(t) shape does not matter was confirmed: 1.64 vs 1.66) | none; the ambipolar sentence now marked as recollection (section 1) | — |
| F-07 (headline) | The depth profile is the standard TMM absorption profile and the same model describes the spectra. | yes | none | — |
| G-02 (headline) | Two film thicknesses, with different standing-wave patterns, are described by one model (p.2; SM Figs. S5–S7). | yes | none | — |

No claim reaches Critical: no headline claim is judged Unsupported or Contradicted. Settled whether any claim is wrongly headline: the eight headline claims are statements of the Abstract or the Conclusions (D-04 is the content of the Abstract's last sentence); D-08, C-02, C-04, C-09 are not in the Abstract and stay non-headline. No change.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 6c misread at 205 nm (≈ 0.95×10¹⁸ at 1 ps, decreasing; contrast ≈ 7) and a reproduction with too shallow a Q_abs minimum; the text of the paper is in fact right (rise from 0.58 to 1.03×10¹⁸ by 100 ps, contrast 12). | F-06 rewritten with the new read and reproduction; table of contrasts replaced by the Phase 7 reproduction. | 03_scrutiny/group_F.md; 06_synthesis.md (§2, §4, App. A) | F-06 | Yes: Contradicted/Minor → Supported/none |
| 2 | C-06 judged Cannot Evaluate because [5] (Prokofiev et al.) had not been opened. Its abstract gives a 1–10 ps optical-phonon decay rate for Si nanocrystals; the a-Si:H source gives 51–92 ps for Si–H stretch modes. | Partially Supported, Minor, Medium; new entry C-016 and ref_46.md. | group_C.md; 04_references/ref_19.md, ref_46.md; 05_methods.md; synthesis §4, §6, App. A, App. C | C-06 | Yes: Cannot Evaluate → Partially Supported (severity Minor unchanged; confidence Low → Medium) |
| 3 | Severity too high on the rubric's tests (defence pass): C-01, C-05, C-08, D-08. | Lowered to Minor with the answering passages (section 5). The synthesis item I-2 (C-01, C-05) became two Minor points; items I-3 to I-6 renumbered I-2 to I-5; I-2 (old I-3) now names C-09 as the Major claim; I-4 (old I-5) no longer carries D-08. | group_C.md, group_D.md; 06_synthesis.md (§3.2, §4, §8, App. A) | C-01, C-05, C-08, D-08 | Severity only |
| 4 | D-07/I-1: Scholz's abstract phrase "carrier densities larger than 5×10¹⁸ cm⁻³" read as the range of Scholz's data. | Reworded (see C-002 in section 1); "70× at overlapping densities" replaced by the 65× ratio of the coefficients and the note that the paper's density range and Scholz's (per the paper, 10¹⁹–10²⁰) do not overlap. | group_D.md; 04_references/ref_24.md; synthesis §1, §3.2 | D-07 | No |
| 5 | C-003 (Liu et al.) described as a bulk value "at 6.9×10²¹ cm⁻³"; C-011 (Sakata et al.) said to show that electron and hole mobilities differ; C-012 benchmark and C-013 description overstated the abstracts. | Reworded; see section 1. | group_C.md, group_F.md, group_G.md; 01_checklist_and_references.md; 04_references/ref_47.md; synthesis §3.2, §4, §6 | C-01, C-05, F-02, G-05 | No |
| 6 | "0.33 eV per pair" (it is per carrier; 0.67 eV per pair); "matching the 12–15 K" (21 K before energy transfer). | Corrected. | group_C.md (C-05); synthesis §4 | C-05 | No |
| 7 | A-06/G-01 "6:1 surface-to-minimum" and minima at 85, 145, 215 nm: the minima are at 88, 146, 204 nm and the ratios 6.5 and 18. | Corrected, with the pixel extraction noted. | 00_extraction.md; group_A.md (A-06); group_G.md (G-01) | A-06, G-01 | No |
| 8 | D-02 used 7.8×10¹⁸ "from A-06" while A-06 gives 8.0×10¹⁸. | Both values stated. | group_D.md | D-02 | No |
| 9 | C-09 evidence: only "ΔT_p,norm ≈ 0.97". | Added the table of C_S(t) from Fig. 6a and the paper's own p.9 sentence on an evolving C_S. | group_C.md | C-09 | No (Contradicted kept) |
| 10 | Citations table had 15 entries; sources named in the files without an entry: [46], [31], [40], [12], the FAIR principles. | C-016 to C-020 added; Appendix B and C and the header row rewritten (`partial`). | citations.json; 06_synthesis.md | C-06, C-07, C-08, G-04 | No |
| 11 | The statement in the group-F reproduction note that D(t) gives "no net rise at 202 nm". | Replaced (item 1). | group_F.md | F-06, F-02 | see item 1 |
| 12 | Claim text of E-04 was 64 words, over the 60-word limit (found by the validator). | Trimmed with an ellipsis in the registry; the quotation is still verbatim. | 02_claims_registry.md | E-04 | No |

Final sweep: after corrections, a search of every phase file for the statements that were marked as errors ("bulk value of a simulation at", "confirms that a-Si:H electron and hole", "matching points", "trap-limited ambipolar", "5×10¹⁸ in the abstract", "overlapping densities", "6:1", "0.33 eV per carrier pair", "no net rise", "Cannot Evaluate" for C-06, "13.7", "3.25", "2.86", "1.70") found no remaining use; occurrences that remain are inside this log or inside the "Phase 7" correction notes that record the old reading.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-019 (Wang et al., paper ref. [12]; its abstract gives no a-Si:H mobility values; no verdict rests on it, C-07 rests on C-008 and C-014). Statements that rest on abstracts only and could not be checked in the full text: the value B = (6 ± 0.5)×10⁻⁹ cm³ s⁻¹ and the ~20 ps window attributed to Esser et al. (D-05, a Minor, Partially Supported claim); Scholz's density and delay ranges (D-06, D-07); the 51–92 ps and 1–10 ps values for τ_pl (C-06, Minor). Recollection, not verified: electron and hole mobilities differ and holes are the slower carrier in a-Si:H (inside F-02's ambipolar argument; F-02 is Partially Supported on other grounds); E_g ≈ 1.7 eV and E_u = 50 meV as typical (A-02).
No Critical severity and no Contradicted verdict rests on an unverified source.

Result: 46 claims; verdicts 19 Supported, 19 Partially Supported, 6 Unsupported, 2 Contradicted, 0 Cannot Evaluate; severities 10 Major, 15 Minor, 2 Cosmetic, 19 none.

`run.json` was not edited. It lists `"citation_verification": "partial"`, consistent with this log.
