# Group D: first-principles calculations

### D-01: 0.74 eV gap consistent with earlier theory

**Check.** The full text of [41] was not reached. Its abstract reports a 1.240 eV indirect gap and says DFT is in excellent agreement with experiment [C-004], which does not show a 0.74 eV value and may rest on a different functional or correction (P-23).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-004
- **Would settle it:** the DFT section of [41].
- **Summary:** The cited calculation could not be read.

### D-02: calculated values exceed calculated GaAs at 3.1 eV

**Check.** Fig. 4e: at 3.1 eV bulk ≈ 900, slabs ≈ 1500 to 1700, GaAs ≈ 400 pm/V (P-5). Figure inconsistencies (D-06) do not reverse this ordering.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 4e.

### D-03: DFT corroborates the measured χxxx

**Claim (verbatim).** "we use first-principles calculations to corroborate our experimental χxxx measurement" (p. 6)

**Internal evidence.** The calculated bulk |χxxx| at 2ħω = 3.1 eV in Fig. 4e is about 900 ± 50 pm/V, about twice (1.9 to 2.1 times) the measured 460 ± 60. The calculated GaAs value is about 400 against the 620 used experimentally. So theory puts AgCrP2Se6/GaAs near 2.2 and experiment near 0.74. The body text claims only that both exceed simulated GaAs; no number is compared (P-4, P-11).

**Literature.** Not needed.

**Alternatives.** PBE with a scissor shift, no Hubbard U or stated magnetic state can explain a large error, but then the calculation does not test the measurement.

**Standard practice.** State the calculated value beside the measured one.

**Strongest reading.** Theory agrees that the susceptibility is large.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4e, p. 3
- **Would settle it:** a converged calculation with stated magnetic state and U, and its value at 3.1 eV compared with 460 pm/V, with GaAs as a check.
- **Summary:** Calculated bulk value is about twice the measured one.

### D-04: robust over a wide range including below the gap

**Claim (verbatim).** "the SHG susceptibility is robust across a wide wavelength range, including below the experimentally measured 1.24 eV optical gap." (p. 2)

**Internal evidence.** Fig. 4e is large for 2ħω ≈ 1 to 4 eV and falls linearly to zero at zero frequency. A D3 crystal allows a static χxxx, so vanishing there is not expected from symmetry; the straight segment below about 1 eV looks like interpolation or a numerical treatment that is not described. "Below the gap" does not say whether ħω or 2ħω is meant (P-5, P-12).

**Literature.** Not needed.

**Alternatives.** An accidental static zero is possible but would need comment.

**Standard practice.** Show computed points down to the static limit; check convergence.

**Strongest reading.** Calculated |χxxx| is large from about 1 to 4 eV of second-harmonic energy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Would settle it:** the computed low-frequency points and the static value.
- **Summary:** Large mid-range values; low-frequency behaviour unexplained.

### D-05: relaxation gives a small surface SHG

**Claim (verbatim).** "atomic relaxation at the surface slightly modifies the susceptibility, implying that there is a small surface SHG due to structural relaxation." (p. 5)

**Internal evidence.** Fig. 4c: relaxation lowers the peak from about 0.70 to 0.60 e7 pm²/V at 2.0 nm (−14%) and from 2.22 to 1.78 e7 at 9.8 nm (−20%). A surface effect adds a fixed sheet amount, so its relative size should shrink about fivefold from 2 to 9.8 nm. It does not (at 3.1 eV the change is about 10% at both ends), so the change involves the whole slab, for example a difference in interlayer or in-plane geometry between relaxed and bulk-derived structures (P-22).

**Literature.** Not needed.

**Alternatives.** Different lattice constants or internal coordinates throughout the slab.

**Standard practice.** Layer-resolved response, or excess against thickness.

Relaxation also lowers the response, so Fig. 4c does not support the statements (pp. 2, 5) that relaxation contributes to the enhancement.

**Strongest reading.** Relaxation lowers the slab response by about 10 to 20%.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** layer-resolved χ for relaxed and unrelaxed slabs.
- **Summary:** The change does not scale as a surface term.

### D-06: 2–10 nm slabs have higher volumetric susceptibility than bulk

**Claim (verbatim).** "our simulations show that electronic structure changes at the surface result in 2–10 nm slabs with higher volumetric susceptibility than the periodic bulk." (p. 6)

**Internal evidence.** Read by colour from Fig. 4c at 3.1 eV and divided by the labelled thickness, the slabs give about 1.65, 1.73, 1.68, 1.58, 1.54, 1.38, 1.26, 1.20, 1.15 and 1.00 ×10³ pm/V for 2.0, 2.8, 3.6, 4.4, 5.2, 6.0, 6.8, 7.6, 8.2 and 9.8 nm (±5%). Fig. 4e plots all of them near 1.5 to 1.7 ×10³. The two agree at 2.0 nm; at 9.8 nm Fig. 4e implies d_eff ≈ 6.5 nm, which is not stated (near 1.7 eV: 1.78e7/2650 pm/V = 6.7 nm). Fig. 4d (0.235 at 2.0 nm relative to 9.8 nm) also disagrees with Fig. 4c at 3.1 eV (0.33). With Fig. 4e as plotted, the excess over bulk grows about in proportion to thickness, which Eq. 9 with two independent surfaces does not allow (no single complex excess fits both the 2.0 and 9.8 nm values). With the labelled thicknesses the excess is large for thin slabs and nearly gone at 9.8 nm, and the difference of the moduli is still not constant (phases are not given) (P-3, P-4, P-22). Magnetic state and convergence are unstated (P-23).

**Literature.** Not needed.

**Alternatives.** An excess that does not decay points to a difference between the slab and bulk calculations (k sampling, geometry, d_eff), not to surfaces.

**Standard practice.** Define d_eff, show excess sheet response against thickness, show convergence to bulk.

**Strongest reading.** The thinnest slabs have a sheet response per unit thickness above periodic bulk, on either reading. Higher values up to 10 nm and their surface origin are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d,e, Eq. 9
- **Would settle it:** the d_eff used for each slab and the tabulated sheet susceptibilities.
- **Summary:** Panels of Fig. 4 disagree unless an unstated thickness is used, and the excess does not behave as a surface term.

### D-07: an intrinsically reduced surface susceptibility is ruled out

**Claim (verbatim).** "our first-principles calculations rule out an intrinsically reduced surface susceptibility." (p. 6)

**Internal evidence.** The slabs are pristine, vacuum on both sides, PBE, with no SiO2 interface, and have the inconsistencies of D-06. The calculation misses the measured bulk value by about a factor 2 (D-03) (P-9, P-11).

**Literature.** None.

**Alternatives.** Real surfaces may reconstruct, adsorb species or differ in magnetic or stacking order.

**Standard practice.** A calculation can disfavour a mechanism in an idealised slab; ruling it out needs a surface-sensitive measurement.

**Strongest reading.** In these idealised slabs no reduction is found.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: Fig. 4, pp. 5–6
- **Would settle it:** SHG on encapsulated or inert-atmosphere-exfoliated thin flakes.
- **Summary:** Idealised, internally inconsistent slabs cannot exclude it.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-06, D-07
- Registry changes made in this phase: none
