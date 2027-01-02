# Group C: Field compensation and the phase shift

### C-01: Compensation accuracy

**Claim (verbatim).** "An upper bound for the error when nulling the out-of-plane field is 1 µT for the maximum in-plane field applied (6 mT), which corresponds to 3% of a flux quantum." (p. 3)

**Internal evidence.** S V describes a careful protocol with four methods, which is the strongest part of the work. But S V.B states the 1 µT agreement "for an in-plane field up to 4 mT", not 6 mT, and Fig. S10b shows differences from Method 1 of about 1.3 µT at −3.5 mT and 1.1 µT at 4.5 mT, with methods differing from each other by up to about 2 µT. The comparison is on sample B only.

**Literature.** Microtesla control is recognised as necessary for absolute φ0 (C-003).

**Alternatives.** Not applicable.

**Standard practice.** P-3, P-14.

**Strongest reading.** B⊥ = 0 known to about 1-2 µT up to 4.5 mT. The claimed shift at 4 mT (0.4-0.46 of a period, about 12-14 µT) is still 6 or more times larger.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S V.B, Fig. S10
- **Would settle it:** the method comparison to 6 mT on both devices.
- **Summary:** The stated 1 µT bound is shown only to about 4 mT and is slightly exceeded; the signal remains far larger.

### C-02: Methods agree within 1 µT

**Claim (verbatim).** "different compensation methods, based on devices which are far apart from the HgTe SQUID, yield the same compensation field within at most 1 𝜇T" (p. 18, for up to 4 mT)

**Internal evidence.** Read from Fig. S10b enlarged (±0.05 µT): Method 4 is −1.28 µT from Method 1 at −3.5 mT; Method 2 is −1.09 µT at 1.5 mT; Method 3 is −1.07 µT at 2.5 mT, where Method 4 is +0.63 µT. The largest spread between methods is about 2.1 µT at 4 mT (Method 4 +0.94 µT, Method 2 −1.11 µT).

**Literature.** Not applicable.

**Alternatives.** Method 4 uses a different, distant device, as the claim describes; it is included.

**Standard practice.** P-3.

**Strongest reading.** Agreement with Method 1 within about 1.3 µT, among methods within about 2 µT.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S10b
- **Would settle it:** quote the observed spread as the uncertainty.
- **Summary:** Fig. S10b shows differences up to about 1.3 µT from Method 1 and 2.1 µT between methods.

### C-03: Giant anomalous shift observed

**Claim (verbatim).** "We observe a giant anomalous 𝜑0 -shift of the current-phase relation" (Abstract)

**Internal evidence.** Fig. 3a (sample A) and Fig. 3c (sample B) show a phase of the SQUID oscillation that changes linearly with B_ip, odd in field, with slopes of about 0.116 and 0.105 periods per mT (read from the PDF's vector points). Compensation error (C-01) is several times too small to produce it. So a large field-linear phase shift is observed in two devices.

**Literature.** Flux from an in-plane field under the superconducting leads produces phase shifts in planar junctions that can exceed the spin-orbit ones (C-001); there they appear at hundreds of mT together with a supercurrent minimum, not in the small-field linear form seen here. The paper cites C-001 only as a Rashba φ0 work.

**Alternatives.** (1) Orbital phase: the slope 0.116-0.158 mT⁻¹ equals an area slope × Φ0 = 0.24-0.33 µm². With a height d between current paths or between film and junction of 88-200 nm, an effective length of about 1-4 µm gives it. The Nb leads and Al loop are micrometres long (Fig. S14). Not excluded. (2) Non-planar SQUID loop: Method 1 nulls B⊥ at the Al film, which need not null in-plane flux through height steps. Not addressed. (3) Flux focusing by the Nb leads: partly covered by Method 1, not estimated. (4) Trapped vortices: addressed by heating. The paper's model sets orbital flux to zero (p. 5) instead of testing it. The estimate in (1) is this review's and rests on the assumed d and length.

The authors could reply that the CPR amplitude stays constant (S V.D), whereas a flux of this size between current paths inside the junction (about 0.7 Φ0 at 6 mT) would be expected to suppress it. That limits flux inside the junction, not flux that only adds phase in the leads or in a non-planar loop.

**Standard practice.** P-4, P-5, P-12: a lead-size, gate or material control separates spin-orbit from orbital shifts. None is reported.

**Strongest reading.** A large in-plane-field-linear phase shift is observed. That it is "anomalous" in the spin-orbit sense is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3a,c; p. 5; C-001
- **Would settle it:** the same measurement on devices with different lead lengths, and on a junction with a weak link without spin-orbit coupling in the same geometry.
- **Summary:** A large field-linear phase shift is shown; orbital or geometric flux, which could produce it, is not excluded.

### C-04: Linearity

**Check.** The 40 points of Fig. 3a follow a line overall (0.129 ± 0.002 mT⁻¹, residual rms 0.056 periods, about 20°), but successive points step by 0.15-0.23 periods near 1.5-1.9 mT and 4.5-4.7 mT, and the slope within ±1.6 mT is 0.116 ± 0.005 mT⁻¹. The steps are far above the compensation error and are not discussed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Would settle it:** repeated sweeps with error bars and an account of the steps.
- **Summary:** Linear on average, with unexplained steps of about 0.2 periods.

### C-05: Size of the response

**Claim (verbatim).** "We observed a giant Zeeman-field response of the anomalous phase up to 150 · 2𝜋 T−1" (p. 5)

**Internal evidence.** The sine fit to Fig. 3b has amplitude 0.158 ± 0.003 mT⁻¹ (recomputed from the vector points), and the largest point is 0.152: consistent with "up to 150". Fig. 3a at γ = 102° gives 0.116 near zero, matching "110" on p. 3, against 0.133 at 104° in Fig. 3b, a 15 % difference between cool-downs that is not discussed.

**Literature.** Not needed for the value.

**Alternatives.** "Zeeman-field" is an interpretation (see C-03); the number is the field response.

**Standard practice.** P-2, P-11: no uncertainty is quoted; the cool-down difference suggests at least 15 %.

**Strongest reading.** A phase response of 110-160 periods per tesla in sample A, reproducible to about 15 %; about 105 in sample B.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b
- **Summary:** The quoted slopes match the plotted data to about 15 percent.

### C-06: Two orders above Rashba 2DEGs

**Check.** The paper puts 2D systems at no more than about 2π rad/T (1 period per tesla) (p. 1); 110 is two orders above. Reinhardt et al. (C-003) work at 50-100 mT for shifts well under a period, consistent with that scale. The comparison is of raw slopes for junctions of different geometry, so it does not compare spin-orbit strength. Haxell et al. (C-001) show faster orbital phase growth in some devices, still far below this value. Mayer et al. (C-006) was opened but no slope was extracted.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 1, p. 3; C-003
- **Summary:** As a ratio of measured slopes the comparison holds; it says nothing about the origin.

### C-07: Reproducibility within a cool-down

**Check.** Fig. 3c: different runs and 40 and 200 mK overlap within the symbol size on the central branch. Outer runs (|B| > 4 mT) show offsets and curvature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Overlapping runs in Fig. 3c show it.

### C-08: π jumps with unchanged shape

**Check.** Extrapolating the central branch to 3.82 mT gives about 0.39 periods against about −0.12 after the jump: a step of about 0.5 period, as stated. Fig. 3d shows similar CPR shapes on both sides. S V.D finds no matching step in the compensation curves (a change of order 1 µT between 3.5 and 4 mT in Fig. S10a is far too small). The paper leaves the origin open.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Figs. 3c,d show a near-π jump without a visible shape change.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05
- Registry changes made in this phase: none
