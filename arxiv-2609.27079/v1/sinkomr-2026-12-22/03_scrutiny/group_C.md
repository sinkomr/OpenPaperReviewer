# Group C: Dispersion and temperature

### C-01: flattening and a Mexican-hat profile

**Claim (verbatim).** "The quasiparticle dispersion exhibits a pronounced flattening and develops a Mexican-hat-like profile." (abstract)

**Internal evidence.** Fig. 3b, 110 K. Flattening is clear: the range of the fitted positions drops from about 50 meV at 0.7 ps to a few meV (plus a tilt) at 26.5 ps. The Mexican-hat form does not "develop". The paper's own black fit at 0.7 ps already has it, and most strongly: minimum 0.259 eV at k = 0, maxima about 0.312 eV at |k| about 0.05 A^-1. At 3.0 ps the hat depth is about 15 meV, at 26.5 ps 1-4 meV (reading ±3 meV) on a tilted background (about 0.248 eV at -0.06, 0.234 at +0.06 A^-1). The text calls the 0.7 ps curve an "upward-curving parabola" (p. 6).

**Literature.** None needed for the observation.

**Alternatives.** A single Lorentzian (p. 6) or two (Supplementary Note 2) applied to overlapping dispersive band-edge intensity and a flat feature gives a momentum-dependent centroid that bends as their weights change. Not tested.

**Standard practice.** Raw EDC stacks against momentum, fit uncertainties, and fits with other line shapes and backgrounds; energy resolution is 50 meV (P-3, P-6).

**Strongest reading.** The fitted dispersion flattens with delay; at 3 ps it has weak maxima near |k| = 0.035 A^-1.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, p. 6
- **Would settle it:** raw EDCs at fixed momenta across the claimed maxima at late delays, with peak uncertainties and alternative fit models.
- **Summary:** Flattening is shown; the Mexican-hat shape shrinks with delay rather than developing.

### C-02: shape indicates a BCS condensate

**Claim (verbatim).** "This shape is usually associated with Bogoliubov quasiparticles and therefore suggestive of a BCS-type exciton condensate state [16]." (p. 6)

**Internal evidence.** The shape is strongest at 0.7 ps, when carriers are hot and before the state is said to form (C-01). Only one branch is seen; no partner branch, no spectral-weight transfer.

**Literature.** Triola et al. compute gaps opening at the electron and hole chemical potentials with Bogoliubov-like branches, so a bent dispersion near a quasi-Fermi momentum is part of that theory; for three-dimensional topological insulators they estimate a gap below 1 meV [C-001]. An exciton population itself is expected to show valence-band-like dispersion below the conduction minimum [C-014]; a recent monolayer MnBi2Te4 study reports hole-like and camel-back shapes [C-013]. The late-time feature here is nearly flat and its Γ curvature is electron-like.

**Alternatives.** Fit mixing, renormalization of the band edge or surface state with carrier density.

**Standard practice.** Back-bending with particle-hole mixing at a consistent k_F (P-13, P-14).

**Strongest reading.** The shape does not exclude a condensate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-001; C-014
- **Would settle it:** observation of both Bogoliubov branches, or back-bending that appears only below a transition temperature and after carriers thermalise.
- **Summary:** A weak bend that is largest before formation does not indicate Bogoliubov quasiparticles.

### C-03: no flattening at room temperature

**Check.** Fig. 3c: at 300 K the curves keep a clear minimum with about 20-40 meV of rise across ±0.045 A^-1 at 3.0 and 26.5 ps, unlike the near-flat 110 K curve at 26.5 ps. Single-peak fits are used.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** The 300 K dispersion stays dispersive.

### C-04: room-temperature data confirm no pairing

**Claim (verbatim).** "This reflects the equilibrium dispersion observed in the parent MnBi2Te4, and confirms that the pairing of electrons and holes does not occur." (p. 7)

**Internal evidence.** Absence of flattening (C-03) is shown. No equilibrium parent-compound data are shown or cited at this sentence, and the parent is n-doped with a different E_F. The 300 K EDCs are broader and noisier, and a two-peak fit is rejected as unstable (Fig. 8b), so the two temperatures are analysed with different models.

**Literature.** The authors' earlier work describes the parent conduction-band intensity as broad and "nearly parabolic" [C-007], which does not establish the V shape.

**Alternatives.** Thermal broadening or faster relaxation hiding a weak feature; a flat feature that depends on E_F or density rather than pairing.

**Standard practice.** A temperature series through the estimated Tc with one analysis model (P-4, P-5).

