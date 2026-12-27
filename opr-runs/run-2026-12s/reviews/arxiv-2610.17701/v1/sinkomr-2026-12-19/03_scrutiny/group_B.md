# Group B: Vortex imaging, QPI and the dispersive (Bi2Te3-derived) branch

### B-01: Star-shaped vortex with six-direction modulations over more than 40 nm

**Check.** Fig. 2A (50 nm window) shows a compact bright core with tails in two main directions; it cannot show modulations reaching more than 40 nm in six directions, since that needs a field of view of about 80 nm. Fig. 3A (100 nm window, island outline dashed) shows long stripes toward the north-east and south-west reaching the island edge, with fainter structure in other directions; "clear sixfold symmetry" (Fig. 3A caption) is not evident to the reader and no angular analysis is given. The stripes run up to the island boundary, so edge reflections cannot be excluded as part of the pattern. Whether Fig. 2A and Fig. 3A show the same vortex is not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2A, Fig. 3A
- **Would settle it:** an angular profile of the zero-energy map around the core (a six-lobed harmonic) and a statement of which vortex is in which figure.
- **Summary:** An anisotropic extended pattern is shown, most clearly along one axis; the six-direction, 40 nm description is not evident in Fig. 2A and weak in Fig. 3A.

### B-02: Star shape attributed to the Bi2Te3 Fermi surface

**Check.** The attribution rests on ref 42 and 43 (not opened) and on the absence of a second vortex. No Fermi-surface measurement of this film, and no calculation of the expected vortex shape, is given. The paper itself says the origin of the standing-wave-like modulation "is less clear" (p. 4), and that other scenarios are in the Supplementary Materials, which were not supplied. The inference is hedged ("associate ... primarily"), which makes it a plausible assignment and not a result.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** the vortex shape computed from the measured constant-energy contours, or a QPI-derived Fermi contour with its symmetry.
- **Summary:** A reasonable but untested assignment, hedged by the paper itself.

### B-03: Common origin of normal-state QPI and vortex-core modulation

**Check.** Fig. 2G shows line profiles of the FFT against energy from -3 to +3 meV, with weak side features at about 0.2-0.3 Angstrom^-1 that do not move visibly over the 6 meV window. A non-dispersing feature over a window this narrow does not discriminate between QPI and other sources, because Bi2Te3 QPI vectors also change little over 6 meV. Energies of +/-3 meV lie at the coherence peaks reported at 2.2-3.1 meV (Fig. 2I) and not clearly "outside" the gap, which weakens the inside/outside comparison. The comparison with the pristine Bi2Te3 QPI (Fig. S8) and the alternatives are in unsupplied material. The paper's own wording is "consistent with", a weak claim.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2D-G; Fig. S8 not supplied
- **Would settle it:** QPI at energies well outside the gap (for example 10-30 meV) in the same field, and the pristine reference.
- **Summary:** A weakly dispersing ring is shown; the narrow window and missing reference make "common origin" a consistent picture, not a result.

### B-04: Linear, X-shaped dispersion of the high-energy branch

**Check.** Fig. 3B and 3F show two peaks moving outward in energy with distance, from about +/-1.5 meV at 10 nm to about +/-2.2 meV at 20 nm from the core, along one line. Linear dispersion over a 10 nm span is shown by the fit. Xu et al. [C-007] report the same behaviour in Bi2Te3/NbSe2 ("The splitting energy increases linearly with r"), so the observation is the ordinary CdGM-like pattern. One line cut in one vortex.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3B and 3F show peaks moving outward with distance over 10-20 nm, as CdGM-like states do.

### B-05: Fitted k_F and E_F "consistent with ARPES and QPI"

**Claim (verbatim).** "The extracted parameters ( 𝑘𝐹 ~0.3 nm-1, 𝐸𝐹 ~300 meV) are consistent with previous Angle-resolved photoemission spectroscopy (ARPES) results and our QPI pattern on 1QL-Bi2Te3(48) (Fig. S10)" (p. 5)

