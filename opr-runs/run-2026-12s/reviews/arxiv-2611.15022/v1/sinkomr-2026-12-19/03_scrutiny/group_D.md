# Phase 3, Group D: Temperature dependence and conclusions

### D-01: the three ROIs on cooling

**Claim (verbatim).** "On cooling, the 4 f and Dirac regions both gain spectral weight, whereas a reference conduction-band region changes much less." (Abstract)

**Internal evidence.** Fig. 4(d), read from the 400 dpi crop (±0.05): f-band ROI 1.00 (180 K) → 1.55 (110 K) → 2.06 (90 K) → 3.20 (10 K); Dirac ROI 1.00 → 1.15 → 1.30 → 1.60; conduction ROI 1.00 → 1.05 → 1.08 → 1.10. The plotted error bars (about ±0.06–0.08, origin unstated) are smaller than the differences between the three curves at low T. Fig. 4(c) EDCs show the near-E_F peak growing on cooling, and Fig. 4(b) shows ΔI positive near E_F and at about −0.25 eV. The ROIs, read from Fig. 4(a): f ROI at Γ′ from about +0.01 to −0.045 eV and |k∥| ≲ 0.07 Å⁻¹; Dirac ROI an ellipse at Γ′ from about −0.05 to −0.21 eV and |k∥| ≲ 0.08 Å⁻¹; conduction ROI at k∥ ≈ 0.5–0.6 Å⁻¹, −0.06 to −0.16 eV (reading uncertainty ±0.01 eV, ±0.03 Å⁻¹). The paper states none of these boundaries.

**Standard practice.** Fermi-function division, stated ROI boundaries, and normalisation by an unaffected signal (P-23, P-21). Not stated. The effect of thermal broadening of the Fermi edge on the f ROI is bounded in D-03.

**Strongest reading.** In this one series, the intensity integrated in a ROI at E_F around Γ′ grows by about 3.2×, a ROI just below it grows by about 1.6×, and a ROI at another k and energy grows by about 1.1×, between 180 and 10 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a,d), p. 5
- **Summary:** the plotted ROI intensities behave as stated; ROI definitions and normalisation are not given.

### D-02: crossover near 90 K

**Claim (verbatim).** "The change in slope of the 4 f -region intensity around 90 K identifies a characteristic crossover in the development of low-energy 4 f spectral weight" (p. 5)

**Internal evidence.** From Fig. 4(d) (±0.05) the f-ROI slope is about 0.008 per K between 180 and 110 K, about 0.022 per K between 110 and 70 K (largest between 110 and 90 K, 0.026 per K), and about 0.012 per K between 70 and 10 K. So the data show a steeper stretch between roughly 110 and 70 K, which the 90 K dashed line sits in the middle of; no fit, no kink location with uncertainty, and no comparison with any bulk scale (resistivity, susceptibility) of CeCuAs2 are given. Ten temperatures with error bars of about ±0.07 (about 3–6% of the signal) do not locate a kink to better than about ±20 K by eye.

**Literature.** [44] (C-003) reports that the f-electron weight in CeCoIn5 increases from the highest measured temperature (190 K) and extrapolates linearly to an onset near 270 ± 30 K; it compares to T_coh ≈ 50 K from resistivity and does not identify a characteristic crossover by a slope change. Citation verdict: Supports in part (the practice of tracking T-dependent 4f weight).

**Alternatives.** A smooth growth with a temperature-dependent peak width; Fermi-edge broadening (monotonic, no kink).

**Strongest reading.** The f-ROI weight rises most steeply between about 110 and 70 K; a single crossover at 90 K is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d), p. 5; C-003
- **Would settle it:** a two-segment fit with uncertainty and a comparison with a bulk thermodynamic or transport scale.
- **Summary:** a steeper stretch between about 110 and 70 K is visible; a kink at 90 K is not located or tested.

### D-03: the cooling-induced enhancement as a signature of coupled states

**Claim (verbatim).** "Its cooling-induced enhancement is therefore a spectroscopic signature of the coupled electronic states." (p. 5)

**Internal evidence.** The inference is: in a hybridized state the Dirac-region signal "naturally contains a 4f contribution", so its growth on cooling signals hybridization. That assumes the hybridization it is meant to show. Observations that follow from the data themselves:

