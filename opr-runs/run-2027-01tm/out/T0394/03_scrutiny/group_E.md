# Group E: Phonons and mechanism

### E-01: Superstructure below TMIT

**Check.** Fig. 4b shows elastic intensity at (4.5, 4.5, 0) vanishing near 102 K (SM S1), consistent with [17] [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Clear onset of the superlattice intensity.

### E-02: No temperature dependence near qCDW

**Claim (verbatim).** "The observed phonon mode around qCDW reveal no temperature dependence (∼10 meV for all temperatures close to qCDW , Sec. S1)." (p. 4)

**Internal evidence.** SM Fig. S2 gives the mode at h = 0.45 as about 9.36 meV (20 K), 9.24 meV (95 K) and 9.01 meV (115 K), with bars of roughly ±0.03 meV. That is a 0.35 meV (4 %) change, lowest nearest above TMIT. The p. 4 text also calls the Fig. 4a scan h = 4.45 where the figure says 0.45.

**Literature.** None needed.

**Alternatives.** An energy-zero drift. SM S1 gives an instrumental accuracy of about 0.2 meV and an elastic-line shift of 0.45 meV in Fig. 4a, which it calls instrumental; the 0.35 meV change is of that order.

**Standard practice.** Quote the shift with its uncertainty (P-2, P-6).

**Strongest reading.** No large softening at h = 0.45; a small temperature dependence is present.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM S1, Fig. S2
- **Would settle it:** peak energies and errors at finer temperature steps.
- **Summary:** No large softening; the 0.35 meV change exceeds the fit errors but is comparable to the instrumental uncertainty.

### E-03: No phonon condensation at qCDW

**Claim (verbatim).** "irrespective of phonon polarization, we were unable to detect any phonon condensation at qCDW ." (p. 4)

**Internal evidence.** Transverse (Fig. 4c): at q ≈ 0.5 only 130 K points exist (≈10 and 11 meV). At 20, 95 and 115 K the points stop at 0.45 and resume at 0.55 or beyond. Longitudinal (Fig. 4d): 20, 95 and 115 K at 4.5 show ≈14 and 19 meV, unchanged. Neighbouring transverse points show no collapse.

**Literature.** None needed.

**Alternatives.** A narrow anomaly at qCDW, or intensity in a central (elastic) peak.

**Standard practice.** Spectra at qCDW itself at several temperatures approaching TMIT from above (P-7, P-8).

**Strongest reading.** No collapsing mode was seen at the points measured; the transverse acoustic branch at qCDW was sampled only at 130 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** transverse spectra at q = 0.5 at 102-150 K in small steps.
- **Summary:** The lowest branch at the CDW wave vector was not measured near the transition.

### E-04: Not a Peierls transition

**Claim (verbatim).** "we demonstrate that this transition is not driven by a Peierls mechanism, given the lack of phonon softening." (abstract)

**Internal evidence.** The inference is: Peierls requires a soft mode; none seen. The measurement has the gap of E-03, one temperature above 115 K, and a shift seen in E-02. The elastic channel, where an order-disorder precursor would appear, is not analysed above TMIT at qCDW.

**Literature.** [17] proposes a Peierls dimerisation within four-chain columns with Fermi-surface nesting along c [C-002]; [38] finds a BCS-like gap and favours Peierls [C-004]. Kim et al. compute a soft mode at the zone point equivalent to qCDW, only with U, and call it correlation-assisted Peierls [C-003]. CDWs can form without mode softening, by order-disorder (CsV3Sb5) [C-009]; that source concerns a different material.

**Alternatives.** Strong-coupling or order-disorder Peierls-type transition; a correlation-assisted (Mott-Peierls) one. Neither is excluded.

**Standard practice.** Temperature series at qCDW with widths and central-peak analysis; a test of the proposed electronic instability (P-8, P-9).

**Strongest reading.** No evidence of a conventional, fully softening phonon at the points measured.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, SM Figs. S2, S7; C-002; C-003; C-009
- **Would settle it:** E-03's measurement plus diffuse/central-peak intensity above TMIT.
- **Summary:** Not seeing a soft mode, with a gap at the key point, does not exclude a Peierls-type mechanism.

### E-05: Transverse acoustic dispersion

**Check.** Fig. 4c shows a smooth branch from q = 0.1 to 0.45, near linear at small q and bending toward the boundary, overlapping at all temperatures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Plainly visible in Fig. 4c.

### E-06: Longitudinal acoustic dispersion

**Check.** Fig. 4d has two low points, ≈4.5 meV (±3) at q = 4.1 and ≈10.5 meV at 4.25. Both lie near the calculated longitudinal acoustic line in Fig. 4e and are steeper than the transverse branch. Two points, one imprecise, are consistent with a linear branch but do not establish it (P-7).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,e
- **Would settle it:** longitudinal acoustic energies at several small q.
- **Summary:** Two points are consistent with a steeper linear branch but cannot establish linearity.

### E-07: Calculated and measured dispersion

**Check.** Fig. 4e shows measured points near calculated branches within a few meV, with no temperature or intensity comparison.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Broad agreement at the level the plot allows.

### E-08: Calculations corroborate the absence of softening

**Claim (verbatim).** "This is further corroborated by our first principles phonon calculations." (p. 4)

**Internal evidence.** The metal is computed at U = 0. The insulator needs 0.3 % (a, b) and 6.4 % (c) compression to be gapped in the phonon code (SM S3D). Harmonic phonons at U = 0 show no imaginary mode.

**Literature.** Kim et al. find the instability only for U ≳ 2.5 eV and none in GGA [C-003].

**Alternatives.** The null result follows from U = 0.

**Standard practice.** Test the functional that reproduces the distorted ground state (P-10). p. 4 says DFPT, Methods says finite displacement.

**Strongest reading.** U = 0 phonons match the measured branches.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SM S3A, S3D; C-003
- **Would settle it:** metallic-phase phonons with U for both structures at the same settings.
- **Summary:** A U = 0 calculation cannot show an instability that earlier work finds only with U.

### E-09: Vibrational entropy stabilises the insulator

**Claim (verbatim).** "Instead, phonon modes in the insulating monoclinic phase exhibit some minor softening for the low-energy Cr phonons relative to the metallic phase (Fig. S11(e)), leading to higher vibrational entropy. At low temperatures, the insulating phase is favored over the metallic phase as the former will have a lower Gibbs free energy." (p. 4)

**Internal evidence.** In SM Fig. S11e the monoclinic peaks lie above the tetragonal ones (about 2.8 vs 2.4, 6.9 vs 6.4, 10.6 vs 9.9 THz): hardening, not softening. Also, higher entropy lowers G = H − TS more as T rises, so it favours the high-temperature phase, not the low-temperature one. No free energies are computed.

**Literature.** Standard thermodynamics.

**Alternatives.** The insulator wins at low T by lower electronic and lattice energy. The figure's softer metallic spectrum gives the metal more entropy, which fits the transition once the sentence is corrected; the abstract and conclusion do not use this argument.

**Standard practice.** Compute F(T) for both phases (P-6).

**Strongest reading.** The two phonon spectra differ modestly.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM Fig. S11e
- **Would settle it:** F(T) from the two spectra plus total energies.
- **Summary:** The cited figure shows hardening, and the entropy argument has the wrong sign.

### E-10: High-pressure support

**Check.** [29] finds that weak dimerisation keeps ferromagnetism while strong dimerisation destroys it and gives antiferromagnetic quasi-order [C-006]. [29] itself suggests that the pressure-induced change may be a move to its strong-dimerisation phase. So an antiferromagnet under pressure does not count against a Peierls picture. [37] reports the antiferromagnetic phase and itself describes the MIT as supporting a Peierls scenario [C-007].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006; C-007
- **Would settle it:** dimerisation amplitude under pressure compared with the regimes of [29].
- **Summary:** The cited theory also predicts antiferromagnetism, in its strong-dimerisation regime.

### E-11: Valence fluctuation from HAXPES

**Check.** The abstract of [38] reports dynamic valence fluctuations above TMIT, pinned in the insulator [C-004]. The same abstract concludes in favour of a Peierls transition, which p. 4 does not mention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The attributed observation is in the source's abstract.

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-04
- Registry changes made in this phase: none