**Strongest reading.** At 300 K no flat feature is resolved.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c, 8; C-007
- **Would settle it:** spectra at several temperatures between 110 and 300 K, fitted identically.
- **Summary:** Not resolving a feature at 300 K does not confirm absence of pairing.

### C-05: room-temperature shift of 25 meV

**Claim (verbatim).** "However, the BCB edge is shifted by 25 meV downwards with time delay" (p. 7)

**Internal evidence.** Fig. 3c, k = 0: about 0.245 eV at 0.7 ps and 0.180 eV at 26.5 ps, a shift of about 65 meV. Fig. 8c, the fit the text points to: about 0.263 to 0.180 eV, about 83 meV. Only the 3.0 to 26.5 ps step (about 16 meV) is near the quoted size. Reading uncertainty about ±5 meV.

**Literature.** None needed.

**Alternatives.** The 25 meV may refer to an unstated delay interval: from about 2 ps to 26.5 ps, Fig. 8c falls by about this much. The sentence gives the shift "with time delay" beside a double-exponential fit of the whole trace, including τ1 = 0.84 ps. No conclusion uses the value 25 meV: the 110 K upper peak also cools by about 120 meV (Fig. 2b), and the no-pairing argument rests on dispersion shape (p. 7, Fig. 3c). The number needs correcting, which makes this Minor.

**Standard practice.** Quote the interval and uncertainty (P-10).

**Strongest reading.** The 300 K peak moves down by 65-85 meV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c, 8c
- **Would settle it:** the definition and interval of the 25 meV value.
- **Summary:** The paper's figures show a 65-83 meV shift over the plotted delays, not 25 meV.

### C-06: faster rise at 300 K reflects coherence at 110 K

**Claim (verbatim).** "we speculate that this difference emerges from the accumulation of quantum coherence in the transient state below the EC transition temperature [39]." (p. 7)

**Internal evidence.** Fig. 3d shows a later rise at 110 K at 0.23-0.13 eV. No coherence is measured. It is labelled as speculation.

**Literature.** Sobota et al. find no pronounced temperature dependence of the initial rise between 40 and 200 K in Bi2Se3 at low fluence, while decay rates depend strongly on temperature and energy [C-010]; this is a different material, fluence and range. Ref. 39 (polariton condensate) was not opened.

**Alternatives.** Temperature-dependent phonon population and scattering, different E_F or gap at 300 K, stronger relaxation out of the window shortening the apparent rise.

**Standard practice.** A temperature series locating an onset (P-15).

**Strongest reading.** The buildup near the band edge is slower at 110 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d; C-010
- **Would settle it:** rise time against temperature showing a break at Tc.
- **Summary:** Speculative; ordinary thermal explanations are not excluded.

### C-07: Mott transition and gap renormalization at 300 K

**Claim (verbatim).** "This is consistent with the formation of electrons and holes in the high-density regime, beyond the Mott transition, causing a large band gap renormalization [35–37]." (p. 7)

**Internal evidence.** No carrier density or Mott density is estimated, and only a conduction-side peak position is tracked, not a gap. The shift is stated as 25 meV (C-05) and called large.

**Literature.** Refs. 35-37 concern two-dimensional semiconductors and were not opened.

**Alternatives.** Carrier cooling in an unresolved multi-band manifold, which the paper itself mentions for the BCB (p. 6).

**Standard practice.** Density estimate and both band edges (P-5).

**Strongest reading.** A downward shift that renormalization could contribute to.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, Fig. 8c
- **Would settle it:** excitation-density estimate and shifts of both band edges.
- **Summary:** Neither a density nor a gap change is determined.

### C-08: valence band also modified

**Claim (verbatim).** "In Supplementary Note 3, we show that the BVB is also modified at long delays, providing additional evidence consistent with this interpretation." (p. 6)

**Internal evidence.** Note 3 says the MDC positions stay fixed and become unreliable near the top. The remaining evidence is a visual change in second-derivative maps (Fig. 7c), with no quantification, noise estimate or parameters.

**Literature.** None.

**Alternatives.** Noise, second-derivative artefacts, pump-induced depletion or broadening.

**Standard practice.** EDCs at the band top with fitted shift and uncertainty (P-6, P-13).

**Strongest reading.** The second-derivative intensity near the top looks different after excitation; the note itself says "suggesting".

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Would settle it:** raw EDCs at k = 0 for the valence band at each delay.
- **Summary:** An unquantified second-derivative change.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
