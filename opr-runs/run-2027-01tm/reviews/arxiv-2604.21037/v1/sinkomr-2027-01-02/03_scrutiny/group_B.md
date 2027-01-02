# Group B

### B-01: Sb2Te3 gap of 0.22 eV

**Claim (verbatim).** "For antimony telluride, well-defined band-edges, with a band gap of ≈ 0.22 eV, is apparent, consistent with earlier reports" (Sec. IV, Fig. 2a)

**Internal evidence.** Fig. 2a marks Ev ≈ +0.05 V and Ec ≈ +0.27 V on a flat-bottomed curve. No criterion for the edges and no uncertainty are given.

**Literature.** Mohelsky et al. report Eg = 190 ± 10 meV at low temperature from optics [C-003], read as arXiv v2. A 77 K tunneling gap of 0.22 eV read by eye is compatible.

**Alternatives.** Tip-induced band bending could widen an apparent gap; not tested.

**Standard practice.** P-14: no edge criterion.

**Strongest reading.** Sb2Te3 shows a gap of about 0.2 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-003
- **Summary:** The flat region in dI/dV and the optical value agree.

### B-02: Gap closes in the superlattices

**Claim (verbatim).** "With the addition of antimonene layers, the energy band gap closes" (Summary (Sec. VII); Sec. IV)

**Internal evidence.** The superlattice curves in Fig. 2a are rounded V shapes with no flat floor, unlike Sb2Te3. Curves are offset with a dotted line at each minimum and no measured zero, so the residual conductance is not quantified.

**Literature.** Johannsen et al. report that the series evolves from semiconductors to semimetals [C-002] (abstract).

**Alternatives.** Thermal broadening at 77 K (about 3.5 kT ≈ 23 meV) is far below a 0.22 eV gap, so it cannot fill one. A very small residual gap would not be resolved.

**Standard practice.** A zero-conductance reference or log-scale plot would quantify it (optional).

**Strongest reading.** No gap of the size seen in Sb2Te3 remains for n = 2-4.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-002
- **Summary:** No flat gap region remains in any superlattice spectrum, consistent with earlier work.

### B-03: Extra states above EF

**Claim (verbatim).** "additional states emerge above the Fermi level, as indicated by downward pointing arrows" (Sec. IV, Fig. 2a)

**Internal evidence.** Bumps are visible near +0.22 V (n = 2) and +0.14 V (n = 4). The n = 3 curve has none, and the text says 'It is unclear why the feature only diminishes in the n = 3 sample.'

**Literature.** No outside source needed.

**Alternatives.** Tip states or position-dependent features could give a bump in one spectrum; the number of spectra and positions is not stated.

**Standard practice.** P-13: no replication stated.

**Strongest reading.** The plotted n = 2 and n = 4 spectra show a weak positive-bias feature; n = 3 does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Sec. IV
- **Would settle it:** Spectra from several positions and crystals for each n.
- **Summary:** Shown for n = 2 and 4 only; the paper itself notes the n = 3 exception.

### B-04: Gap closing driven by pz hybridization at Γ

**Claim (verbatim).** "Self-consistent GW calculations suggest that the antimonene-generated bandgap closing is driven by interlayer hybridization of Sb pz orbitals at the Γ point." (Summary; Sec. IV; SI)

**Internal evidence.** The calculation exists only for the n = 2 superlattice. No calculation of Sb2Te3 alone, of decoupled layers, or with interlayer coupling changed is shown, so closure cannot be attributed to a cause. Fig. 2c and S2 show which orbitals carry weight near Γ, which is composition, not a driver. Spin-orbit coupling is not mentioned in the methods (P-19).

**Literature.** In Sb2Te3 the low-energy extrema depend sensitively on calculation details, including spin-orbit strength [C-003].

**Alternatives.** Gap closing from semimetallic Sb2 layers simply contributing their own states (band overlap and charge transfer) is not excluded.

**Standard practice.** A mechanism claim needs a comparison with the proposed cause switched off (P-7).

**Strongest reading.** The calculated n = 2 cell is gapless, and antimonene pz states take part in the bands near the crossing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods; Fig. 2b,c; SI Sec. I A
- **Would settle it:** scGW (with spin-orbit coupling) for Sb2Te3, the superlattice, and the superlattice with interlayer hopping suppressed.
- **Summary:** Orbital weights of one superlattice do not show what closes the gap.

### B-05: Orbital character near 0.2 eV

**Check.** Fig. 2c and S2 show that the lowest peak at Γ+ and Γ- (about 0.08-0.16 eV on the computed axis) is dominated by Sb (Sb2) 5pz with smaller Sb2Te3-layer weight, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; Fig. S2
- **Summary:** The plotted decomposition shows the stated orbital weight.

### B-06: Computed DOS resembles dI/dV

**Claim (verbatim).** "comparing the experimental dI/dV spectrum for the n = 2 sample in Fig. 2(a) with the computed total DOS in Fig. 3(c), we observe that the two curves share similar spectral profiles and features." (Sec. V)

**Internal evidence.** Fig. 3c falls to its lowest values, close to the baseline, between about +0.15 and +0.55 eV. That is where the n = 2 dI/dV in Fig. 2a has its bump (about +0.1 to +0.45 V). Below EF, Fig. 3c has several sharp peaks and a deep dip near -0.9 eV, while dI/dV rises smoothly. The computed curve is a sum along Γ-M-K-Γ, not a Brillouin-zone integral.

**Literature.** No outside source needed.

**Alternatives.** Lifetime and tip broadening could smooth peaks but cannot create weight in a computed gap of 0.4 eV without also removing the other structure.

**Standard practice.** A comparison needs a zone-integrated DOS on the same energy axis, broadened to the measurement (P-9).

**Strongest reading.** Both curves have weight on both sides of EF. The paper itself calls the total DOS only an approximate description of dI/dV, and its Summary does not use this comparison.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. 3c; Sec. V
- **Would settle it:** Overlay of a k-integrated, broadened DOS with the dI/dV spectrum.
- **Summary:** The computed curve is near zero where dI/dV has its bump, and its sharp peaks are absent from dI/dV.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