(1) *Fermi-edge broadening* (calculation, flat spectral function in the ROI, 10 K vs 180 K, kT = 0.86 and 15.5 meV; python integral of the Fermi function over the ROI): a ROI from −d to 0 eV gives a weight ratio W(10 K)/W(180 K) of 1.62 (d = 10 meV), 1.49 (20), 1.38 (30), 1.24 (50), 1.11 (100); for a ROI reaching +10 meV above E_F, 1.00 (d = 10), 1.16 (20), 1.17 (30), 1.13 (50). The f ROI as drawn (+0.01 to −0.045 eV) gives about 1.1–1.2× (1.09 with the upper edge at +0.017 eV, 1.27 with it at E_F), so edge broadening explains at most about 15–20% of the log-increase to the observed 3.2× (ln 1.17 / ln 3.2 ≈ 0.14; ln 1.27 / ln 3.2 ≈ 0.20). It does not explain the f-ROI growth, but the paper does not state that the Fermi function was divided out. The Dirac ROI (below −0.05 eV) is unaffected.

(2) *Neighbouring ROIs.* The Dirac ROI's top edge (about −0.05 eV) is about 20 meV below the 4f peak (−0.03 eV) and shares its k-range. The energy resolution is not stated. If a fraction x of the Dirac ROI's 180 K intensity comes from the tail of the 4f peak (finite resolution plus intrinsic width) and that component grows by the observed 3.2×, the ROI grows by 1 + 2.2x: x = 0.1 → 1.2; 0.2 → 1.4; 0.27 → 1.6 (observed); 0.4 → 1.9. So a quarter of the ROI's weight being 4f tail reproduces the observed 1.6× without any hybridization with the Dirac band (assumption: the f-ROI ratio applies to the tail; sensitive to x and to the resolution, both unknown). Strongest reply for the authors: the Dirac ROI starts 15–20 meV below the 4f peak, so a 27% tail is implausible. Answer: the paper states no resolution or peak width, so the reply cannot be tested from the paper; and the plotted values give (D−1)/(f−1) = 0.27–0.29 at every temperature from 110 to 35 K and 0.26–0.27 at 22–10 K (±0.05 reading error), a fixed fraction of the f-ROI growth, which both tail leakage and shared 4f character predict. Fig. 4(d) therefore does not separate them.

(3) *The control is not a matched one.* The conduction-band ROI sits at k ≈ 0.55 Å⁻¹ and −0.06 to −0.16 eV, away from Γ′ and E_F, in a different orbital character and with a different thermal and lifetime dependence. A band that sharpens on cooling concentrates weight inside a fixed small ROI and raises its integral; the control, selected away from the E_F states, cannot exclude that.

(4) *Unreported conditions:* the ROI boundaries, error-bar origin, temperature order, time on the cleave (surface ageing), and whether the 180 K normalisation uses a flux-normalised spectrum are not stated (P-21, P-7). The ΔI map (Fig. 4b) has a much stronger positive change at about −0.25 eV than near E_F, which is not discussed.

(5) The temperature series is shown only for the CeAs2-class surface, so there is no As1-class series to show that the Dirac-region behaviour differs (D-04).

**Literature.** [44–51] show Kondo-derived 4f weight build-up in other compounds. [44] (C-003) divides by the resolution-convoluted Fermi function before comparing temperatures. The comparison establishes that 4f weight growth on cooling is the expected behaviour of a Ce Kondo lattice, which supports the f-ROI observation, not the claim about the Dirac band.

**Alternatives.** Items (1)–(3) above; none is excluded by a measurement in the paper.

**Strongest reading.** On cooling, the near-E_F 4f weight and the weight in a ROI adjacent to it and sharing its momentum window both grow; a constant reference ROI elsewhere does not. This is consistent with Kondo-type 4f build-up and does not isolate admixture of 4f into the Dirac branch.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a,d), p. 5, ROI boundaries; C-002; C-003
- **Would settle it:** spectra divided by the resolution-convoluted Fermi function, with ROI sizes varied, resolution stated, and an MDC-resolved Dirac-band peak area and width followed with temperature.
- **Summary:** the Dirac-ROI growth can arise from 4f tail weight in a neighbouring ROI; the inference assumes the hybridization it is meant to show.

### D-04: termination-selective f–Dirac hybridization

