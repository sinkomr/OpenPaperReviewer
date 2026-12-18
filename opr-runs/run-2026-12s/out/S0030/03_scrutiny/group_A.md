# Group A: Samples, structure and background

### A-01: Phase purity from PXRD

**Check.** Fig. 3a (sample A) is fitted by a single $Fm\bar{3}m$ Pawley phase with small residuals; the combined A–E sample measured by neutrons (Fig. 3b,c, 40 K) also shows only peaks of the cubic phase, so there is no sign of a second crystalline phase in either probe. A lab PXRD scan cannot rule out amorphous or minor (a few per cent) phases, and the paper says only "significant quantities", which is how it is hedged.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Single cubic phase in PXRD of sample A and in the neutron pattern of A–E; claim is appropriately hedged.

### A-02: PXRD cell parameters and hydration

**Check.** The range 10.545–10.560 Å is stated for five batches without a per-batch table; Fig. 3a shows only A. The range is narrow (Δa/a ≈ 0.14 %), so the batches are crystallographically close. That this "is in accord with … high hydration [18]" rests on a relation in Ref. 18 that I could read only at abstract level (C-004), whose abstract confirms hydration-dependent crystal structure but not the numbers. The ambient PXRD cell is 0.053–0.068 Å (0.50–0.64 %) larger than the 40 K neutron cell, 10.4922(4) Å (Table 1); the PXRD was recorded at ambient temperature and the neutron cell at 40 K, so thermal contraction contributes an unknown part of that difference (all of it would need a mean linear coefficient of 2.0–2.5 × 10$^{-5}$ K$^{-1}$ over ≈ 255 K, calculation), and the difference alone does not show a different hydration (see D-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Narrow batch range; the "high hydration" link rests on Ref. 18 values not opened; the 40 K neutron cell is smaller than the ambient cells, mixing temperature and hydration (D-05).

### A-03: Nuclear-structure model used to set the moment scale

**Claim (verbatim).** "The overall fit accounts for all peaks present in the diffraction pattern, with deviations in intensity originating from the approximations made." (Sec. 3.1, p. 4; Fig. 3b; Table 1)

**Internal evidence.** Every peak in Fig. 3b is indexed ($Fm\bar{3}m$), and R$_{wp}$ = 2.05 is quoted, but the difference curve in Fig. 3b has visible structure at d ≈ 1.75 Å, ≈ 2.62 Å ((400)) and ≈ 3.05 Å ((222)) (readings ± 0.05 Å), and R$_{wp}$ is not interpretable alone because a large hydrogen background lowers it [C-013]. No R$_p$, R$_{Bragg}$ or χ² is given. Table 1 constrains B$_{eq}$ equal for all atoms, fixes the vacancy fraction at 1/3 and omits interstitial water and its hydrogen. Bond lengths recomputed from Table 1 (a = 10.4922 Å): Cr–C = 0.1896 × 10.4922 = 1.989 Å; C–N = (0.3024 − 0.1896) × 10.4922 = 1.184 Å with an uncertainty of 0.016 Å, at the upper constraint (1.10–1.18 Å, p. 4); Co–N = 2.073 Å. The authors' statement that the deviations come from "the approximations made" (omitted water, constraints) is plausible but not tested by a refinement that includes water.

**Literature.** The paper cites the difficulty of stable Rietveld fits of PBAs as well known (Ref. 42, not opened).

**Alternatives.** Misfit could come from interstitial water and hydrogen (the sample is hydrogenous), from a hydration state that differs from the model, or from the constraints. Nothing in the paper separates these.

**Standard practice.** Report R$_p$, R$_{Bragg}$ and χ², and show how the quantities used downstream (here the absolute scale for the moments) respond to the model's simplifications (P-24, P-26).

**Strongest reading.** All reflections are accounted for by one cubic phase; the intensity misfit is real and not yet attributed by test.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b difference curve, Table 1, Sec. 3.1 p. 4; C-013
- **Would settle it:** a refinement with interstitial water included (or a deuterated sample), with the scale factor and the moments compared between the two models.
- **Summary:** All peaks are indexed, but the intensity misfit is attributed to approximations without a test, and the same model sets the moment scale.

### A-04: Broad diffuse feature near (100)

**Check.** Fig. 3c inset (40 K, one bank) shows a broad maximum near d ≈ 10.4 Å (reading ± 0.3 Å), consistent with the (100) position of the cubic cell (d = a = 10.4922 Å). The feature is weak and sits near the end of the plotted window (the curve drops steeply at d ≈ 12.8 Å), so its shape is partly set by the window edge. Its existence is clear in the figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A broad maximum at d ≈ 10.4 Å is visible in Fig. 3c; it is one bank at one temperature.

### A-05: The (100) feature implies vacancy correlations

**Claim (verbatim).** "implying the presence of vacancy correlations" (Sec. 3.3, p. 5–6)

**Internal evidence.** The only evidence is Fig. 3c's inset. The paper does not compute the powder pattern from its own simulated configurations at A = 1, logB = 0.25 and compare it with the observed feature (position, width, intensity), and it shows no temperature dependence or second bank. The feature is also not shown for the 1.5 K data.

**Literature.** The paper cites Refs. 27 and 28 for diffuse maxima at primitive superlattice positions from vacancy correlations; Ref. 27's abstract supports non-random vacancy order that is hidden from powder analysis [C-003]. Ref. 25's abstract attributes diffuse scattering in the Co compound to water and vacancies together, including an oxygen-clustering model [C-001]. Ref. 24 and Ref. 43 are cited as having seen a similar feature (abstract of Ref. 24 does not mention one [C-006]).

**Alternatives.** Short-range order of interstitial or coordinated water (as Ref. 25's RMC analysis proposes), a combined water–vacancy correlation, sample-environment and background contributions near the end of the time-of-flight window, or small-angle-like scattering from particle morphology.

**Standard practice.** A structural inference of this kind is normally tested by calculating the scattering expected from the model and by showing the feature in more than one bank or temperature (P-7, P-30).

**Strongest reading.** A broad diffuse maximum is present at (100), compatible with, but not specific to, vacancy correlations. The paper's own downstream conclusions are phrased conditionally ("any vacancy correlations present").

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c inset, Sec. 3.3 p. 5–6; C-001; C-003
- **Would settle it:** the powder pattern computed from the simulated configurations (A = 1, logB = 0.25) overlaid on the (100) feature, with the feature shown in a second bank.
- **Summary:** The feature is real and compatible with vacancy order, but water correlations give the same signature and no calculation links the two.

### A-06: Powder averaging hides vacancy diffuse scattering

**Check.** Ref. 27's abstract states that non-random vacancy arrangements are "hidden from conventional crystallographic powder analysis" [C-003]; that diffuse scattering from such correlations is spread over a sphere in a powder average is standard diffraction physics. The detail of broad maxima at primitive superlattice positions was not in the abstract.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ref. 27's abstract supports vacancy order being hidden from powder analysis; the superlattice-maxima detail was not checked.

### A-07: Long-range order is common in PBAs

**Check.** Background statement, textbook-level (the paper cites [16], a book chapter, which I did not open); the paper's own Introduction lists many PBAs ordering at 10–150 K and room-temperature V[Cr]. Not tied to any conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Common knowledge, consistent with the paper's cited examples.

### A-08: PBAs deviate from the cubic parent structure

**Check.** Background statement about structural departures (vacancies, distortions); Ref. 27's abstract (vacancy arrangements) and Refs. 1, 9, 30 (not opened) are consistent. Not tied to any conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Background, consistent with the cited vacancy literature.

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02 (B-05), A-03 (C-05), A-04 (A-05), A-05 (E-01, F-06, G-07)
- Registry changes made in this phase: none
