# Phase 3: Group E, Spin-sensitive QPI

### E-01: PtIr tip sees no x/y difference

**Claim (verbatim).** "the QPI intensities at 𝒒1𝑥 and 𝒒1𝑦 show negligible differences" (p. 6, Fig. 5b,c)

**Internal evidence.** Fig. 5b,c show weak blue along qx and red along qy near the centre at both ±15 mV, on the same colour scale as j,k. No integrated P is given for PtIr.

**Literature.** An independent SmB6 study likewise finds a non-reversing anisotropy with a W tip [C-008].

**Alternatives.** Static strain, defect imbalance or tip anisotropy.

**Standard practice.** P-13.

**Strongest reading.** The non-magnetic tip shows a small, non-reversing anisotropy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,c
- **Would settle it:** P(E) for PtIr, computed with the same windows.
- **Summary:** The PtIr difference is much weaker but not zero, with the same sign at both energies.

### E-02: Anisotropy rotates with bias sign

**Claim (verbatim).** "this intensity anisotropy does rotate 𝜋/2 at negative biases" (p. 6, Figs. 5f-i, l)

**Internal evidence.** Peaks: qx above qy at +10 mV (0.21 vs 0.16), reversed at -15 mV (0.32 vs 0.23). Fig. 5l changes sign for all three tips, with unequal magnitudes (a bias-even part of up to about 6 % for tip 2; calculation from paired readings at ±15 meV: (15 - 3)/2).

**Literature.** A separate group reports a sign-reversing anisotropy with SmB6 tips on KV2Se2O and a non-reversing one with a W tip [C-008, preprint].

**Alternatives.** Defect-count imbalance cannot reverse sign if Vx and Vy defects are equivalent; energy-dependent apex anisotropy could in principle.

**Standard practice.** P-5: windows move with energy and no robustness test is shown. P-8: three tips.

**Strongest reading.** A bias-odd x/y anisotropy is observed with these BiBr tips. Its origin is judged in E-05 and E-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5g,i; paper: Fig. 5l; C-008
- **Summary:** Figs. 5f-i show it and three tips in Fig. 5l change sign between negative and positive energy.

### E-03: Opposite signs of M along x and y

**Claim (verbatim).** "The opposite signs along the x and y axes in the 𝑀(𝒒, 𝑒𝑉) maps are clearly observed and reversed at opposite biases (Fig. 5j and k), which is consistent with theoretical simulations (Fig. 5e) and serves as direct evidence" (p. 6)

**Internal evidence.** Derivation: R is rotation by π/2 and M(q) = [I(q) - I(R⁻¹q)]/N. Then M(Rq) = [I(Rq) - I(q)]/N. I is the Fourier magnitude of a real map, so I(-q) = I(q); this gives I(R⁻¹q) = I(-Rq) = I(Rq). Hence M(Rq) = -M(q) identically. A nematic sample or an elongated tip gives the same sign pattern.

**Literature.** Not needed.

**Alternatives.** Any x/y anisotropy of non-magnetic origin.

**Standard practice.** P-4.

**Strongest reading.** The sign of M at q1x reverses between +10 and -15 mV (same content as E-02).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7, definition of M
- **Would settle it:** Nothing further is needed for the identity; the d-wave inference must rest on the bias-odd part and its origin.
- **Summary:** The opposite signs follow from the definition of M for any image; only the bias reversal carries information.

### E-04: Agreement with simulation

**Claim (verbatim).** "which is consistent with theoretical simulations (Fig. 5e)" (p. 6)

**Internal evidence.** Fig. 5e shows which q belongs to which spin, at EF only. It cannot predict the sign at a given bias or the size of P, because the tip model is absent.

**Literature.** Band assignment agrees with ref. 40 [C-002].

**Alternatives.** Not applicable.

**Standard practice.** P-4.

**Strongest reading.** The spin labelling of q1x and q1y is consistent with the calculation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5e
- **Would settle it:** A simulation including tip polarization at each bias, compared with Fig. 5l.
- **Summary:** The simulation is a spin-resolved JDOS at EF with no tip, bias dependence or polarization value.

### E-05: Tip artefacts excluded

**Claim (verbatim).** "the observed bias-dependent selection of quasiparticles and the rotation of QPI patterns cannot be attributed to artifacts from an anisotropic tip apex or tip changes" (p. 6)

