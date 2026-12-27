# Phase 3, Group A: Samples, structure and the transition

### A-01: Lattice parameters and cell volume

**Claim (verbatim).** "confirms a monoclinic structure (C2/m space group) with lattice parameters a ~13.86 Å, b ~3.48 Å, c ~18.63 Å, 𝛽 ~109.04º and unit cell volume ~ 852.29Å3." (p. 4)

**Internal evidence.** Fig. S1a shows a Rietveld fit with χ² ~ 1.44 and a flat difference curve. The C2/m assignment and the lattice parameters are consistent with each other.
- Recomputing V = abc·sinβ from the quoted values gives 13.86 × 3.48 × 18.63 × sin(109.04°) = 849.4 Å³, against the quoted 852.29 Å³.
- Rounding of the quoted parameters moves V by at most about 0.2% (about 851 Å³), so the quoted volume does not follow from the quoted parameters.
- The HR-TEM spacing d(201) = 0.57 nm (SI p. 3) agrees with these parameters: the monoclinic formula gives 0.557 nm.

**Literature.** The structure is from [36] and [21]. Not opened in this run; nothing here depends on them.

**Alternatives.** None relevant.

**Standard practice.** Refined parameters normally carry uncertainties (P-3). None are given.

**Strongest reading.** C2/m with a ≈ 13.86, b ≈ 3.48, c ≈ 18.63 Å and β ≈ 109.0° is established. The volume quoted is about 0.3% higher than these parameters give.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 4; Fig. S1a
- **Would settle it:** the refined parameters with uncertainties, and the refined volume.
- **Summary:** The structure and lattice parameters are shown, but the quoted volume (852.29 Å³) does not follow from them (849.4 Å³).

### A-02: Phase purity

**Check.** Fig. S1a shows no unindexed peaks at the plotted scale and a flat difference curve. This supports phase purity at XRD sensitivity, which is typically about 1–5% for minority phases (unverified judgement). EDX maps (Fig. S1c) are qualitative and give no composition numbers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The Rietveld fit in Fig. S1a shows no extra peaks, which supports phase purity at XRD sensitivity.

### A-03: Cp anomaly at 61 ± 1 K

**Claim (verbatim).** "A clear kink in Cp(T) is observed at TICDW ~ 61±1 K, marking the onset of the ICDW transition" (p. 5)

**Internal evidence.** The Fig. 2a inset (56–64 K) shows a peak of about 5 µJ/K above the background, with its maximum at 60.5 ± 0.5 K (read from a 300 dpi crop). This agrees with the stated 61 ± 1 K. The anomaly is well above the point scatter (about 1 µJ/K). Cp is given in µJ/K with no sample mass, so no entropy or jump can be compared with the literature. The ± 1 K is not explained.

**Literature.** The paper cites a 52.9–62 K range that depends on disorder [13, 19–21]. That is consistent with 61 K. Not opened here.

**Alternatives.** The thermometer offset in the PPMS is not stated (P-5). It is unlikely to exceed about 1 K.

**Standard practice.** Normally: Cp per mole, sample mass, number of samples (P-20). None are given; they are optional for the onset temperature.

**Strongest reading.** A heat-capacity anomaly at about 60.5–61 K, consistent with the known CDW transition.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a inset
- **Summary:** The Fig. 2a inset shows a clear Cp peak at 60.5 ± 0.5 K, consistent with the stated 61 ± 1 K.

### A-04: Resistance anomaly

