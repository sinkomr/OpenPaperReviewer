# Phase 3: Group E, Damage mechanism

### E-01: 300 keV displaces N, not Ga

**Check.** Consistent with fig. S18.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ref 33 states that 100-401 keV electrons displace only N.

### E-02: maximum energy transfers

**Claim (verbatim).** "the maximum transfer energies are: Emax,N ≈ 44 eV ... Emax,Ga ≈ 9 eV." (S8, p. 14 of the supplement; fig. S18)

**Internal evidence.** E_max = 2ME(E + 2mc²)/[(M+m)²c² + 2ME] with E = 0.300 MeV, Mc² = 13.05 GeV (N), 64.9 GeV (Ga): 60.8 and 12.2 eV. Fig. S18 is low by the same factor at 300 keV and about twofold at 1 MeV (310 eV for N computed). Ga stays below the 18 eV lower band edge, so the qualitative conclusion holds.

**Literature.** The same kinematics reproduces the review's 11.61 eV for carbon at 60 keV [C-013].

**Alternatives.** None.

**Standard practice.** - (P-3, P-12)

**Strongest reading.** N is above and Ga below the quoted thresholds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: eq. S28; C-013
- **Would settle it:** Recompute S8 and fig. S18.
- **Summary:** Eq. S28 itself gives 61 eV (N) and 12 eV (Ga) at 300 keV.

### E-03: Ga displacement

**Claim (verbatim).** "the dislocation climb observed here implicates Ga displacement, a clear departure from conventional knock-on predictions" (p. 6)

**Internal evidence.** Removing GaN columns requires Ga to leave. E_max for Ga (12 eV) is below the plotted bulk thresholds (18-39 eV).

**Literature.** Core-atom thresholds were not measured or computed.

**Alternatives.** Lower thresholds for undercoordinated or strained core atoms and surface atoms; ionisation-assisted migration [C-013].

**Standard practice.** Threshold calculation for core sites. (P-6, P-12)

**Strongest reading.** Ga atoms are moved under this exposure, by a route not identified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2G; fig. S18
- **Would settle it:** Core-site displacement thresholds, or climb versus beam energy.
- **Summary:** Climb that keeps stoichiometry must move Ga; departure holds only against bulk thresholds, which need not apply at a core.

### E-04: concurrent radiolysis and knock-on

**Claim (verbatim).** "The high dose rate delivered by the focused beam ensures that knock-on events may occur concurrently, at which point the effective displacement threshold for Ga is substantially reduced." (p. 6)

**Internal evidence.** e/I = 1.6×10^-19 C / 4×10^-11 A = 4 ns between electrons in the whole probe. Valence excitations in a semiconductor typically relax far faster (recollection, not verified here), so two events would rarely overlap. No threshold reduction is calculated or measured. A single electron could do both, but that does not depend on dose rate.

**Literature.** The Susi review reports damage below knock-on thresholds in hBN and MoS2 attributed to excitations [C-013]; it does not establish this for Ga in GaN.

**Alternatives.** Long-lived trapped charge or Fermi-level shift [C-002]; surface or core-site knock-on.

**Standard practice.** Dose-rate series at fixed total dose. (P-6, P-12)

**Strongest reading.** Excitation may assist displacement; the dose-rate mechanism is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-013
- **Would settle it:** Climb per electron versus beam current at fixed dose; concurrency predicts a superlinear rate.
- **Summary:** At 40 pA electrons arrive 4 ns apart on average, long after electronic excitations usually decay; no test is made.

### E-05: high current density essential

**Claim (verbatim).** "prolonged irradiation with a parallel beam and large-area scanning irradiation, as previously reported (29,36), induces extremely limited change over a longer timescale, confirming that the high local current density of the focused beam is essential." (p. 6)

**Internal evidence.** No parallel-beam or raster control in this work.

**Literature.** Ref 29 (abstract) reports beam-triggered core motion; ref 36 (abstract) reports that 300 keV beam damage produces 4-ring structures [C-002, C-010]. Full texts were not read, so what they say about rates is unverified.