**Internal evidence.** The fit is in Figs. S8A/S10, not supplied. Calculations from the stated numbers (linear estimate): hbar v_F = E_F / k_F = 300 meV / 0.3 nm^-1 = 1.0 eV nm, so v_F = 1.0 eV nm / (6.58 x 10^-16 eV s) = 1.5 x 10^6 m/s. The QPI ring in Fig. 2F has radius 0.31 +/- 0.03 Angstrom^-1 = 3.1 nm^-1, ten times the quoted k_F and five times 2 k_F.

**Literature.** Li et al. [C-009] describe the 1 QL film as "a nearly parabolic free-electron-like band crossing the Fermi level and a gap (~0.5 eV) between CB and VB" and plot the Fermi velocity against thickness (their Fig. 4): about 4.6 x 10^5 m/s at 1 QL, falling to 3.3 x 10^5 m/s (the 3.32 x 10^5 m/s of the text) for thick films. The quoted values (v_F = E_F/(hbar k_F) = 1.5 x 10^6 m/s) are 3.3 times the 1 QL value of ref 48 (a first draft compared with the thick-film value and gave 4.6 times, which was the wrong comparison). A parabolic band would give 2E_F/(hbar k_F) = 3.0 x 10^6 m/s, 6.5 times. If the unit is Angstrom^-1 (k_F = 3 nm^-1), a parabolic band with E_F = 300 meV has m*/m_e = 0.0381 eV nm^2 x k_F^2 / E_F = 0.0381 x 9 / 0.300 = 1.14 (using hbar^2/2m_e = 0.0381 eV nm^2), about one electron mass, which fits a free-electron-like band and the ring radius of Fig. 2F. With k_F = 0.3 nm^-1 as printed, the same formula gives m*/m_e = 0.0381 x 0.09 / 0.300 = 0.011, which is not a physical band mass here.

**Alternatives.** A misprint of the unit (nm^-1 for Angstrom^-1) would remove the inconsistency.

**Standard practice.** Parameters stated with units that agree with the QPI, with an uncertainty, and the fit shown (P-28).

**Strongest reading.** If the unit is a misprint, the parameters are consistent with a free-electron-like 1QL band and the Fig. 2 QPI. As written, they are not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5, Fig. 2F; C-009
- **Would settle it:** the BdG fit in Fig. S10 and the units used in it.
- **Summary:** As printed (k_F 0.3 nm^-1, E_F 300 meV) the numbers imply v_F 3.3 times the 1 QL ARPES value and a ring ten times smaller than Fig. 2F; a unit misprint would reconcile them.

### B-06: Dispersive states come from the Bi2Te3 layer

**Check.** The assignment rests on B-04 to B-05 and the resemblance to thick Bi2Te3/NbSe2 [C-007]. The paper's own argument on p. 6 is that a 1QL Bi2Te3 has no gapless Dirac state (E-01), whereas the cited analogy relies on "the large EF of the Dirac surface states". In Bi2Te3/NbSe2 itself, films of 1-3 QL show zero-distance splitting like a conventional s-wave superconductor and only 4-6 QL films show finite-distance splitting [C-007]. So the analogy to the Dirac-state case does not carry over to 1QL, and the layer assignment of this branch to Bi2Te3 is an inference from similarity, not a layer-resolved measurement. A free-electron-like 1QL band with proximity-induced pairing would also give dispersive CdGM states.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5-6; C-007, C-009
- **Would settle it:** a layer-resolved measurement or a BdG calculation with the 1QL band and the stated pairing.
- **Summary:** A Bi2Te3-layer origin is plausible; the cited Dirac-state analogy does not apply to a 1QL film that the paper itself says has no Dirac state.

## Group B summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05, B-06 (C-06, C-07)
- Registry changes made in this phase: none
