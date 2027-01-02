# Group C: Azimuthal spin deviations

### C-01: KW+W is bulk, S is surface

**Check.** Fig. S9b shows the feature labelled S without kz dispersion and KW+W moving with kz; the dashed guides are drawn by eye.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** kz scan supports the assignment.

### C-02: Parallel asymmetry falls from 90° to 22°

**Claim (verbatim).** "from 90° to 22°, it can be seen that the asymmetry of S//, which is directly proportional to the spin polarization, decreases" (Results, p. 11)

**Internal evidence.** Fig. 3d: in the KW window P∥ is about 0.07 at 90° and 0.04 at 22°. In the W window the extreme is about −0.10 at 90°, −0.16 at 67° and 45°, −0.09 at 22° (±0.015), so the fall is not steady.

**Literature.** None.

**Alternatives.** Total polarization changes with matrix elements, so P∥ alone does not measure direction.

**Standard practice.** Judge direction from the ratio with both components (P-12).

**Strongest reading.** The KW parallel polarization is smaller at 22° than at 90°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** Endpoints differ in the KW window; the W window is not monotonic.

### C-03: No final-state effects, so the initial-state spin is measured

**Claim (verbatim).** "This indicates that no final state effects are present when changing the photon energy from 40 to 20 eV, suggesting that we are measuring the initial state spin polarization" (Results, p. 13)

**Internal evidence.** The support is that 20 and 40 eV 'are comparable' (Fig. S10). The dominant signs do agree, and the larger P⊥/P∥ at 22° recurs. No angles are extracted at 40 eV and 90° is not repeated. By eye the sizes differ: P⊥ is near zero at 67° and 45° in Fig. S10c (under about 10°, against 14–18° at 20 eV), and at 22° it exceeds P∥ (above 45°, against 38–40°). Components that symmetry forbids at any kz appear at 40 eV: Py on Γ-X (Fig. S5, about 0.035 against Px 0.04 in the Kramers-Weyl window; smaller against Px in the Weyl window) and Px on Γ-Y (Fig. S6, up to 0.09, equal to Py). At 20 eV and 45°, Pz reaches 0.04–0.08 (Fig. S8); it must vanish if kz = 0 as the paper takes it, though a radial spin at kz ≠ 0 would also give it.

**Literature.** Light polarization can set the measured photoelectron spin [C-005]. Bulk and Fermi-arc spin studies of PtGa repeated with different polarizations [C-001, C-004]. The paper cites [38], [39], which I did not read.

**Alternatives.** Matrix-element spin polarization, interference between the overlapping cones, instrumental asymmetry. One p-polarization is used.

**Standard practice.** Vary light polarization as well as photon energy and show forbidden components vanishing (P-6, P-13, P-14).

**Strongest reading.** The sign of the radial polarization and the sense of rotation agree at 20 and 40 eV (Fig. S10), match DFT (Fig. 2) and reverse with k (Fig. S6): a qualitative initial-state signature. Sizes, and so angles, are not shown to be initial-state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, S5, S6, S8, S10; C-005; C-001
- **Would settle it:** Spin-EDCs at 0°, 45° and 90° with two light polarizations, showing forbidden components null.
- **Summary:** Signs agree at both photon energies; forbidden components and differing sizes show the quantitative spin angles cannot yet be assigned to the initial state.

### C-04: Clockwise deviation exceeds the uncertainty

**Claim (verbatim).** "a consistent clockwise spin-deviation from ideal parallel SML can be detected for both Kramers-Weyl and Weyl cones at 67°, 45°, and 22°, and this deviation is larger than the estimate of our measurement uncertainty" (Results, p. 13)

**Internal evidence.** Table 1: 67° 14 ± 9 and 14 ± 10 (1.4–1.6 σ); 45° 17 ± 9 and 18 ± 8 (1.9–2.3 σ); 22° 38 ± 17 and 40 ± 13 (2.2–3.1 σ). The two cones share the same systematic offset, so they are not independent. The 90° value, 6–7°, is nonzero where it must vanish. The forbidden components of claim C-03 are not in the budget.

At 40 eV (Fig. S10) the same sense is seen, weakly at 67° and 45°.

**Literature.** The paper's DFT predicts the clockwise sense.

