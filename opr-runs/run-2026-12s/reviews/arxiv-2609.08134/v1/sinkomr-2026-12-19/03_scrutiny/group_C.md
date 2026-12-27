# Group C: From RIXS intensity to the spin structure factor

### C-01: the spin-flip channel approaches S(q, omega) for a short core-hole lifetime

**Check.** Jia et al. [85] state that the ultrashort core-hole lifetime (UCL) expansion rests on intermediate-state energies being "much smaller than the inverse core-hole lifetime", and that this "need not hold", which it discusses "especially in \"itinerant\", doped systems" where intermediate-state energies are of order t ~ Gamma [C-006]. The paper's own SM S3B gives hbar/J = 2.5 fs against a core-hole lifetime hbar/Gamma of about 2 fs, i.e. J/Gamma of about 0.9 (calculation: 0.25 eV / 0.27 eV), not the ultrashort-lifetime regime. As a statement of a limit, the paper's sentence is correct. It is not used for the numerical projection (which uses ED) but SM S8 does use it (C-06). Ament et al. [61] were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** correct as a limit; its range of validity is narrower than Gamma = 0.5 t_h

### C-02: weight at |q| = 0.5 is purely Delta S = 1

**Check.** Fig. 2b (read at 400 dpi, +/-0.03) shows Delta S = 0 equal to 0 at q = 0.5 and a maximum near q = 0.31 of about 0.6 of the Delta S = 1 maximum; at q = 0.4375 Delta S = 0 is about 0.31 against Delta S = 1 of about 0.41, so about 43% of the weight is still spin-conserving. The statement is a model result for the EHM on a 16-site ring (momenta n/16). It is not tested by experiment, since the polarisation-resolved channels are not accessible in this geometry (p. 4). Bisogni et al. [88] confirm that a spin-conserving channel exists and depends on the core-hole lifetime [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** a model statement that holds in the model; no experimental test of the Delta S = 0 fraction

### C-03: Gamma ~ 0.5 t_h from XAS

**Check.** SM Fig. 1: Lorentzian half-width 0.270 +/- 0.004 eV (fit error only), against 0.5 t_h = 0.28 eV (t_h = 560 meV). The value is the width of a measured absorption peak, which also contains beamline resolution, saturation and other broadening, so it is likely an upper bound on the core-hole width (this review's reasoning; no instrument width is stated for the XAS). Fig. A2 (300 dpi, +/-0.02) shows the Delta S = 1 projection at q = 0.5 is 1.14 for Gamma = 0.5 t_h, 1.03 for 1 t_h, 1.02 for 2 t_h and 1.00 for 10 t_h, so a factor 2 in Gamma changes the zone-boundary factor by about 10%; across the zone at Gamma = 0.5 t_h it ranges from 0.58 (q = 1/16) to about 1.4 (q = 5/16), which feeds the global scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** a standard estimate; the zone-boundary value is insensitive to it

### C-04: the full projection factor N(q, Gamma)

**Claim (verbatim).** "The full projection factor for Sr2CuO3, which accounts for both magnetic excitation channels and the finite core-hole lifetime, is shown in Fig. 2(c)." (p. 4)

**Internal evidence.** Fig. 2c (400 dpi, +/-0.03): N = 0.52 (q = 1/16), 0.27, 0.23, 0.25, 0.29, 0.39, 0.65 (q = 7/16), 1.00 (q = 0.5) on the 1/16 grid of the ED ring. N rises by 0.35 between 7/16 and 1/2. The measured momenta (-0.48, -0.46, -0.44, ... and the 0.025 grid of Fig. 3c) lie between grid points; how N is interpolated is not stated. A linear interpolation at q = 0.48 gives 0.65 + 0.35 * (0.48 - 0.4375) / 0.0625 = 0.89, against 1.00 at the grid point; the choice changes nQFI at that momentum by about 11 to 13% (0.89 against 1.00). At q = 0.497 the interpolation gives 0.997, so it matters for the Fig. 4c point at q = -0.48, not for the Fig. 3c point at +0.497. Fig. 2c appears to be normalised to 1.00 at q = 1/2 (its ratio N(1/16)/N(1/2) of 0.52 matches the Fig. A2 Delta S = 1 ratio 0.58/1.14 = 0.51 at Gamma = 0.5 t_h, where only Delta S = 1 contributes at q = 1/2), so only relative values are fixed by it. No convergence in cluster size is shown (L <= 16 for the intensity, L = 128 for S), and the ED and DMRG use different boundary conditions.

**Literature.** Jia et al. [85] show the exact Cu L-edge cross section departs from S(q, omega) by large intensity factors in a 2D model [C-006]. The present calculation is of the right kind.

**Alternatives.** The factor could differ in a real crystal from the single-band EHM: the atomic model for the geometric factors, the intermediate-state interactions, Hund's coupling and the orbital sector are all idealised (the paper says the orbital sector is outside the model).

**Standard practice.** A model-based conversion factor should carry an uncertainty (size convergence, parameter dependence, interpolation) propagated into the result (P-4, P-28, P-29). None is given.

**Strongest reading.** N(q) is a plausible model estimate with a sharp variation near the zone boundary, whose uncertainty (order 10% at |q| >= 0.44 from the interpolation alone) is not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. A1, Fig. A2, App. C.1; C-006
- **Would settle it:** N(q) on a denser q grid (or with cluster sizes 12, 16, 20) with and without the interpolation, and its change under the parameter variations of SM S5 and S7
- **Summary:** a plausible model factor, varying by 0.35 across the last grid interval, with no stated uncertainty

### C-05: model parameters fixed by independent spectroscopy

**Check.** t_h = 560 meV, U = 8 t_h and V = -t_h come from [71, 77, 78, 75, 79]; the paper's own SM lists alternatives (U ~ 5 t_h, SM S5; V = 0 and 2 t_h, SM S7), and notes that "V < 0 denotes an effective attractive Coulomb interaction at low energy" which comes from photoemission on doped chains [79]. So the parameters are drawn from experiments but are not unique. The SM tests the sensitivity of the theoretical nQFI curve to V (SM Fig. 8) and of S(q, omega) to U (SM Fig. 7), and finds weak dependence. The sensitivity of the projection factor N to U and V was not tested (C-06). Phase 1 record of [79] matched; the references for the parameters were not opened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** parameters are taken from earlier work with literature alternatives that the SM tests only for the theory curve

### C-06: N(q, Gamma) is model-independent

**Claim (verbatim).** "Hence, N (q, Γ) is determined solely by experimental parameters such as core-hole lifetime and matrix elements." (SM S8)

**Internal evidence.** The argument in SM Eqs. (30)-(35) replaces 1/(H' - E_G - hbar omega_in +/- i Gamma) by -/+ i/Gamma. That holds if Gamma is much larger than all energies in the intermediate-state manifold. Here Gamma = 0.27 eV, J = 0.25 eV, the spin band reaches 0.8 eV, t_h = 0.56 eV: the replacement is outside its range. Ref. [85] states that this assumption "need not hold" (in the source, "especially in "itinerant", doped systems"; its half-filled case is milder, so this is a caution and not a finding of failure) [C-006], and SM S3B itself gives a spin-rearrangement time (2.5 fs) comparable to the core-hole lifetime (about 2 fs), which is why the Delta S = 0 channel exists at all. SM Fig. 8 tests the theory curve against V, not N.

**Alternatives.** N may depend on U and V (through the intermediate-state spectrum). The paper shows no ED run at other U, V.

**Strongest reading.** N is a model result computed for one parameter set; its independence of U and V is argued with an approximation that is not valid at the values used and is not tested.

**Severity (Phase 7).** Lowered from Major to Minor in the defence pass: the main text already says that "the projection factor in this work is benchmarked using a specific Hamiltonian" (p. 5) and that the mapping is "material- and geometry-specific ... constrained by the benchmarked Hamiltonian of Sr2CuO3" (p. 7), so no conclusion rests on the independence statement as written in SM S8; the unquantified model dependence of N is carried by C-04 (Major).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM S8 Eq. (32), Fig. A2, SM Fig. 8; C-006
- **Would settle it:** ED of I_RIXS with U = 5 to 10 t_h and V = -t_h to 2 t_h, and the resulting N(q)
- **Summary:** the independence argument uses an approximation outside its range and is not checked by calculation

### C-07: absolute scale from the S(S+1)/3 sum rule

**Claim (verbatim).** "to place the spin QFI on an absolute scale, we normalize the projected RIXS intensity by fixing the total inelastic spin spectral weight integrated over energy loss and the entire Brillouin zone to S(S + 1)/3" (p. 4)

**Internal evidence.** One sentence. The paper does not say: which q points enter (the data show |q| = 0.09 to 0.5; nothing is shown below 0.09), which energy window is integrated, how the part of the zone not measured is filled, how the four-spinon weight excluded at q ~ 0 is handled (it is excluded from the QFI integral but the sum rule includes it), or whether the scale is thereby set by the measured data alone or by theory at unmeasured q. Because N(q) varies from 0.23 to 1.0, the scale depends on the model at q where the measurement is least sensitive.

**Literature.** Scheie et al. [40] normalise their neutron data by setting the sum rule of the full-zone 6 K data to 0.75 [C-003], which the paper follows in spirit. The neutron data cover the whole zone and energy range, which the RIXS data do not.

**Alternatives.** Because the global scale is a fit to theory-weighted data, agreement of the nQFI with the EHM at mid-q partly follows from the scale (a circularity noted in Q-6).

**Standard practice.** The normalisation steps, ranges and a sensitivity to them should be reported (P-2, P-4, P-9).

**Strongest reading.** The method is stated; it is not described in enough detail to evaluate. nQFI is proportional to the scale, so a 1.2% error is enough to move 6.07 across 6.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4 (single sentence); SM S2 (no normalisation step); C-003
- **Would settle it:** the list of q and energy ranges used for the scale, the share of the weight outside them taken from theory, and nQFI recomputed for alternative choices
- **Summary:** the step that fixes the absolute scale is one sentence; none of its choices is given

### C-08: robust against modest uncertainties in the projection factor

**Claim (verbatim).** "We emphasize that the observed entanglement depth is robust against modest uncertainties in the projection factor." (p. 5)

**Internal evidence.** The reason given: at |q| = 0.5 the weight is purely Delta S = 1 and the projection factor is largest. No sensitivity analysis of nQFI is shown. The depth criterion is f_Q > 6 for 7-partite. The measured point is 6.07, so a change of the scale (or the projection) by -1.2% (6.07 * 0.988 = 6.0) removes the 7. For a depth of at least 6 (f_Q > 5) the margin is 1 - 5/6.07 = 18%; for at least 5 (f_Q > 4) it is 34% (calculations). The Delta S = 1 projection at q = 0.5 itself differs by 14% between Gamma = 0.5 t_h and the short-lifetime limit (1.14 against 1.00, Fig. A2) and by about 10% for a factor 2 in Gamma. Because the absolute scale is then fixed by the sum rule over the zone (C-07, procedure not described), the net effect of Gamma on nQFI at q = 0.5 cannot be computed from the paper and may be smaller than that; it needs only to exceed 1.2% to remove the 7. The scale (C-07) and the calibration (A-04) add to it.

**Literature.** Hauke [38]: resolution gives a lower bound, not an upper one [C-001].

**Alternatives.** A modest uncertainty of 5 to 10% in scale (the level of the d-d normalisation scatter, A-04) moves nQFI to 5.5 to 6.7.

**Standard practice.** State the uncertainty of the factor and propagate it (P-3, P-4, P-11, P-21).

**Strongest reading.** The depth of at least 6 is robust against a few tens of percent in the projection; the depth of 7 is not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c point near q = 0.5 (6.07), Eq. (3), Fig. A2
- **Would settle it:** nQFI at q = 0.5 recomputed with the projection and scale varied over their plausible ranges
- **Summary:** robust for at least 6-partite, not for 7: the 7 sits 1.2% above its threshold

### C-09: extendable across cuprates and edges

**Check.** The statement carries its own proviso (the factor must be recalculated or constrained for each material and geometry). It is not tested on a second material, geometry or edge. A plain tautology plus an untested prospect.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** asserted for other materials without a test; it would be testable by a second geometry or compound

### C-10: the QFI "extracted directly from the measured spin fluctuation spectrum"

**Claim (verbatim).** "By projecting the RIXS cross section onto the appropriate spin excitation channel, we show that the Quantum Fisher Information can be extracted directly from the measured spin fluctuation spectrum." (Abstract)

**Internal evidence.** The paper says (p. 3-4) that for RIXS "Extracting the dynamical spin structure factor thus requires an additional, theory-assisted cross-section projection". The projection is the EHM ED/DMRG factor N(q, Gamma) (C-04) and the scale comes from a sum rule (C-07). The polarisation-resolved separation of spin-flip and spin-conserving channels, which would make it less theory-dependent, is not possible in this geometry (p. 4). Nothing in the paper tests the method against an independent S(q, omega) for the same material (for example neutron data, ref. [68] reports INS on Sr2CuO3).

**Literature.** Ren et al. [48] describe the converting-to-S(q, omega) route as "one theoretical suggestion" and develop a different one [C-010].

**Alternatives.** The result is the EHM prediction rescaled by the ratio of measured to simulated RIXS intensity: agreement with theory (D-03) is then a statement about the RIXS model, not an independent measurement of f_Q.

**Standard practice.** A new extraction protocol is validated on a case with a known answer (P-24, P-27, P-29).

**Strongest reading.** nQFI can be estimated from Cu L3 RIXS in this material through a model-based projection and a sum-rule scale, with agreement of shape against the same model. "Directly" is not what was done.

**Defence pass (Phase 7).** The authors' strongest reply is that the paper states the theory-assisted nature of the projection in its text (p. 3-4: "requires an additional, theory-assisted cross-section projection"; p. 7: "a material- and geometry-specific mapping"), and that "directly" in the abstract refers to applying the sum rule to the projected S(q, omega). That is correct and is why the verdict is Partially Supported and not Unsupported; but the abstract sentence is a headline claim and the narrower form that stands (a model-based estimate) makes the severity Major under the rubric's rule for headline claims, so the severity is kept.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04, C-07
- **Basis:** paper: pp. 3-4 (theory-assisted projection), Eq. (6), Fig. 2c
- **Would settle it:** the same procedure applied to data with a known S(q, omega), such as polarisation-resolved Delta S = 1 data or the neutron structure factor of the same crystals
- **Summary:** a model-based estimate, not a direct extraction; the paper says so itself in its text

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate (C-04, C-05, C-08, C-10 Partially Supported; C-06, C-07, C-09 Unsupported)
- Claims that other groups depend on: C-04, C-07 (D-01, D-02, E-03), C-10 (F-07)
- Registry changes made in this phase: none