**Check.** In Fig. 2b, dR/dT (lower inset) drops from about 1.3 to about 0 (×10⁻⁴ Ω/K) between about 58 and 62 K. The R(T) inset shows a weak change of slope; "upturn" overstates what is visible. The anomaly temperature agrees with the Cp anomaly (A-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The dR/dT dip at about 58–62 K in Fig. 2b corroborates the Cp anomaly.

### A-05: An incommensurate CDW transition at ~61 K

**Claim (verbatim).** "Heat-capacity and electrical transport measurements identify an incommensurate CDW transition at ~ 61 K." (Abstract)

**Internal evidence.** Cp and R locate a transition at about 61 K (A-03, A-04). Neither measurement can determine incommensurability, which needs diffraction or a local probe. The paper takes it from q_CDW = (0, 0.483, 0) (p. 2, [19]).

**Literature.** Watson et al. [20], opened in this run, describe the CDW in Ta2NiSe7 as "ordering at a large wavevector of q=(0,0.483,0)" [C-001]. That wavevector is incommensurate. Ref. [19] was not reached.

**Alternatives.** The transition at this temperature in this compound is the established CDW transition. No alternative transition is suggested.

**Standard practice.** No diffraction across TICDW on these crystals (P-13). The claim is acceptable in the sense "identify the known ICDW transition".

**Strongest reading.** The Cp and R anomalies at about 61 K mark the known incommensurate CDW transition. Its incommensurability comes from the literature, not from these measurements.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b; C-001
- **Summary:** Cp and R locate the transition at about 61 K. Its incommensurability is established by the cited literature, not by these measurements.

### A-06: Gap ratios

**Check.** Recomputed: 2Δ/kBT = 2 × 41 meV / (0.08617 meV/K × 61 K) = 15.6, and Δ/(kB θD) = 41 / (0.08617 × 210) = 2.27. Both agree with ~16 and ~2.2. The second ratio is written "ħθD", a dimensional slip (cosmetic): kB θD is meant. Whether the 41 meV STM value is Δ or 2Δ could not be checked, because [23] was not reached. If it is the full gap 2Δ, the first ratio is about 7.8. Either value is well above 3.52.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Summary:** The arithmetic reproduces both ratios. Whether the 41 meV input is Δ or 2Δ is unverified, but either way the ratio exceeds 3.52.

### A-07: "Strong coupling limit" from the gap ratio

**Claim (verbatim).** "implying that Ta2NiSe7 resides in a strong coupling limits.[27] Hence, an alternative mechanism involving strong e-ph coupling is expected to play a crucial role in stabilizing the CDW state." (pp. 2–3)

**Internal evidence.** The only input is the ratio in A-06. The ratio 3.52 is the mean-field BCS value, and it compares the gap with the mean-field transition temperature. In a quasi-1D system, which the paper stresses that Ta2NiSe7 is, fluctuations push the actual ordering temperature below the mean-field value. A ratio well above 3.52 is then expected whatever the coupling strength. The paper does not consider this.
- The STM gap is measured at 4.2 K and at a surface.
- The second criterion, Δ/kBθD > 1, compares an electronic gap with the Debye energy. The paper does not explain why it marks strong e-ph coupling.

**Literature.** [27] was not reached (APS blocked), so whether [27] makes this argument, and in what terms, is unverified.

**Alternatives.** Tc suppressed by fluctuations in a quasi-1D system. Gap inhomogeneity at the surface. Neither is excluded.

**Standard practice.** The strong-coupling attribution is normally supported by an independent estimate of the coupling, such as the coherence length or an e-ph calculation (P-8).

**Strongest reading.** The CDW gap is large compared with kB TICDW, far beyond weak-coupling mean-field theory. That is consistent with strong coupling but does not by itself establish it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; p. 3 (the paper's own quasi-1D framing)
- **Would settle it:** an independent estimate of the e-ph coupling (e.g. DFPT λ_q) or of the mean-field temperature, set against TICDW.
- **Summary:** A large gap ratio fits strong coupling, but in a quasi-1D system fluctuation-suppressed Tc gives the same ratio. Not excluded.

### A-08: FSN insufficient

**Check.** The Watson et al. ARPES study [20], opened in this run, reports "a total absence of any plausible nesting of states at the primary CDW wavevector q" [C-001]. This supports the statement that nesting at q does not account for the CDW. The sentence attributes the conclusion to [27], which could not be reached, so its attribution is unverified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** The ARPES study [20], opened here, finds no nesting at q, which supports the statement. The attribution to [27] is unverified.

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-05, A-07
- Registry changes made in this phase: none