**Internal evidence.** A static apex shape gives a bias-even anisotropy. An apex orbital whose anisotropy changes with energy does not. p. 6 states that both biases come from a single measurement, which answers a tip change between them. All three tips in Fig. 5l also share one sign pattern, which makes an accidental apex state less likely (reviewer's judgement), though tips of one quasi-1D material could share an intrinsic one. The paper gives no rotated-sample or domain test in the main figures (Extended Data Fig. 10 is cited for a domain rotation).

**Literature.** C-008 argues the same static-tip point for its W-tip control. C-006 disputes the momentum-locking interpretation of bias-odd contrast.

**Alternatives.** An energy-dependent apex state common to these tips; voltage-induced apex moment (this would still be spin contrast).

**Standard practice.** P-3, P-13.

**Strongest reading.** A fixed geometrical tip anisotropy cannot by itself explain a sign change.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-006; C-008
- **Would settle it:** Rotate the tip-sample azimuth, or image two π/2-rotated domains with one tip.
- **Summary:** Bias reversal and single-measurement acquisition address static shape and tip changes, not energy-dependent apex states.

### E-06: Polarization about ±12 %

**Claim (verbatim).** "reaches approximately ±12% in our experiments" (p. 7, Fig. 5l)

**Internal evidence.** P = (I(q1x) - I(q1y))/sum. Fig. 5g at +10 mV has qx above qy, so P > 0; from peak heights (0.21 - 0.16)/0.37 = +14 %. At -15 mV, (0.23 - 0.32)/0.55 = -16 %. Fig. 5l plots negative values at positive energy (tip 2: -8 % at +10 meV) and positive values at negative energy (about +15 % at -15 meV). Either the plot uses qy - qx or an axis is reversed. Values range from -8 to +18 %, not ±12 %. No error bars.

**Literature.** Not needed.

**Alternatives.** Background in the linecut estimate changes the size, not the sign.

**Standard practice.** P-2, P-6, P-7.

**Strongest reading.** Bias-odd anisotropy of order 10 %, varying from about 2 to 18 % between tips.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5g,i; paper: Fig. 5l; paper: p. 19
- **Would settle it:** The analysis code, or a corrected sign convention and range.
- **Summary:** Fig. 5l spans about +18 to -8 % and its sign is opposite to P as defined and as seen in Fig. 5f-i.

### E-07: Direct visualization of d-wave spin splitting

**Claim (verbatim).** "in momentum space, spin-resolved spectroscopic imaging provides a direct visualization of d-wave spin splitting of the band structure" (Abstract)

**Internal evidence.** QPI gives scattering vectors; spin labels come from calculation (Figs. 4c, 5e). Sensitivity to spin comes only from the tip (B-01). No splitting energy is measured.

**Literature.** Spin-resolved ARPES in ref. 40 already reports the d-wave splitting [C-002]. An independent SmB6-tip preprint sees similar bias reversal [C-008].

**Alternatives.** Bias-odd apex effects of non-spin origin.

**Standard practice.** P-9, P-11, P-13.

**Strongest reading.** A bias-odd x/y QPI anisotropy consistent with the known d-wave spin splitting.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-002; C-008
- **Would settle it:** Reproduce the sign change with a ferromagnetic or Cr tip whose polarization is reversed by field.
- **Summary:** The bias-odd QPI anisotropy fits d-wave splitting, but the spin reading relies on an unproven tip mechanism.

### E-08: Spin-polarized excitations from X and Y valleys

**Claim (verbatim).** "we directly reveal the unidirectional, spin-polarized quasiparticle excitations originating from the crystal symmetry-paired X and Y valleys around opposite magnetic sublattices simultaneously" (Abstract)

**Internal evidence.** Unidirectionality: Fig. 4a,f. Spin: one defect of each type in field (D-05) and the tip argument (B-01). Valley origin: comparison with calculated contours (Fig. 4c). 'Simultaneously' refers to one measurement series; the two spin channels are selected at opposite biases, at unequal energies in Fig. 5f,h (+10, -15 mV).

**Literature.** Consistent with ref. 40 [C-002].

**Alternatives.** As in E-07.

**Standard practice.** P-8.

**Strongest reading.** Orthogonal defect-induced standing waves, consistent with spin-valley locking.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: Fig. 5; C-002
- **Would settle it:** Spin-resolved QPI at matched energies with a calibrated tip.
- **Summary:** Unidirectional excitations are shown; their spin and valley assignment is indirect, and the two spins are seen at different biases.

### E-09: Rotated domains observed

**Claim (verbatim).** "were able to find domains in which 𝑉𝑥 and 𝑉𝑦 are relatively rotated by 𝜋/2 in one sample with the sample tip" (p. 6)

**Internal evidence.** Extended Data Fig. 10 is not in v1. 'Sample tip' evidently means 'same tip'.

**Literature.** Not applicable.

**Alternatives.** Not assessable.

**Standard practice.** This would be the strongest artefact control.

**Strongest reading.** No judgement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** The figure itself.
- **Summary:** The only evidence is Extended Data not available.

## Group E summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-07, E-08
- Registry changes made in this phase: none