**Alternatives.** A fixed rotation from detector asymmetry or alignment, or matrix elements, could give one sense at all azimuths.

**Standard practice.** Measure the control at 0° as well as 90° and on the mirrored quadrant, where the DFT sense should reverse (P-6).

**Strongest reading.** At 20 eV the fitted photoelectron polarization is rotated clockwise from radial at 67°, 45° and 22°.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Table 1, Figs. 3, S8
- **Would settle it:** Opposite-quadrant and 0° measurements with repeated acquisitions.
- **Summary:** A rotation of one sense is measured, but its excess over the true uncertainty and its initial-state origin are not shown.

### C-05: Deviation decreases with azimuth

**Claim (verbatim).** "Experimentally, the deviation is the largest at an azimuth angle of 22° and decreases at larger azimuthal angles." (Results summary, p. 14)

**Internal evidence.** From Table 1, a constant angle fits the four values: weighted means 12.2° (KW) and 15.4° (W) give χ² = 3.7 and 5.2 for 3 degrees of freedom. Dropping 90° and removing the shared 6–7° systematic, 67°, 45° and 22° still give only χ² = 1.9 and 4.2 for 2 (p ≈ 0.4 and 0.12). At 40 eV, however, P⊥/P∥ is plainly much larger at 22° than at 67° or 45° (Fig. S10c), which repeats the ordering. A decrease from 45° to 67° to 90° is not resolved. The paper's DFT gives the opposite order (36° at 67°, 15° at 22°). Symmetry requires zero at 0° [C-002], which was not measured.

**Literature.** [C-002] for the symmetry terms.

**Alternatives.** Azimuth-dependent matrix elements at both photon energies.

**Standard practice.** More azimuths, including 0°, and repeats (P-11, P-12).

**Strongest reading.** The photoelectron deviation is larger at 22° than at 45° and 67°, seen at 20 and 40 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Table 1, Fig. 4c, Fig. S10
- **Would settle it:** Reduce errors to about 5° and add 0°, 11° and 33°.
- **Summary:** The larger value at 22° recurs at 40 eV, but a steady fall with azimuth is not resolved and its initial-state origin is open.

### C-06: Deviations reach about 40°

**Claim (verbatim).** "Quantification of the spin deviation angle shows that it can reach up to ~40°" (Discussion, p. 15; Abstract)

**Internal evidence.** The ~40° is the single azimuth 22° (38 ± 17°, 40 ± 13°). Recomputing SI 12.3 for 45° gives 16.9° and 17.9°, as stated, so the arithmetic is right. The same experiment shows apparent angles at 40 eV, where symmetry requires 0°, of about 40° in the Kramers-Weyl window on Γ-X (Fig. S5; about 15° in the Weyl window) and up to about 45° on Γ-Y (Fig. S6). The 40 eV data at 22° also show a large rotation (Fig. S10c).

**Literature.** [C-005].

**Alternatives.** As in claim C-03.

**Standard practice.** A complete error budget with the control failures (P-4).

**Strongest reading.** The photoelectron in-plane angle at 22°, 20 eV, is about 40° with a large uncertainty.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Table 1, Figs. S5, S6, S8
- **Would settle it:** As for C-03.
- **Summary:** About 40° is one photoelectron value; apparent angles of similar size occur where symmetry requires none.

### C-07: 90° value as the systematic error

**Claim (verbatim).** "assuming that there is no spin deviation at 90° (There is a twofold screw axis along Γ-Y enforcing parallel SML.), the experimental spin deviations at 90° for the Kramers-Weyl and Weyl cones are used as systematic errors" (Methods, p. 19)

**Internal evidence.** The 90° control bounds errors only at that geometry and 20 eV. Forbidden components at 40 eV imply apparent angles up to about 45° (claim C-06), and 20 and 40 eV differ by more than 6–7° by eye (claim C-03). The text assigns 7° (KW) and 6° (W); SI 12.3 and Table 1 use 6° and 7°. At 90° the quoted 'experimental' NECD 0.99 ± 0.01 is the systematic itself.

**Literature.** [C-002].

**Alternatives.** Azimuth-dependent systematics are not captured by one geometry.

**Standard practice.** Controls at 0° and 45° (out-of-plane), Sherman and asymmetry calibration (P-5, P-6).

