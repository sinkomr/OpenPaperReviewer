# Phase 5: Methods deep-dive

## Topic 1: Cross-sectional (S)TEM-EDS and HR-TEM

**What the paper does.** FIB lamellae for six conditions; HR-TEM widths with uncertainties; EDS line profiles averaged over the map width, using only early frames (pp. 6–9, 39).

**What standard practice requires.** Probe and tilt broadening quantified before widths or gradient shapes are compared (unverified judgement).

**Assessment.** Sound for showing amorphous, continuous interlayers of about nominal thickness at 5–25 nm, and dose selection is a good step. Gap: profile features of a few nm are interpreted although the projected interface is 20–25 nm wide at 0–1 nm.

**Claims affected.** A-03, A-04, A-05, A-06, E-08.

**What would close it.** Repeat lamellae, tilt alignment, deconvolved 10–90 % widths.

## Topic 2: EELS and APT of the 1 nm interface

**What the paper does.** One EELS spectrum image and one APT reconstruction with two chosen cylinders and one proxigram (pp. 11–13).

**What standard practice requires.** Reference spectra for every candidate phase, including the matrix; APT compositions checked against a known compound, because oxygen can be lost [C-007].

**Assessment.** Gap. The inverted lift-out that put a polymer interface into an APT tip is a real technical step and returns C, Al and O distributions. But O reads below 1 at.% in polyimide and about 10 at.% in an "oxide island", and no run conditions, mass spectrum, reconstruction parameters or number of tips are given.

**Claims affected.** A-08, A-10, A-11, A-12.

**What would close it.** A thick-ALD/polyimide reference tip, the mass spectrum with ranging, and PI and ALD EELS references.

## Topic 3: Fragmentation and shear-lag

**What the paper does.** Five AFM images per condition after 40 % strain; Δ/h > 15 % criterion [C-010]; Eq. 3 with σmax from earlier work (pp. 16, 27, 40–42).

**What standard practice requires.** Saturated through-thickness crack spacing with a count (benchmark unverified).

**Assessment.** The AFM depth criterion and reporting of all six λ values are sound. Gaps: partial-depth features enter λ for ductile films; no saturation curve; no N; Table 2 τ does not follow exactly from Eq. 3 (C-06); h used is unstated.

**Claims affected.** C-06, C-07, C-08, C-09, E-05.

**What would close it.** Spacing against strain, per-sample values, the h used.

## Topic 4: Buckle-based adhesion energy

**What the paper does.** Lower-envelope fit of Eq. 1 with a hand-set α and bounds; Voigt-averaged modulus for 5–25 nm (pp. 41, 63–64).

**What standard practice requires.** Elastic buckling with failure at the interface of interest, and a stated fit rule (unverified judgement).

**Assessment.** Showing all points with the envelope and restricting Γ to triangular buckles are good practice. Gaps: inconsistent α and Γ between SI text, figure and Table 2; fracture runs in polyimide with substrate deformation; lower-bound argument not established; bounds are chosen, not statistical.

**Claims affected.** C-01, C-02, C-03, C-04.

**What would close it.** Automatic envelope rule with bootstrap, an independent adhesion test, and an elastoplastic model.

## Topic 5: In-situ resistance

**What the paper does.** Three samples per condition, comparison with (1+ε)², numerical derivative (pp. 19–21).

**Assessment.** The strongest dataset in the paper: replicated, with a physical baseline, and the group contrast is large. Gaps: derivative smoothing undescribed (curves start near −10); "EFS" undefined; 1 and 25 nm peak values swapped between Fig. 8B and Table 2.

**Claims affected.** B-02, B-03, B-04.

**What would close it.** State the differentiation procedure and tabulate EFS.

## Topic 6: Statistics

**What the paper does.** Kruskal–Wallis, pairwise Mann–Whitney with BH, a condition-level permutation test, Wasserstein distances, LDA (pp. 30–32, 42–43).

**Assessment.** Choosing non-parametric, distribution-level comparisons is sensible. Gaps: buckles treated as independent replicates; the described permutation test cannot give p below 0.1; the Kruskal–Wallis and pairwise results are not reported; stated 40 buckles does not match Fig. S2.

**Claims affected.** D-01, D-02, D-03, D-08.

**What would close it.** Per-sample analysis and released code.

## Topic 7: Samples, controls and availability

**What the paper does.** Six thicknesses on one substrate type in one tool; Table S1 gives deposition parameters per run.

**Assessment.** Table S1 is a useful disclosure. It shows base pressure varying from 3.6e-7 to 2.2e-6 mbar between runs, not discussed as a confounder, and a rate inconsistent with the text (A-02). One batch per thickness is implied; no optimized native reference; no data or code statement.

**Claims affected.** A-02, C-09, E-05, E-06.

**What would close it.** Replicate batches, intermediate thicknesses, deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Defined, propagated uncertainties | departs | C-06, C-02; Topic 3 |
| P-3 | Controls and tested alternatives | departs | A-08, A-10, E-01; Topic 2 |
| P-4 | Processing described and robust | departs | Topics 4, 5 |
| P-5 | Conclusions matched to evidence | departs | E-01 to E-07 |
| P-6 | Internal consistency of values | departs | B-03, C-01, C-06, D-05 |
| P-7 | Sample size and test validity | departs | D-01, D-02; Topic 6 |
| P-8 | APT composition against reference | departs | A-10; Topic 2 |
| P-9 | EELS reference spectra | departs | A-08; Topic 2 |
| P-10 | Through-thickness saturation spacing | departs | C-07; Topic 3 |
| P-11 | TID assumptions and fit rule | departs | C-01, C-03; Topic 4 |

## Effect on verdicts

No verdict changed.
