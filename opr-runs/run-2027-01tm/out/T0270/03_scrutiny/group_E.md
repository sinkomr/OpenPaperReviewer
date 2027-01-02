# Scrutiny, group E: DFT+DMFT and topology

### E-01

**Check.** Fig. 4A has diffuse weight above the Fermi level; Figs. 4B-C show a sharp f-derived feature. A model statement within DFT+DMFT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4A-C
- **Summary:** The calculated spectra show diffuse f weight at 290 K that sharpens on cooling.

### E-02

**Claim (verbatim).** "the temperature is still above the Kondo-coherence temperature, which is estimated to be around 9 K from the peak in the Hall coefficient [40], and this could account for the opening of a full gap not being observed in our calculations." (Results, p. 6)

**Internal evidence.** Asserted; no lower-temperature calculation.

**Literature.** [40] was not reached. [34] quotes a coherence temperature of 20 K [C-004], above the 12 K of the calculation. High-quality crystals stay metallic [C-001, C-002].

**Alternatives.** The gap may never open: nodal hybridisation or indirect overlap, which the paper's own H^t shows.

**Standard practice.** Temperature series to lower T (P-16).

**Strongest reading.** The calculation does not exclude a gap at lower T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 4C; C-001; C-004
- **Would settle it:** DMFT below 9 K, or a zero-temperature method.
- **Summary:** No calculation or measurement shows a gap opening below 12 K, and low-temperature experiments find a metal.

### E-03

**Claim (verbatim).** "the strongest intensity being at around 7 meV, close to that observed in the INS data, demonstrates that the strong band renormalization can largely be accounted for by ab-initio calculations." (Results, p. 6; Fig. S7)

**Internal evidence.** The measured maxima are at 4-5 meV (Figs. 1, 2), so 7 meV is 40-75% high. Fig. S7 was not supplied.

**Literature.** None needed.

**Alternatives.** Analytic continuation (Pade) can move peaks at these energies; no uncertainty is given.

**Standard practice.** P-15.

**Strongest reading.** DMFT renormalisation gives the meV scale to within a factor of about two.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; Figs. 1G, 2A-D
- **Would settle it:** Fig. S7 and the continuation uncertainty.
- **Summary:** 7 meV against 4-5 meV is agreement in order of magnitude only.

### E-04

**Claim (verbatim).** "This exhibits a gap between the N -th and (N + 1)-th states across the whole Brillouin zone, where N is the number of electrons, consistent with a fully open direct gap." (Results, p. 7; Fig. 4D)

**Internal evidence.** Fig. 4D shows the separation along Y-Γ-X-S-Γ-Z-U-R-Z-T; it is very small in places. Panel D has no energy-axis labels, and its dashed line lies well above the zero line (about 50 meV if it shares the scale of panel C).

**Literature.** The invariant of [41] is defined for gapped systems [C-009].

**Alternatives.** A closing away from the plotted lines is not excluded.

**Standard practice.** Minimum direct gap on a dense 3D mesh (P-17).

**Strongest reading.** N and N+1 are separated along the plotted path.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4D
- **Would settle it:** The minimum direct gap over a 3D mesh, with its value and k point.
- **Summary:** Only high-symmetry lines are shown, not the whole zone.

### E-05

**Claim (verbatim).** "Thus, the complete Z2 invariant is (1;000)" (Results, p. 7; Fig. 4E)

**Internal evidence.** Fig. 4E shows kx = 0, π and kz = 0, π only. These give ν0 = 1 and ν1 = ν3 = 0. ν2 is set by the ky = π plane.

**Literature.** In three dimensions there are four independent indices, each weak one tied to its own zone face [C-008]. Pnma has no symmetry exchanging b with a or c.

**Alternatives.** (1;010) is compatible with what is shown.

**Standard practice.** All three pairs of planes, or parity products at the eight inversion-invariant points (P-17).

**Strongest reading.** Within the model, the N-band manifold has ν0 = 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4E; C-008
- **Would settle it:** The ky = π Wilson loop or the parity eigenvalues.
- **Summary:** Planes for kx and kz fix the strong index and two weak ones; the third weak index needs ky planes, which are not shown.

### E-06

**Claim (verbatim).** "Dynamical-mean field theory demonstrates that this renormalized band structure corresponds to a topological Kondo insulating state" (Abstract; Results p. 7)

**Internal evidence.** The 12 K spectra show no full gap (p. 6), the indirect gap is closed (p. 7), and in Fig. 4D bands cross the zero line. ν0 = 1 for the N-band manifold follows from Fig. 4E. One U (6 eV) and one double counting (nf0 = 1) are used, without a sensitivity test. The methods give Im Σ of -14 meV at 12 K for the j = 5/2 states.

**Literature.** The zero-frequency Hamiltonian classifies interacting insulators [C-009]; for a semimetal it labels a band manifold, not an insulating state. Experiments find a metal [C-001, C-002].

**Alternatives.** The index could depend on U, double counting or the crystal field; not tested. Earlier work proposes other topologies (Möbius phases) [28-30].

**Standard practice.** Gap on a 3D mesh, robustness to U and double counting (P-16, P-17).

**Strongest reading.** In this DFT+DMFT model at 12 K the renormalised bands form a topological semimetal: direct separation along the plotted lines and ν0 = 1.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 6-7, Fig. 4C-E; C-009; C-001
- **Would settle it:** A calculated gap at the Fermi level at low T, and the index for a range of U and double counting.
- **Summary:** The calculation gives a nontrivial strong index for a band manifold of a state that has no gap at the Fermi level.

### E-07

**Check.** The main text shows no DFT+U band structure with spin-orbit coupling and no invariant for it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** DFT+U+SOC bands and their Wilson loops.
- **Summary:** No DFT+U calculation with spin-orbit coupling is shown.

### E-08

**Claim (verbatim).** "The DMFT calculations at 12 K still lack the full opening of the gap, which is in line with the INS measurements at this temperature showing a reduced depletion of the low energy spectral weight compared to 0.3 K." (Discussion, p. 7)

**Internal evidence.** Bose-corrected, the Fig. 3 points at 12 K are equal to or above those at 23 K (ratio about 1.0-1.4).

**Literature.** [C-007].

**Alternatives.** The raw ordering 12 K < 23 K is what thermal population gives for an unchanged chi''.

**Standard practice.** P-6.

**Strongest reading.** chi'' near 1 meV is higher at 12 K than at 0.3 K; that does not show a partial gap at 12 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-007
- **Would settle it:** chi'' at 12 K against 23 K with uncertainties.
- **Summary:** After thermal correction 12 K shows no depletion relative to 23 K, so there is no partial gap at 12 K to compare with.

### E-09

**Claim (verbatim).** "we assigned U values of 7.0 eV for Ce(4f ), 5.1 eV for Ni(3d), and 3.5 eV for Sn(3d) [51]" (Methods, p. 9)

**Internal evidence.** Sn 3d is a filled core level some 485 eV below the Fermi level (recalled, not checked against a source here); PAW calculations freeze it.

**Literature.** [51] was not opened.

**Alternatives.** A typo or an unused default in an automated U table.

**Standard practice.** State the orbital and shell actually corrected (P-5).

**Strongest reading.** The U on Ce 4f and Ni 3d are as stated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 9
- **Would settle it:** The input file or a corrected sentence.
- **Summary:** Sn has no valence 3d states, so the stated setting cannot act as described.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-06
- Registry changes made in this phase: none
