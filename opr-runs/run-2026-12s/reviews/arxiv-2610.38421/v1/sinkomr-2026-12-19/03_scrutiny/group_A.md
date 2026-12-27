# Group A: Samples, set-up and spectroscopic characterisation

### A-01: Film growth

**Check.** The recipe is given (pp. 17), the topography shows an ordered Te/Se lattice (Figs. 1C, 2A, 3A) and a flat 1-UC terrace with a partial 2nd layer (fig. S2A). "High-quality" is not defined by any metric (no defect density, no domain size), but the data that carry the claims are taken on atomically ordered areas and the Tc and gap are typical of these films (A-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine MBE film with ordered lattice and typical spectra; "high-quality" is qualitative only.

### A-02: Te content x ≈ 0.3 from the layer thickness

**Claim (verbatim).** "The Te concentration of the FeTexSe1-x film x ≈ 0.3 is estimated through the thickness of the 2nd layer (0.58 nm, fig. S2) (34)." (p. 3)

**Internal evidence.** The step height ≈ 0.58 nm is shown in fig. S2B and is read from the plot as 0.58 ± 0.03 nm. The conversion to x depends on the calibration in [34], which could not be opened (no open record; marked unverified). The same group's earlier paper [39] gives the same composition from the same step height ("x ≈ 0.7" in the FeTe1-xSex convention, i.e. Te ≈ 0.3; C-009), so the number is consistent across the two papers. No uncertainty on x is given.

**Literature.** [34] not reached. [39] consistent (C-009).

**Alternatives.** The composition is not used quantitatively anywhere in the argument; the FeSe/STO control (E-01) gives the same pattern.

**Standard practice.** An independent composition check (EDX, XPS, RHEED) would be usual but is not needed for the conclusions (P-3, P-4).

**Strongest reading.** The film's second layer is 0.58 nm thick and, on the authors' calibration, the Te fraction is about 0.3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: fig. S2B; C-009
- **Summary:** Step height shown and consistent with the group's earlier paper; the thickness-to-composition calibration was not reachable and carries no uncertainty.

### A-03: Only electron pockets, "confirmed" by QPI

**Claim (verbatim).** "Due to the heavy electron doping, there are only electron Fermi surfaces around the M points in the two-Fe BZ, which is confirmed by our quasiparticle interference experiments (fig. S1)." (p. 3)

**Internal evidence.** Fig. S1 shows a ring q1 with an electron-like dispersion and no visible q4 feature between an electron and a would-be hole pocket. The SM (p. 17) words the same result more weakly: the absence of q4 "suggests the absence of the hole pocket around the Γ point at the Fermi level". An absent QPI feature depends on scattering matrix elements and coherence factors and is not proof of an absent pocket.

**Literature.** The electron-only Fermi surface of FeSe/STO is established by ARPES [20, 51] (C-004: "no Fermi surface at the zone center (Γ)" for 1ML FeSe); not shown for Fe(Te,Se)/STO with x ≈ 0.3 in a source opened here.

**Alternatives.** A small hole pocket or band top near Γ that QPI at ±30 mV does not reveal. The pairing argument does not depend on a hole pocket being strictly absent: a hole pocket with the σd-even or σd-odd gap would change the symmetry analysis for the s± comparison.

**Standard practice.** Fermi surface from ARPES; QPI supporting (P-8, P-14).

**Strongest reading.** QPI shows electron-like dispersion and no sign of electron-hole scattering, consistent with only electron pockets.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3 versus SM p. 17, fig. S1; C-004
- **Would settle it:** ARPES on the same type of Fe(Te,Se)/STO film, or a statement that the main text should read "suggests".
- **Summary:** QPI is consistent with electron-only pockets but cannot "confirm" it; the SM itself says "suggests".

### A-04: Full gap above 10 meV, Tc ≈ 58 K

**Check.** Fig. S2C shows the 4.3 K spectrum with coherence peaks near ±13 meV (read at 100 dpi, ± 1 meV) and normalised spectra up to 45 K; S4A (99 mK, Pb tip) shows ≈ 0 conductance below |V| ≈ 5-6 mV, and the sample gap Δ is consistent with the 10-13 meV of C-004 ("The superconducting gap is ~10 meV for the δ1 band and ~13 meV for the δ2 band"). The "gap closing" Tc of 58 K is a linear extrapolation of five points (25-45 K) of the zero-bias conductance (S2C inset) to the value 1, 13 K beyond the last point and given without an uncertainty; it is consistent with values of ≈ 60 K in [39] (C-009: "around 60 K"). The claim says "gap closing temperature", which is what is extrapolated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: figs. S2C, S4A; C-004; C-009
- **Summary:** Gap and gap-closing temperature agree with earlier values; the Tc rests on a five-point extrapolation without uncertainty.

### A-05: Josephson hallmarks in the approach series

**Check.** Fig. 1E, F shows an approach series (Is = 0.1-4.5 nA) with a growing current maximum (Im ≈ 65 ± 5 pA at 4.5 nA) and zero-bias conductance peak (gJ ≈ 2.0 ± 0.1 µS), with the I-V shape typical of fluctuation-dominated Cooper-pair tunneling as described in [26] and in C-008 ("a Josephson current flows at small bias, with a maximum within a few microvolts around the Fermi energy", reflected in "a peak at zero applied bias").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1E, F; C-008
- **Summary:** Standard STM Josephson signature, shown over a range of tip-sample distances.

### A-06: Im and gJ proportional to Ic squared

**Check.** Fig. S3 shows Im proportional to gJ. The scaling with Ic² is the standard P(E)/phase-diffusion result: C-008 states "The maximum Josephson current ... is proportional to the square of the critical current IC of the junction" and C-011 shows that P(E) depends only on the environment, not on GN, with Ic from AB-type scaling across 0.005-1.35 G0 ("The probability distribution P(E) is only determined by the electromagnetic environment Z(ν) of the junction and independent of the normal state conductance GN"). So for a fixed tip and environment, gJ ∝ Ic² ∝ GN² (P-24, P-25). The proportionality holds for given environment impedance and temperature, which are not shown to be position independent, but the junction environment (leads, capacitance) does not change when the tip moves by 0.1 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: fig. S3; C-008; C-011
- **Summary:** Standard, confirmed in two sources opened here; applies at fixed environment.

### A-07: Coherence length 1.7 nm

**Check.** Taken from [39], where C-009 states "The coherence length ξ ≈ 1.7 nm is estimated from the vortex core size" (fig. S11 of that paper, 14 T). The citation says what the paper cites it for. Estimated from a single vortex; no uncertainty. Used only for an order-of-magnitude argument (C-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-009
- **Summary:** The number is in the cited source, with the stated method.

### A-08: Phase-sensitive Josephson experiments in cuprates

**Check.** Standard, widely accepted background (refs. 1-4: Van Harlingen 1995, Tsuei & Kirtley 2000, Wollman 1993, Tsuei 1994). None of the four was opened in this run, so confidence is limited to field knowledge; C-002 also states "such π-junctions are employed in various instances from finding the pairing symmetry".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** Established background; the four primary references were not opened.

### A-09: Phase-sensitive tests in iron-based superconductors face setbacks

**Check.** The argument is on p. 2: only a few phase-sensitive experiments exist on pnictides (refs. 23-25) and none on the heavily doped films; the multiband complexity is a standard point (refs. 5, 6). Refs. 23-25 are cited for pnictide junction experiments; the list in the paper contains them with matching records for [25] (arXiv:1711.05718). The statement is background and not tested in this review beyond the record check.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Summary:** Reasonable background; refs. 5, 6, 23-25 not opened.

## Group A summary

- Verdicts: 8 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04 (D-06), A-07 (C-05), A-06 (all gJ interpretation)
- Registry changes made in this phase: none
