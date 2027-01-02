# Phase 3: Group D, Angular magnetoresistance

### D-01: I along ab, out-of-plane scan

**Check.** Fig. 6b shows two-fold curves at all nine temperatures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Summary:** Every curve from 3 to 20 K has period 180°.

### D-02: angle and field convention

**Claim (verbatim).** "The rotation angles are defined as θ and ϕ, and shown in the schematics for both configurations" (p. 9, Figs. 6a, 7a)

**Internal evidence.** At 3 K, 9 T: Fig. 3c,d give ρ/ρ0 = 1.028 (H∥c) and 1.082 (H∥I). The θ scan (H⊥I, Fig. 6a,b) has ρ(90°)/ρ(0°) = 0.951. With θ from c as drawn, H⊥I in the plane gives 1.028 × 0.951 = 0.978, so H∥I should exceed it by 11 % (1.082/0.978). The in-plane scan (Fig. 6e) spans only 0.97-1.01, at most 4 % between any two directions. With θ = 0 in the ab plane instead, H⊥I in the plane is 1.028/0.951 = 1.081, matching H∥I and Fig. 6e.

**Literature.** Not a literature question.

**Alternatives.** Different field histories or remounting between field sweeps and rotations could shift values; the paper does not describe either. Fig. 3 field labels being wrong is another possibility.

**Standard practice.** Angle zero and field sweeps must agree (P-11). Checklist: P-5, P-11.

**Strongest reading.** The AMR fold symmetry is measured; which field direction θ = 0 denotes is doubtful.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c,d, 6a,b,e
- **Would settle it:** State the angle zero for each scan and show ρ(B) at fixed angles from the same run.
- **Summary:** With θ measured from c as drawn, Figs. 3, 6b and 6e cannot all hold; θ = 0 in the ab plane reconciles them.

### D-03: AMR amplitude grows on cooling

**Check.** Read from Fig. 6b: about 0.02 at 14 K and 0.05 at 3 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Summary:** Peak-to-peak rises from about 2 % at 14 K to 5 % at 3 K.

### D-04: in-plane scan, I along ab

**Check.** Fig. 6e,f show a four-cornered shape near 13-14 K and mainly two-fold curves at 20 K and 3 K. No repeat, warm-up curve or noise estimate is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6e
- **Summary:** Four corners appear near 12-14 K and fade toward 3 K.

### D-05: two-fold to four-fold across TN

**Claim (verbatim).** "angular-dependent magnetoresistance shifts from predominantly two-fold (in paramagnetic regime) to four-fold symmetry (in ordered state)" (Conclusions, p. 12)

**Internal evidence.** Fig. 6b stays two-fold (paper says so). Fig. 6e is four-fold only near TN and returns to two-fold at 3 K (paper says so). Fig. 7e stays mainly two-fold (paper says so). Only Fig. 7b develops a clear four-fold term.

**Literature.** Not a literature question.

**Alternatives.** See D-06 for setup terms.

**Standard practice.** A conclusion must carry the geometry and temperature limits of the results (P-10). Checklist: P-10, P-11.

**Strongest reading.** A four-fold AMR term appears in the ordered state for I ∥ c with out-of-plane rotation, and for I ∥ ab in-plane rotation near 14 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 6b, 6e, 7e
- **Would settle it:** A Fourier decomposition of each scan against temperature.
- **Summary:** Holds in some geometries only; three of four remain or return mainly two-fold in the ordered state.

### D-06: in-plane scan, I along c

**Claim (verbatim).** "There is two-fold component is majorly present at all measured temperatures across the transition" (p. 9, Fig. 7e)

**Internal evidence.** Fig. 7e shows period 180° at 20 K with peak-to-peak about 1.5e-4. For I ∥ c and B rotated in ab, 4mm symmetry requires period 90° in the paramagnet, so the 20 K term cannot be intrinsic to a perfect tetragonal crystal; field tilt, current misalignment or contact geometry are candidates (P-16). The observation is Supported; its intrinsic interpretation is judged in D-07.

**Literature.** Neumann's principle (textbook, not separately cited).

**Alternatives.** Rotator tilt; off-axis current; temperature drift.

**Standard practice.** Rotate the mounting by 90° or subtract the paramagnetic trace. Checklist: P-6, P-16.

**Strongest reading.** A two-fold signal is measured, at least partly of setup origin.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7e
- **Summary:** The two-fold term is present as plotted, but tetragonal symmetry forbids it above TN.

### D-07: thermal melting of anisotropy

**Claim (verbatim).** "consistent with the thermal melting or reduction of anisotropic spin-scattering contributions." (p. 9)

**Internal evidence.** The 20 K amplitude is of the same order as the low-temperature one.

**Literature.** No outside support.

**Alternatives.** A temperature-independent instrumental term plus a magnetic part.

**Standard practice.** Subtract the paramagnetic background before interpreting. Checklist: P-7, P-16.

**Strongest reading.** The low-temperature shape differs from the 20 K shape.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7e
- **Would settle it:** The control of D-06.
- **Summary:** A comparable two-fold term persists above TN, where symmetry forbids an intrinsic one.

### D-08: reconstruction of the Fermi surface

**Claim (verbatim).** "pointing to magnetic orderingdriven electronic-structure reconstruction consistent with two-fold and four-fold Fermi surface pockets." (Conclusions, p. 12; Abstract 'Fermi surface anisotropy across TN')

**Internal evidence.** No transport calculation is made. The paramagnetic Fermi surfaces (Fig. S9) closely resemble the ordered spin-down ones (Fig. S8e-h); spin-up differs mainly by a set of small pockets. The paper elsewhere attributes the AMR to spin scattering and anisotropy.

**Literature.** No source links these AMR shapes to Fermi-surface reconstruction.

**Alternatives.** Field-dependent spin scattering, domain repopulation, magnetocrystalline anisotropy and setup terms are not excluded.

**Standard practice.** Quantum oscillations, ARPES or a Boltzmann calculation. Checklist: P-7, P-9.

**Strongest reading.** AMR shape and size change across magnetic order. The Fermi-surface reading of it is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 6, 7, S9; paper: p. 12
- **Would settle it:** Boltzmann AMR from the two band structures, or quantum oscillations.
- **Summary:** Transport anisotropy changes with magnetic order; no evidence ties this to Fermi-surface pockets.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-08
- Registry changes made in this phase: none