**Alternatives.** Total dose at the core differs by orders of magnitude between the modes, without any threshold in current density.

**Standard practice.** Equal-dose comparison. (P-5)

**Strongest reading.** A focused probe delivers far more dose to a core per unit time.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002, C-010
- **Would settle it:** Raster and stationary exposures at equal dose on equivalent cores.
- **Summary:** The abstracts report beam-induced core changes, not their absence, and no current-density series is shown.

### E-06: beam heating negligible

**Check.** Recomputed 1.6×10^-6 K. Setting the sink distance to the beam radius is unphysical; with R0 = 1 µm the result is about 5×10^-5 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The estimate is about 10^-6 K and stays below 10^-3 K with a micrometre-scale sink distance or much lower conductivity.

### E-07: sputtering ruled out

**Claim (verbatim).** "Alternative mechanisms, including beam-induced heating and surface sputtering, are ruled out by quantitative analysis (supplementary text sessions 9 and 10)." (p. 6; S10)

**Internal evidence.** S10 takes a 10 µs raster dwell. Irradiation here is stationary for 10-30 s. Flux 5.1×10^8 e nm^-2 s^-1 × 30 s × σ (1.3×10^-10 nm²) = 2.0 events per exposed surface N atom; about 6 N atoms per monolayer lie in the footprint. (Using the paper's whole-thickness yield instead gives about 3×10^3 displacements.) Also N_N = 3.0×10^3 nm^-2 is the areal density of all atoms; N alone is 1.5×10^3. Heating is handled by E-06. Loss of a few N atoms per surface site, out of about 66 per column through 34 nm (S2), cannot by itself lengthen a through-thickness ribbon, so the conclusion that surface sputtering does not explain the climb survives; the estimate offered for it does not.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Sputtered sites may be refilled, or surface loss may not affect the core through 34 nm.

**Standard practice.** Evaluate at the exposure actually used, with a threshold-integrated cross-section. (P-3, P-12)

**Strongest reading.** Heating is negligible. Sputtering is not excluded by the estimate given.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S10, eqs. S36-S40
- **Would settle it:** Thickness change under the probe by EELS or HAADF intensity after a 30 s exposure.
- **Summary:** The paper's own cross-section gives about two sputtering events per surface N atom in a 30 s stationary exposure; S10 used a 10 µs imaging dwell.

### E-08: REDR too weak

**Claim (verbatim).** "We also note that the recombination enhanced defects reaction (REDR) mechanism (24,25) transfers only a limited amount of energy, making it difficult to obtain metastable core configurations." (p. 6)

**Internal evidence.** Asserted. REDR is a glide mechanism; the observed motion here is climb, which needs defect transport, a different reason to set it aside.

**Literature.** Ref 24 reports fault expansion and shrinkage with irradiation intensity [C-003]; ref 25 reports ribbon shrinkage [C-004]. Full texts not read.

**Alternatives.** -

**Standard practice.** Energy comparison.

**Strongest reading.** REDR enhances glide and does not by itself supply atoms or vacancies for climb.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003, C-004
- **Would settle it:** Argue from the climb/glide distinction.
- **Summary:** The cited abstracts report beam-enhanced glide that changes fault widths and do not state this limit.

### E-09: core defects are vacancies

**Claim (verbatim).** "the point defects confined to the dislocation core region are primarily Ga vacancies and N vacancies. Interstitial atoms are expected to remain within the surrounding lattice or leave the film" (p. 5)

**Internal evidence.** HAADF in projection over 34 nm does not identify vacancies by species; N is barely visible.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Interstitial absorption; antisites.

**Standard practice.** Spectroscopy or intensity quantification. (P-6)

**Strongest reading.** Climb direction is consistent with net vacancy absorption.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** Column intensity quantification or EELS at the core before and after.
- **Summary:** No defect species or location is measured.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