**Strongest reading.** The control is at the photon energy used for the angles; the large failures are at 40 eV. It gives at least 6–7° of error.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 19, 42; Figs. S5, S6, S8
- **Would settle it:** A systematic budget built from all forbidden components.
- **Summary:** One 90° control does not bound azimuth-dependent errors, and other controls, at 40 eV, fail by much more.

### C-08: Random error by propagation

**Claim (verbatim).** "the random error of deviation angle is obtained from integral errors using error propagation" (Methods, p. 19)

**Internal evidence.** Checked for 45°: propagation of the Fig. S13 integrals gives ±6.6° and ±3.9° (stated ±7°, ±4°); quadrature with 6° and 7° gives 9° and 8°. But SI 12.3 prints arctan(parallel/perpendicular) for arctan(perpendicular/parallel); Fig. S13d prints 0.009 for 0.0009; the Monte Carlo varies only peak centres and widths, not counting noise or amplitudes.

**Literature.** None.

**Alternatives.** Correlated fit parameters change the integrals.

**Standard practice.** Bootstrap the raw counts through the whole fit (P-15).

**Strongest reading.** The stated propagation reproduces the quoted random errors.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI 12, Fig. S13
- **Would settle it:** Bootstrap of raw counts.
- **Summary:** Arithmetic reproduces; formula misprinted and the error model omits counting noise.

### C-09: DFT predicts sense and order of magnitude

**Claim (verbatim).** "the DFT calculation can successfully predict the spin deviation direction and its order of magnitude" (Results, p. 14)

**Internal evidence.** DFT 36°, 31°, 15° against 14°, 17°, 38° at 67°, 45°, 22°. Same sense and same decade, but factors 1.8–2.6 and the opposite order. The paper states that DFT does not reproduce the details.

**Literature.** Paper's DFT.

**Alternatives.** Agreement in sense has even odds by chance.

**Standard practice.** Compare at the measured kz, including |⟨σ⟩|.

**Strongest reading.** Same sense and order of magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** Sense agrees; magnitudes differ by about two and the trend is opposite.

### C-10: Why KW and W angles are equal

**Check.** Reading a different energy for each band does not by itself make their angles equal; no argument or calculation is given. Table 1's DFT angles are nearly equal for the two cones, but no calculation shows that the choice of energies is the cause; in the paper's k·p model at α = 20 and one energy they differ (11° and 20° at 45°). Shared systematics in overlapping fits are an untested alternative.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 14, SI Section 2
- **Would settle it:** DFT angles of both bands at equal and at the measured energies.
- **Summary:** No reason is given why different energies should equalize the angles.

### C-11: Out-of-plane polarization small compared with in-plane

**Claim (verbatim).** "For 45°, although the out-of-plane component is larger than those at other angles, the polarization is still small compared to that of in-plane spin components shown in Figure 3." (SI 8, p. 36)

**Internal evidence.** Read from the fit lines at 500–600 dpi, averaged by eye over the windows of Fig. 3d at 45° (±0.015). Kramers-Weyl window: Pz ≈ +0.03 (plateau 0.045), P∥ ≈ +0.05, P⊥ ≈ −0.01. Weyl window: Pz ≈ −0.06, P∥ ≈ −0.10, P⊥ ≈ +0.045. So Pz is about half of P∥, and exceeds P⊥, the component that sets the deviation angle. On kz = 0 symmetry requires Pz = 0.

**Literature.** [C-002] for crystal symmetry.

**Alternatives.** Off-plane kz: a radial spin at kz ≠ 0 has Pz of the sign of P∥, as seen here. Then the deviation angle and |NECD| are three-dimensional quantities and the kz = 0 comparison does not apply. Matrix elements or asymmetry.

**Standard practice.** Include the third component and explain it (P-14).

**Strongest reading.** At 90°, 67° and 22° Pz is smaller; at 45° it is below the parallel component.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S8 and Fig. 3d
- **Would settle it:** Fix kz, and show Pz null at 45° under a changed geometry or photon energy.
- **Summary:** At 45° the out-of-plane polarization is about half the parallel one and exceeds the perpendicular one that defines the deviation angle.

## Group C summary

- Verdicts: 1 Supported, 7 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-06
- Registry changes made in this phase: none
