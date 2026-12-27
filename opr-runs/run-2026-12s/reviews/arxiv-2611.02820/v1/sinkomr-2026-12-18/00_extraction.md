# Phase 0: Extraction map

Reviewed from the arXiv PDF (10 pages; text via `pdftotext`, every figure viewed as an image, Figs. 3, 4, 5 and 7 re-rendered at 300 dpi and read from the cropped panels). Page numbers are the printed page numbers, which equal the PDF page numbers.

## 1. Bibliographic header

- **Title:** Magnetic order in Co[Cr(CN)$_6$]$_{2/3}\cdot z$H$_2$O and its interplay with correlated vacancy order
- **Authors as printed:** Rebecca E. Witte, Elodie A. Harbourne, John Cattermull, Tristan N. Dolling, Simon J. Cassidy, Fabio Orlandi, Pascal Manuel, Andrew L. Goodwin (Oxford Chemistry / Materials; ISIS Neutron and Muon Source)
- **Venue / identifier:** arXiv:2611.02820v1 [cond-mat.mtrl-sci], submitted 2 Nov 2026 (the format of the text suggests a journal manuscript; no journal is named). Keywords: magnetism, Prussian blue analogues, short-range order, Monte Carlo, diffuse scattering, cobalt hexacyanochromate.
- **Version reviewed:** v1 (the only version at the time of review, 2026-12-18). Publicly available.
- **Landing page checked** (https://arxiv.org/abs/2611.02820v1, fetched 2026-12-18): no correction, expression of concern or retraction notice; no comments or journal-reference fields; no ancillary files (only PDF, HTML and TeX source are offered).
- Notation: Co[Cr]$_{2/3}$ is the paper's abbreviation for Co[Cr(CN)$_6$]$_{2/3}\cdot z$H$_2$O; P = the transition-metal site coordinated by N (Co), R = the hexacyanometallate site (Cr), "vacancy" = a missing [Cr(CN)$_6$] unit (one-third of R sites).

## 2. Abstract (verbatim)

The abstract on the arXiv listing and the abstract in the PDF are the same apart from markup (listing uses LaTeX `$_6$`; the PDF has "Co[Cr(CN)6]2/3.zH2O" and "magnetostric-tion" hyphenated at a line break). The PDF text:

> Prussian blue analogues (PBAs) are versatile hybrid framework materials that often exhibit local and long-range departures from their cubic parent structure, influencing their functionality. Long-range magnetic order is common in PBAs, owing to magnetic interactions between transition metal ions via bridging cyanide ligands in the structure. Here we report the magnetic structure of cobalt (II) hexacyanochromate, Co[Cr(CN)6]2/3.zH2O, determined using neutron powder diffraction. No evidence for magnetostriction at the magnetic ordering temperature is observed in contrast to the reported behaviour of a related PBA. Following experimental characterisation of the magnetic order of this PBA, we employ a simple Monte Carlo model to gain a better understanding of the relationship between hexacyanometallate vacancy distributions and magnetic ordering behaviour in these materials. This model shows that magnetic ordering is robust to the extent and nature of vacancy correlations, with only minor effects noticeable in the critical region, suggesting that PBAs with the same composition but different vacancy correlations might be expected to show similar magnetic behaviour.

## 3. Figures, tables and equations

**Fig. 1 (p. 1).** Schematic: (a) defect-free P[R(CN)$_6$] net; (b) representative P$^{II}$[R$^{III}$(CN)$_6$]$_{2/3}\cdot z$H$_2$O with coordinated and zeolitic water. No data.

**Fig. 2 (p. 3).** Flow chart of the MC procedure: (1) random vacancies at the chosen fraction; (2) vacancy-correlation MC (Hamiltonian of Ref. 27); (3) Heisenberg spins with random initial orientation; (4) magnetic MC with simulated annealing, ferromagnetic. No data.

**Fig. 3 (p. 4).** Diffraction patterns. (a) PXRD (Cu K$\alpha$, ambient) of sample A with Pawley fit in $Fm\bar{3}m$: fit and data agree closely; weak misfits at the strongest peaks (difference curve). (b) NPD 40 K, WISH bank with average 2$\theta$ = 121.6° (labelled "4–7 Bank" in the figure), Rietveld fit of combined sample A–E, difference curve shows misfits at d ≈ 1.75 Å, 2.62 Å (400) and 3.05 Å (222), none of which is commented on beyond "deviations in intensity originating from the approximations made" (p. 4). (c) NPD 40 K, bank with average 2$\theta$ = 58.3° ("2–9 Bank"); inset (d = 7–13 Å) shows a broad maximum near d ≈ 10.4 Å (read ± 0.3 Å from the 300 dpi crop), the "(100)" feature. The inset data stop at d ≈ 12.8 Å, where the curve drops steeply (read ± 0.3 Å); this looks like the edge of the time-of-flight window.

**Table 1 (p. 4).** $Fm\bar{3}m$ model at 40 K from NPD: a = 10.4922(4) Å; R$_{wp}$ = 2.05; Co (½,0,0) occ 1; Cr (0,0,0) occ 0.6667; C x = 0.1896(5), occ 0.6667; N x = 0.3024(14), occ 0.6667; O1 x = 0.315(5), occ 0.3333; B$_{eq}$ = 1.43(8) Å² for all atoms (constrained equal). No R$_p$, $\chi^2$ or R$_{Bragg}$ is given. Interstitial water omitted. Derived by this review (calculation): Cr–C = 0.1896 × 10.4922 = 1.989 Å; C–N = (0.3024 − 0.1896) × 10.4922 = 1.184 Å, at the upper end of the 1.10–1.18 Å constraint stated on p. 4; Co–N = (0.5 − 0.3024) × 10.4922 = 2.073 Å; Co–O = (0.5 − 0.315) × 10.4922 = 1.941 Å.

**Fig. 4 (p. 5).** SQUID, sample A, H = 100 Oe. (a) 1/$\chi_m$ vs T, ZFC with Curie–Weiss fit (the fit line is drawn over the whole 30–300 K range; the fit window is stated as T > 250 K, p. 4–5). The ZFC data deviate visibly from the line near 120–140 K (read ± 10 K). (b) $\chi_m$ vs T, ZFC and FC. ZFC maximum ≈ 40 emu mol$^{-1}$ Oe$^{-1}$ at T ≈ 22–23 K (± 1 K); FC rises steeply below ≈ 28 K to ≈ 83 emu mol$^{-1}$ Oe$^{-1}$ at 2–3 K (± 2 on the axis); ZFC/FC split at ≈ 25–27 K.

**Table 2 (p. 5).** Curie–Weiss values assuming Co[Cr(CN)$_6$]$_{2/3}\cdot$5H$_2$O: ZFC $\Theta_{CW}$ = 32.8(2) K, C = 4.487(4) emu K mol$^{-1}$; FC $\Theta_{CW}$ = 30.8(7) K, C = 4.656(13) emu K mol$^{-1}$. Text (p. 5): T$_C$ "∼28 K" from "a discontinuity is observed in the gradient"; f = |$\Theta_{CW}$|/T$_C$ "close to 1" (calculation: 32.8/28 = 1.17; 30.8/28 = 1.10).

**Eq. (1) (p. 3).** $H_i = -\tfrac{1}{2}\sum_{ij} J\,\mathbf{S}_i\cdot\mathbf{S}_j$ (nearest-neighbour Heisenberg, one J, S = 3/2 for both Co$^{II}$ and Cr$^{III}$). **Eq. (2) (p. 4).** $\phi = \tfrac{1}{N_s}\left|\sum_i \mathbf{S}_i\right|$, order parameter. **Eq. (3) (p. 5).** Frustration parameter f = |$\Theta_{CW}$|/T$_C$.

**Fig. 5 (p. 6).** (a) Lattice parameter a vs T from NPD, 1.5–40 K, 15 points: all values between 10.4918 and 10.4922 Å (± 0.0001 reading), error bars ≈ ± 0.0004–0.0005 Å (read from the 300 dpi crop; the axis spans 10.491–10.493). (b) Temperature-subtracted NPD (1.5 K − 40 K), bank at 121.6°: labelled peaks (200) at d ≈ 5.25 Å, (220) ≈ 3.71 Å, (222) ≈ 3.03 Å, (400) ≈ 2.62 Å; fit with parallel Co/Cr moments in pink; the difference curve shows a negative dip at (220) (≈ 3.7 Å) and a positive peak near 2.62 Å (400); the fitted (220) height exceeds the data's, and the (400) is under-fitted. All labelled peaks are all-even. No (111) or other all-odd reflection is labelled (the (111) lies at d = 6.06 Å, beyond the plotted range of this bank). (c) Total moment M per f.u. (black, left axis) vs T with fit M = α(1 − T/T$_C$)$^\beta$, and √I of the (200) peak (red, right axis, "√I (arb.)"; the caption says "integrated intensities"). Readings (± 0.1 μ$_B$; √I ± 1.5 a.u.): M ≈ 4.8 (1.5 K), 4.2 (10 K), 4.0 (15 K), 3.5 (17.5 K), 3.1 (20 K), 2.8 (22 K), 2.5 (24 K); the black points stop at about 24–25 K. √I(200) ≈ 23 (1.5 K), 19 (10 K), 18 (15 K), 14 (17.5–20 K), 13 (22–23 K), 10 (24 K), 8.5 (25 K), 5 (26 K), 4.5 (27 K), 0 (28, 30, 35 K). The fitted exponent β and amplitude α are not reported. Text: T$_C$ = 26(1) K from this fit; μ$_{Co}$ = 2.70(3) μ$_B$, μ$_{Cr}$ = 3.13(4) μ$_B$ at 1.5 K; total 4.79(5) μ$_B$ per f.u. (check, calculation: 2.70 + (2/3)(3.13) = 4.787).

**Fig. 6 (p. 6).** Colour map of φ vs T$_{MC}$ (0.25–4) and x$_{vac}$ (0–11/12), random vacancies, 30 runs each. Ordered region (φ > 0.5) shrinks with x$_{vac}$; T$_C$(x$_{vac}$ = 1/3) ≈ 1.1 in T$_{MC}$ units (see Fig. 7); no order is seen at x$_{vac}$ ≥ 0.75 (text: not at 0.833 or 0.917). Box labelled "Co[Cr]$_{2/3}$" at x$_{vac}$ = 1/3; grey region "expt inaccessible" for x$_{vac}$ > 1/3.

**Fig. 7 (p. 7).** MC, x$_{vac}$ = 1/3. (a) Energy per site H$_{tot}$ and (b) φ vs T$_{MC}$ for random vs correlated (A = 1, logB = 0.25) vacancies, with enlarged windows at T$_{MC}$ = 0.8–1.4; (c) φ for A = 0.25–1.5 at logB = 0.25 plus random. Readings from the enlarged windows (± 0.02 in φ): at T$_{MC}$ ≈ 1.10, φ(random) ≈ 0.25 and φ(correlated, A = 1) ≈ 0.22; at T$_{MC}$ ≈ 1.16, 0.15 vs 0.10; the A-dependent spread at T$_{MC}$ ≈ 1.1 is ≈ 0.20 (A = 1.5) to ≈ 0.27 (A = 0.25) (± 0.02). Away from 0.9 < T$_{MC}$ < 1.3 the curves overlap within the symbol size. Caption: "Standard uncertainties are smaller than the symbols." No T$_C$ is extracted from the simulations in any figure or table.

## 4. Methods (as stated)

**Samples (p. 2–4).** Five batches of Co[Cr]$_{2/3}$ (A–E), coprecipitation of K$_3$Cr(CN)$_6$ and CoSO$_4\cdot$7H$_2$O at room temperature, three water washes, air-dried at ambient temperature and pressure for several days; "heating … was avoided". Sample counts by technique:
- Abstract: one compound, no batches named. Sec. 2.1: five batches A–E. Sec. 2.2 SQUID: sample A only. Sec. 2.3 PXRD: "each batch" fitted (cell 10.545–10.560 Å, values per batch not tabulated); Fig. 3a shows A. Sec. 2.4 NPD: "combined … samples A–E (0.8708 g)"; Fig. 3b,c, Fig. 5 show the combined sample. Sec. 3.2.1: SQUID analysis assumes z = 5 ("high hydration"). Conclusion: "Co[Cr]$_{2/3}$" without batch.
- The NPD sample was handled "after removal of the sample from the vacuum oven" (p. 2), a step not mentioned in Sec. 2.1; temperature and duration of any vacuum drying are not given. On the cryostat the "sample volume was evacuated" twice before 100 mbar He (p. 2).
- Hydration z of the NPD sample: not determined (no TGA, no elemental analysis, no D/H content).

**Magnetometry (p. 2).** SQUID magnetometer (make, model not named), ZFC and FC, 2–300 K, 100 Oe (the field appears only in the Fig. 4 caption). No M(H) loop is shown. Curie–Weiss fit "above 250 K". No mass, diamagnetic-correction or sample-holder information.

**PXRD (p. 2).** Bruker D8 Advance Eco, Cu, 2θ = 10–80°, 20 min, spinning; Pawley fit with TOPAS-Academic v6.

**NPD (p. 2–3).** WISH (ISIS), thin-walled 6 mm vanadium can, Cd mask on the upper can; hydrogenous sample; cooled 100 → 1.5 K; long runs (∼250 min) at 1.5 K and 40 K, short runs (∼15–40 min) on warming at 10, 15, 17.5, 20, 22, 23, 24, 25, 26, 27, 28, 30, 35 K (15 temperatures in total). Five banks refined simultaneously in TOPAS; lattice parameter shared across banks; scale and peak shape per bank. Magnetic refinement on the 1.5 K minus 40 K (and other T minus 40 K) difference; ISODISTORT mΓ$_4^+$ modes; Co and Cr moments constrained parallel (best fit); scale fixed from "a constrained Rietveld refinement constraining C–N bond lengths and the vacancy fraction". Not stated: magnetic form factors used; how the subtraction was scaled or normalised (e.g. monitor counts); whether other irreps or the antiparallel model were fitted and how fit quality compared; the uncertainty model for the moments; the number of free parameters; the magnetic R-factor; the fit range of the T$_C$ fit and its β.

**MC (p. 3–4).** Metropolis. Step 1 vacancy MC with the Hamiltonian of Ref. 27 (J$_1$, J$_2$ → A = J$_1$/J$_2$, B = T/J$_2$); 9×9×9 unit cells, 2916 P sites (and 2916 R sites); 360 × N$_P$ moves per configuration; 30 independent configurations per (A, B). Step 2 magnetic MC: classical Heisenberg spins on all occupied P and R sites, one J between nearest P–R neighbours, equal spin magnitudes (S = 3/2), random start, simulated annealing, φ as order parameter; code adapted from Ref. 40; T$_{MC}$ = T/J. Not stated: annealing schedule, MC steps per temperature, thermalisation, how the 30 runs relate to the 30 configurations, how uncertainties were computed, code availability, how spin length enters T$_{MC}$.

**Left unstated that a reader would need:** SQUID model, mass and corrections; hydration of each sample; the vacuum-oven step; magnetic form factors; subtraction scaling; fit statistics of the magnetic refinement; per-batch PXRD values; the T$_C$ fit range and β; number of runs behind each MC point and any uncertainty on T$_C$; MC and analysis code.

## 5. Supplementary material

No supplementary material is mentioned in the main text, and none is attached (no ancillary files on arXiv). Nothing referred to is missing. Raw NPD data: https://doi.org/10.5286/ISIS.E.RB2420345 (not opened in this review).

## 6. Data and code availability (as stated)

Raw NPD data at ISIS (DOI above, Acknowledgements, p. 8). Nothing is said about the SQUID, PXRD, refinement files or MC code and configurations.

## 7. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H-1 | The magnetic structure of Co[Cr]$_{2/3}$ was determined by NPD: commensurate, ferromagnetic, Co and Cr moments parallel | Abstract; Sec. 3.2.3, p. 5; Sec. 4, p. 7 | 2 |
| H-2 | Magnetic Bragg scattering is observed below T$_C$, giving direct evidence of long-range order that was absent in previous NPD work | Sec. 1, p. 2; Sec. 3.2.3; Sec. 4, p. 7 | 2 |
| H-3 | No evidence of magnetostriction at the ordering temperature, in contrast to V[Cr]$_{2/3}$ | Abstract; Sec. 3.2.2, p. 5; Sec. 4 | 2 |
| H-4 | This undermines the proposed magnetostriction–proton-conductivity mechanism, so "spin-ionic" coupling may not apply to the wider hexacyanochromate PBA family | Sec. 3.2.2, p. 5; Sec. 4, p. 7 | 2 |
| H-5 | Refined moments μ$_{Co}$ = 2.70(3), μ$_{Cr}$ = 3.13(4), total 4.79(5) μ$_B$; T$_C$ = 26(1) K | Sec. 3.2.3, p. 5; Fig. 5c | 2 |
| H-6 | The broad feature near (100) implies vacancy correlations in the sample | Sec. 3.3, p. 5–6 | 2 |
| H-7 | MC: magnetic order is robust to the extent and nature of vacancy correlations, only minor effects in the critical region | Abstract; Sec. 3.3.2, p. 7; Sec. 4 | 2 |
| H-8 | Consequently PBAs of the same composition but different vacancy correlations should show similar magnetic behaviour; detailed vacancy characterisation may be unnecessary | Abstract; Sec. 4, p. 8 | 2 |

In the registry (Phase 2) H-5 (refined moments and T$_C$) and H-6 (vacancy correlations implied by the (100) feature) are registered as non-headline: the abstract and the conclusions do not rest on the numbers, and the conclusions speak only of "any vacancy correlations present". The part of H-1 that the abstract states as "the magnetic structure … determined" is likewise registered as non-headline (C-04); the checkable content is C-01 and C-03.

Other conclusions that are stated but are not headline claims (they are not in the abstract): the MC conclusion should also apply to ferrimagnetic PBAs (Sec. 4, p. 8; tier 2); Co[Cr]$_{2/3}$ is "not frustrated" and its SQUID T$_C$ ≈ 28 K supports sample identity (Sec. 3.2.1, p. 5; tier 1).

## 8. Open questions

- Q-1 (p. 4, Table 1 vs Sec. 3.1): the cell parameter at 40 K by NPD is 10.4922(4) Å, but the PXRD cells of the five batches at ambient conditions (PXRD at ambient temperature, NPD at 40 K) are 10.545–10.560 Å (0.5–0.65 % larger) and are said to match "high hydration". Is the NPD sample at the same hydration as the SQUID sample and the "high hydration" literature comparison?
- Q-2 (p. 2 vs 2.1): the NPD sample was removed from a "vacuum oven", evacuated twice in the cryostat and held in 100 mbar He, but Sec. 2.1 says the samples were air-dried and that heating was avoided. What was the drying history, and what is z for the NPD sample?
- Q-3 (p. 4–5): the SQUID analysis assumes z = 5 on the basis of lattice parameter and colour. How much do C and the molar-susceptibility scale depend on z, and why is C = 4.487(4) quoted to 0.1 %?
- Q-4 (p. 5): T$_C$ ≈ 28 K is taken from "a discontinuity is observed in the gradient" of $\chi_m$ with no derivative plot and no uncertainty; the ZFC maximum is at ≈ 22–23 K. How was 28 K fixed?
- Q-5 (p. 5): how are μ$_{Co}$ and μ$_{Cr}$ separated when the displayed subtracted peaks are all all-even, where Co and Cr contributions add with the same sign? Were all-odd reflections (e.g. (111) at 6.06 Å) in the fit?
- Q-6 (p. 5): μ$_{Cr}$ = 3.13(4) μ$_B$ is above the spin-only 3 μ$_B$ for Cr$^{III}$; μ$_{Co}$ = 2.70(3) is 10 % below 3 μ$_B$. Are the quoted uncertainties only statistical, given that the scale comes from a nuclear model that omits interstitial water and hydrogen?
- Q-7 (p. 5, Fig. 5b): why do the difference curve and the fit disagree at (220) and (400) if the model has only two free moments? Was an antiparallel (ferrimagnetic) model fitted and with what fit quality? The text says "best fit" without numbers.
- Q-8 (p. 5, Fig. 5c): β and α of the T$_C$ fit are not given, the fit range is not given, and √I(200) is non-zero at 26 and 27 K (≈ 4–5 a.u. against 23 at 1.5 K) although the fitted T$_C$ is 26(1) K. What does the fit use?
- Q-9 (p. 5, Fig. 5c caption vs axis): the caption says "integrated intensities of the (200) reflection"; the axis is "√I (arb.)". Which is plotted?
- Q-10 (p. 5): "No meaningful variations in the unit cell parameter" and "no anisotropic changes" are inferred from $Fm\bar{3}m$ remaining "appropriate"; was a lower-symmetry model or peak-shape/width analysis tested across T$_C$? What is the detection limit for a rhombohedral or tetragonal strain?
- Q-11 (p. 5): the V[Cr]$_{2/3}$ magnetostriction is said to be "two orders of magnitude greater than the resolution-limited uncertainty" (≈ 5 × 10$^{-5}$ in Δa/a here); what is the reported value in Ref. 26, and in what sense is it a magnetostriction (volume or anisotropic, hydrated or not)?
- Q-12 (p. 5): the V[Cr] proton-conductivity result is applied to Co[Cr]$_{2/3}$ although proton conductivity of this sample was not measured, and the NPD sample's hydration is unknown. How does Ref. 26 treat Co[Cr]$_{2/3}$?
- Q-13 (p. 5, Fig. 3c): the (100) feature is seen in the 40 K data of one bank, near the end of the d-range. Is it temperature-dependent, present in other banks, and distinguishable from background of the hydrogenous sample, interstitial-water order or the can/cryostat?
- Q-14 (p. 7): the A and logB values (1 and 0.25) for Co[Cr] are borrowed from Co[Co]$_{2/3}$ (Ref. 27); the (100) feature in the paper's own data was not used to constrain them. Would the simulated powder pattern at (100) for these parameters reproduce the observed feature?
- Q-15 (p. 7): only A is varied (0.25–1.5) at fixed logB = 0.25 in the magnetic MC; the abstract says "extent and nature". Was logB (the extent of correlation) varied? Were other x$_{vac}$ with correlated vacancies tried?
- Q-16 (p. 6–7): is the model's size (9×9×9) and the order parameter φ able to resolve a shift in T$_C$? No T$_C$, Binder cumulant or susceptibility peak is reported; "minor", "small" and "very slightly" are not quantified.
- Q-17 (p. 6): "Increasing vacancy fractions leads to a linear decrease in average coordination number": for the NaCl-like P–R net with a fraction x of R vacant, is the mean coordination linear in x? (calculation in Phase 3: 12(1 − x)/(2 − x), not linear.)
- Q-18 (p. 8): the MC has a single exchange constant, but the paper itself notes (p. 8) that Co$^{II}$ near a vacancy has water in the coordination sphere and, in the literature it cites, tetrahedral Co$^{II}$ couples antiferromagnetically. How far does the "no effect of vacancy correlations" conclusion carry to the real, hydrated material?
- Q-19 (p. 3 vs p. 2): the SQUID, PXRD and NPD samples differ (A alone vs A–E combined); no per-batch SQUID is shown. Are the batches magnetically equivalent?
- Q-20 (p. 2, Introduction): the paper says "It has been suggested that the absence of magnetic Bragg intensity … is related to diffuse scattering from disordered water and vacancies [25]" and that Ref. 25 saw "no magnetic Bragg peaks"; does Ref. 25 say this?
- Q-21 (Table 1): Cr–C = 1.99 Å is shorter than the ≈ 2.06–2.07 Å usually found for Cr$^{III}$–C in hexacyanochromates, and C–N sits at the upper constraint limit; B$_{eq}$ constrained to be equal for all atoms. Does the nuclear model, which fixes the scale for the moments, have systematic errors?
- Q-22 (p. 8): ferrimagnetic PBAs have antiparallel moments on the two sublattices with unequal numbers of spins after vacancies; Sec. 4 argues that the MC result "should also apply to ferrimagnetic PBAs" because connectivity is unchanged. Is ϕ for a ferrimagnet with different sublattice moments, or competing couplings, tested?
- Q-23 (p. 6): the explanation of Fig. 6 by percolation (p. 6) uses the FCC (1NN + 2NN) site-percolation threshold, 0.136, quoted from Ref. 50. A finite 9×9×9 supercell and T$_{MC}$ ≥ 0.25 bound what can be seen; is "does not reach long-range magnetic order" at x$_{vac}$ = 0.833 a statement about T = 0 or about the lowest temperature simulated?
- Q-24: no text in the paper is addressed to a reviewer or an AI system.