**Claim (verbatim).** "these observations provide spectroscopic evidence for termination-selective f –Dirac hybridization and the development of 4 f character in a topological surface state." (Abstract; title)

**Internal evidence.** The claim has four parts, and the evidence for each differs. (a) *Termination dependence of the 4f response:* shown at one temperature, between two surface classes (C-04, C-05), and the labelling depends on A-03 (Partially Supported, Major). (b) *A Dirac-like branch on one class only:* shown (B-06, B-02), with the topological nature not established (B-03). (c) *f–Dirac hybridization:* the paper shows E–k overlap (C-07) and growth of weight in an adjacent ROI (D-03), without gap, kink, renormalisation or a model fit. (d) *Termination-selective temperature evolution:* the temperature series exists only for the CeAs2-class surface; the claimed control (the As1-class surface) has one temperature, 10 K (Fig. 3a,b), and no Dirac branch to follow, so the evolution of the Dirac region cannot differ because it does not exist; no experiment shows that hybridization is absent on As1. The effect is also surface-weighted: at 121 eV the photoelectron kinetic energy of about 117 eV gives an inelastic mean free path of a few ångströms (assumption from general knowledge, not checked in this run), so the near-E_F signal is weighted toward the topmost Ce layer, which differs between terminations for a plain geometric reason as well as an electronic one (C-05 shows the latter dominates). The abstract's phrase "evidence for" is hedged, but the title states the effect as established.

**Literature.** [20] (C-008, opened in Phase 7) reports hybridization gaps and 4f admixture to Dirac fermions in EuRh2Si2, at the surface and in the bulk (not a Ce or Yb system); [17] (C-011) was not opened. Hasan and Kane [C-001] give the criteria for a topological surface state that the claim presupposes.

**Alternatives.** (1) A trivial surface state plus an unhybridized 4f peak with Kondo-like T dependence (B-03, C-07); (2) neighbouring-ROI leakage (D-03); (3) geometric weighting of surface Ce (D-04 (a)).

**Standard practice.** For a tier-3 claim: a hybridization signature measured with its size, a temperature series on both terminations, resolution and Fermi-function treatment, and a model comparison (P-12, P-13, P-24, P-6).

**Strongest reading.** On the CeAs2-class surface, a near-E_F 4f feature grows on cooling and a nearby Dirac-like branch region grows less; on the other class (labelled As1) the near-E_F 4f weight is weak at 10 K and no Dirac-like branch is found. These observations are consistent with, but do not demonstrate, hybridization of the 4f states with a Dirac-like branch, and they do not show termination selectivity of the temperature evolution.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(a–f), 4(d), p. 4–5; no As1 temperature series; C-001; C-003; C-008
- **Would settle it:** the same temperature series on the As1-class surface, and a measured hybridization gap or kink on the CeAs2-class branch compared with a model that includes the 4f states.
- **Summary:** a termination-dependent 4f response and its growth on cooling are shown; hybridization with the Dirac branch and termination selectivity of the temperature dependence are not.

### D-05: termination as a means of control

**Claim (verbatim).** "Our results identify surface termination as a microscopic means of controlling the interplay between Kondo correlations and topological boundary electrons." (Abstract)

**Check.** The experiment compares two cleavage outcomes; it does not select or tune the termination, and each outcome is one example (A-02). "Controlling" is therefore not demonstrated, and the claim also rests on A-03 and D-04, which are Partially Supported. What the data show is that cleaved CeCuAs2 gives two surface classes with different low-energy spectra.

**Strongest reading.** Cleavage produces two surface classes with different 4f and Dirac-like spectral features; whether the difference arises from termination and constitutes control of a Kondo–topology interplay is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1–3, p. 5 conclusion
- **Would settle it:** deliberate preparation of each termination (for example by cleave position control or surface treatment) with independent identification.
- **Summary:** two cleavage outcomes differ; termination is observed, not controlled.

### D-06: outlook

**Check.** "opening a route to engineer correlated surface quasiparticles in Ce-based materials" is an outlook with no evidence in the paper. It is testable only in principle (one would need to show engineered quasiparticles).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, asserted without evidence
- **Would settle it:** a demonstration of engineered surface states by controlled termination.
- **Summary:** an unsupported outlook sentence.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04 (D-05)
- Registry changes made in this phase: none
