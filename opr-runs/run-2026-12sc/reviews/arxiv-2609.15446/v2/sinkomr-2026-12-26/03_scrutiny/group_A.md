# Group A: Material, structure and transport

### A-01: Decoupled, doped NbSe2 sheets in a 3D crystal

**Claim (verbatim).** "layered misfit compounds composed of alternating transition metal dichalcogenide and rocksalt layers, which host extremely doped, electronically decoupled NbSe2 sheets within a three-dimensional crystal." (Abstract)

**Internal evidence.** Imported from [11], [12]; not measured here beyond topography.

**Literature.** [12] (preprint read) reports charge transfer of about 0.57 e per Nb in 1T2H, ARPES with no kz dispersion in 1T2H, and Hall data for both [C-001]. [11] describes both compounds as stacks of almost decoupled layers [C-002]. For 1T1H, [12] notes a lower doping than formal (La vacancies about 11%).

**Alternatives.** None needed for this scope.

**Standard practice.** Adequate as a cited background statement.

**Strongest reading.** As written, for the doping and quasi-2D character shown in [11], [12].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Summary:** Earlier ARPES, Hall and critical-field work supports strongly doped, weakly coupled NbSe2 layers.

### A-02: 0.6 e per NbSe2 and 0.3 eV shift

**Check.** [12] gives 0.57 e per Nb in 1T2H from stoichiometry, Hall and ARPES [C-001]; consistent. The energy shift follows Fig. 2. The SI later uses 0.46 e per Nb for the 1T2H calculation, a difference noted under C-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Matches the cited measurement.

### A-03: Cleaved surfaces are NbSe2 terminated

**Check.** Fig. 3a shows an atomically resolved hexagonal lattice; [12] reports the same procedure (LaSe half-layer swept off by the tip) [C-001]. That work also states that this surface layer is doped from one side only, which matters for B-03 and B-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a; C-001
- **Summary:** Topography and earlier work support an H-NbSe2 termination.

### A-04: Stripe width equals one structural layer

**Claim (verbatim).** "The stripe heights vary, while the minimum stripe width is approximately equal to the thickness of a single structural layer." (p. 2)

**Internal evidence.** Fig. 3b is 200 nm wide; its visible stripes are of order 5 nm and wider. The 12 nm profile (Fig. 3c) has features 1.5-4 nm wide drawn over a schematic with a 1.2 nm period; no periodic 1.2 nm corrugation is evident, and no Fourier analysis or higher-magnification image is shown. The preceding "atomic resolution" wording on p. 4 cannot be judged from a 200 nm image.

**Literature.** [11] gives about 1.2 nm for one LaSe plus NbSe2 stack [C-002].

**Alternatives.** Stripes may be cleavage terraces or tip convolution; the profile does not exclude either.

**Standard practice.** A side surface is normally identified with an image resolving the layer period or its Fourier peak (P-6).

**Strongest reading.** The surface is striped, consistent with a fractured layered crystal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c
- **Would settle it:** A smaller-area image of the side surface with a Fourier peak at the 1.2 nm layer period.
- **Summary:** Striped morphology is shown; a single-layer minimum width is not clearly demonstrated.

### A-05: Nominal Tc 4.1 K and 1.2 K

**Check.** Fig. 4a and 4d insets show transitions near 4.0 K and 1.23 K. The Tc criterion is not defined, and p. 4 uses 1.3 K for the 1T1H BCS curve (see B-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a,d
- **Summary:** Matches the resistive transitions shown.

### A-06: RRR correlates with Tc

**Claim (verbatim).** "We observe a clear correlation between the residual-resistance ratio (RRR) and the critical temperature" (p. 2-3)

**Internal evidence.** Digitizing the eight points of the inset gives Pearson r = 0.84 (Spearman 0.83; permutation p about 0.005); without the lowest-Tc point r = 0.88, slope falling from 0.44 to 0.27 per K. So the trend is real for these eight samples. Gaps: no error bars, sample list or Tc criterion; the inset spans 1.2-5.6 K whereas the text gives "onset Tc varies from 5.3 K down to 1.5 K". Separately, the 1T2H resistivity axis (residual about 49 µΩ·m) is implausible: with a layer spacing d of about 0.9 nm, the sum over pockets of kF·l = d/(ρ e²/h) is about 0.5, below the Ioffe-Regel scale [C-013], and with the 4.7e21 cm⁻³ Hall density of [12] the 300 K mobility would be about 0.06 cm²/Vs. µΩ·cm would give ordinary values. This does not affect RRR, a ratio.

**Literature.** [11] reports RRR 5.5 at Tc 5.7 K for 1T2H [C-002], in line with the trend.

**Alternatives.** RRR may track La vacancies, which change doping as well as scattering.

**Standard practice.** Sample table with Tc, RRR and criterion (P-7).

**Strongest reading.** A positive correlation across eight 1T2H samples.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a inset
- **Summary:** Eight digitized points give r of about 0.84; sample details and the resistivity unit need correction.

### A-07: Correlation unexpected for conventional BCS

**Claim (verbatim).** "This is not expected in a conventional BCS superconductor, which is immune to weak disorder according to Anderson’s theorem [15]." (p. 3)

**Internal evidence.** Anderson's theorem applies to isotropic s-wave pairing with fixed density of states. The paper's own calculation gives a multiband, anisotropic (if weakly) gap, and the disorder here may change doping.

**Literature.** Electron irradiation lowers Tc of bulk 2H-NbSe2 from 7.25 K to 4.8 K at the highest dose, which those authors explain with multiband s-wave gaps and some interband coupling [C-012].

**Authors' possible reply.** The reduction here (onset 5.3 to 1.5 K, p. 3) is far larger than in irradiated 2H-NbSe2 (about one third), and the samples have nearly the same XRF composition (p. 4). This makes gap averaging alone an unlikely full explanation; it does not exclude carrier-density changes (no Hall data per sample, XRF precision not stated) or a magnetic contaminant (p. 6).

**Alternatives.** Gap-anisotropy averaging, change of carrier density by La vacancies, disorder-enhanced Coulomb repulsion, or a magnetic contaminant (acknowledged on p. 6).

**Standard practice.** These are excluded before invoking a sign-changing order parameter (P-10).

**Strongest reading.** An isotropic single-gap s-wave superconductor at fixed doping would not show this.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II B and II D; C-012
- **Would settle it:** Controlled non-magnetic disorder (irradiation) with Hall density monitored, compared with pair-breaking theory.
- **Summary:** Holds only for isotropic single-gap pairing at fixed doping; conventional multiband NbSe2 loses Tc with disorder.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05, A-06
- Registry changes made in this phase: none
