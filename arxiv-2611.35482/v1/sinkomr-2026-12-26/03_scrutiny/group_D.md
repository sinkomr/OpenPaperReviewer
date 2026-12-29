# Group D: DFT monomers and band gaps

### D-01: F interstitials preferred over Ba vacancy

**Claim (verbatim).** "the formation energies of the Fi interstitial defect configurations in Th:BaF2 are negative and substantially lower than those of the cation-vacancy configuration" (§3.2.1, Fig. 3b)

**Internal evidence.** Fig. 3b gives −10.71 and −9.92 eV (interstitials) and about +4.5 eV (Ba vacancy) at Δ = 0. Its single axis is "Δ=μF−μF-gas or Δ=μBa−μBa-bulk", two different variables, so the crossing near Δ ≈ −5 eV has no meaning. Read slopes are about −0.94 for the interstitial lines, while Eq. (1) gives −2 per eV of μF at fixed μBa. μTh is never specified. Eq. (4) as printed omits the elemental references. Derivation: with μBa + 2μF = μBaF2 and the Th source fixed (μTh + 4μF = μThF4), Eq. (1) gives Ef = Ed − E0 − μThF4 + μBaF2 and Eq. (2) gives Ef = Ed − E0 − μThF4 + 2μBaF2: both independent of μF. Their difference is (−10.71 − 4.5) eV + |Δf(BaF2)|, negative for any |Δf| below 15.2 eV; BaF2's formation enthalpy is near 12 eV (recalled, unverified).

**Literature.** Chemical potentials should be bounded by every competing phase (P-15; C-015, abstract only). The same ordering is reported for SrF2 in [28] (C-001).

**Alternatives.** The ordering could change with charge states or distant compensators, not explored.

**Standard practice.** P-15, P-16: state μTh, the DFT reference energies and the competing phases.

**Strongest reading.** Two nearest-neighbour fluorine interstitials are lower in energy than a Ba vacancy in these cells; the plotted absolute values and their dependence on μF are not meaningful.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2.3, Fig. 3b; derivation above
- **Would settle it:** Recompute with μTh fixed by ThF4 and plot one independent variable.
- **Summary:** The preference for F interstitials survives, but Fig. 3b mixes variables, leaves μTh unstated and its slopes do not match Eq. (1).

### D-02: 90° monomer favoured

**Claim (verbatim).** "both kinetic and thermodynamic factors favor formation of Th monomer defects in the 90◦ [ThBa ••-2Fi ′] configuration" (§3.2.1; conclusion)

**Internal evidence.** The 90° cell is 0.79 eV below the 180° cell (same composition, so independent of chemical potentials). The kinetic argument is only that the 90° relaxed cell is less distorted (Table 2: compare the two rows labelled Fin1 and Fin2, which are not identified as 90° or 180°). No barrier, path or dynamics is computed.

**Literature.** The authors' SrF2 study [28] (C-001) finds the 180° configuration preferable there while 90° is lower in energy, using the same distortion argument.

**Alternatives.** Formation kinetics could be set by F interstitial migration and capture, which lattice-constant changes do not measure.

**Standard practice.** P-17: nudged-elastic-band barriers for F hopping between the configurations.

**Strongest reading.** The 90° configuration is the lower-energy monomer of the two computed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §3.2.1, Table 2, Fig. 3b; C-001
- **Would settle it:** Migration barriers between 90° and 180° arrangements.
- **Summary:** The energetic preference is shown; the kinetic preference is inferred from small lattice distortion, which is not a kinetic quantity.

### D-03: PBE0 band gaps

**Claim (verbatim).** "PBE0 calculations give band gaps of 9.379 eV for BaF2 and 9.074 eV for the 90◦ interstitial-fluoride-compensated Th:BaF2 monomer model" (abstract; Fig. 3c,h)

**Internal evidence.** Fig. 3c and 3h print the gaps. Arithmetic: 1239.84/9.379 = 132.2 nm, 1239.84/9.074 = 136.6 nm, difference 4.4 nm. Settings are listed in §2.2; spin-orbit coupling and input files are not.

**Literature.** Hybrid functionals commonly underestimate fluoride gaps; [28] (C-001) reports PBE0 9.78 eV against 11.25 eV measured for SrF2.

**Alternatives.** Th-6d or 5f placement depends on functional and spin-orbit treatment.

**Standard practice.** P-18.

**Strongest reading.** These are the PBE0 Kohn-Sham gaps of the two stated cells; they are not measured absorption edges (the measured pure-crystal cut-off in Fig. 6c is near 139 nm, against 132 nm).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, 3h; §2.2
- **Summary:** The calculated gaps and conversions are reported consistently for the stated models.

### D-04: Edges below 148.4 nm support BaF2

**Claim (verbatim).** "both shorter than the nuclear transition wavelength of 148.4 nm, supporting further evaluation of BaF2 as a host for solid-state nuclear optical clocks" (abstract; conclusion)

**Internal evidence.** Margin: 9.074 − 1239.84/148.38 = 9.074 − 8.356 = 0.72 eV. The claim asks only for further evaluation. §3.2.1 says the requirement "may be met in theory" and lists defect states, impurities, surfaces and scattering as reasons real absorption may differ; §3.3 reports 64.43% for the pure crystal at 148.4 nm. Only the 90° monomer is computed for Th:BaF2, not the dimers of §3.2.2.

**Literature.** [28] (C-001) shows PBE0 missing the SrF2 experimental gap by about 1.5 eV; the usual error is toward underestimate, which does not work against the claim.

**Alternatives.** Dimer states, F centres, oxygen centres and colloids can absorb inside a wide gap. They limit what the gaps predict for a grown crystal, which the claim does not assert.

**Standard practice.** P-18, P-3: gaps for the preferred dimers and a measured doped spectrum would strengthen the case.

**Strongest reading.** As written: the ideal models' gaps exceed the transition energy, a reason to keep evaluating BaF2. It does not show that grown Th:BaF2 transmits at 148.4 nm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §3.2.1; §3.3; Fig. 3
- **Summary:** The ideal-model gaps support further evaluation, which is all the claim asks; they do not predict transmission of the grown doped crystal.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
