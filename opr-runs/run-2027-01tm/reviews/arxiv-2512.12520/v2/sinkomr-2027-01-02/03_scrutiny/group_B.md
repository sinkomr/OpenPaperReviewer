# Group B: Scanning tunneling spectroscopy

### B-01: effective band gaps

**Claim (verbatim).** "For all films, the effective band gaps Eg range from 0.15 to 0.22 ± 0.10 eV, consistent with earlier studies" (Sec. III, p. 2)

**Internal evidence.** Read from Fig. 1b: 0.17, 0.195, 0.215 and 0.145 eV for pp, pn thin, pn thick and nn (±0.015 eV), in line with the stated range. The spectra are smooth with no sharp edges; edges come from line fits whose windows are not given.

**Literature.** No outside benchmark was checked; the earlier studies the paper cites were not compared value by value.

**Alternatives.** At 300 K thermal broadening is about 3.5 kT = 0.09 eV, comparable to the ±0.10 eV and to the differences between films.

**Standard practice.** Fit windows and sensitivity of the edges to them (P-8, P-19).

**Strongest reading.** All four films show a low-conductance region of order 0.2 eV wide.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, SI II
- **Would settle it:** Low-temperature STS, or edge positions under varied fit windows.
- **Summary:** The values match the plot, but room-temperature broadening and ±0.10 eV leave them coarse.

### B-02: Fermi level positions

**Check.** In Fig. 1b the valence-edge markers of pp and pn thin sit at +0.01 and +0.005 V. The statement is worded as a suggestion about the surface region probed by STS and stands on that basis, within the band-edge uncertainty of B-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Summary:** The fitted valence edges for both films lie within about 0.01 V of zero bias.

### B-03: midgap shift of pn thick

**Claim (verbatim).** "presumably due to hole generation induced by antisite defects such as BiTe and SbTe in (Bi1−x Sbx )2 Te3 21,22 resulting in carrier compensation" (Sec. III, p. 3)

**Internal evidence.** pn thick has the lowest x and y_Te = 2.3 (Table I). No measurement shows that its antisite density differs from the others; the cited references were not opened.

**Literature.** Antisite acceptors are a familiar mechanism in the family.

**Alternatives.** Band bending, thickness, and the lower Sb content itself; none is excluded.

**Standard practice.** A defect count (STM) per film.

**Strongest reading.** pn thick has E_F closer to midgap than its x alone would suggest.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 1b
- **Would settle it:** Atomic-resolution STM defect densities for the four films.
- **Summary:** No defect measurement links pn thick to more antisites.

### B-04: Dirac point energies

**Claim (verbatim).** "STS spectra for pn thick shows EDP near 50 meV (Fig. 1(c)), while for nn, EDP is near -50 meV (Fig. 1(d))." (Sec. III, p. 2-3)

**Internal evidence.** In Fig. 1d (pn thick) the arrow is at about +0.045 V. In Fig. 1e (nn) the arrow is at about -0.02 V while the dotted minimum is near -0.05 V. The text and caption cite panels 1(c), 1(d); the data are in 1(d), 1(e). The minima are broad and rounded, not a sharp V.

**Literature.** No outside benchmark needed.

**Alternatives.** A conductance minimum at 300 K with smoothing need not mark the Dirac point.

**Standard practice.** Dirac-point criterion and uncertainty (P-19).

**Strongest reading.** The surface-sensitive minimum lies slightly above E_F for pn thick and slightly below for nn.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, 1e
- **Would settle it:** Low-temperature spectra with a stated criterion for E_DP.
- **Summary:** The signs hold; the plotted nn arrow is at -20 meV and the minima are broad.

### B-05: direction of carrier change

**Claim (verbatim).** "The shift of the EDP from above to below EF indicates a change in carrier dominance from electrons to holes." (Sec. III, p. 3)

**Internal evidence.** Fig. 1c draws p-type as E_F below E_DP and n-type as E_F above E_DP. Moving E_DP from above E_F to below E_F is therefore holes to electrons.

**Literature.** Standard Dirac-cone filling.

**Alternatives.** None; it reads as a wording inversion.

**Standard practice.** P-13.

**Strongest reading.** The shift indicates a change from hole to electron surface carriers.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c schematic
- **Would settle it:** Correct the sentence.
- **Summary:** By the paper's own schematic, E_DP above E_F means holes, so the order is reversed.

### B-06: bulk insulating, accessible surface states

**Claim (verbatim).** "the positions of both EDP and EF within the bulk band gap suggest bulk insulating behavior with distinguishable and accessible TSSs" (Sec. III, p. 3)

**Internal evidence.** The "SS" and "Bulk" spectra of Fig. 1d, 1e are both tunneling from the same top surface and differ mainly in amplitude near E_F. No transport temperature dependence of R_sheet is shown to establish insulating behaviour. The Hall densities (0.5 to 1.5e13 cm^-2) are far above what E_DP within 50 meV of E_F implies (claim C-03).

**Literature.** Weyrich et al. [C-002] expect about 5e12 cm^-2 for surface states and say about 3e13 exceeds them, though they still judge bulk transport much reduced there. The densities here lie within that range.

**Alternatives.** Tip-induced band bending, and surface band positions differing from the film interior. Neither is excluded.

**Standard practice.** R(T), gating or angle-resolved photoemission (P-7).

**Strongest reading.** At the top surface E_F lies inside the room-temperature STS gap.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, 1e; Fig. 2; Table II; C-002
- **Would settle it:** R_sheet(T) from 300 K down and a gate or thickness series.
- **Summary:** Two tip heights give similar curves, and the Hall densities exceed what the reported Dirac-point positions imply.

### B-07: n-to-p trend with Sb

**Claim (verbatim).** "an n-to-p transition with increasing Sb composition is apparent for our nn, pn thin, and pp films (Fig. 1(b))" (Sec. III, p. 3)

**Internal evidence.** x = 0.61, 0.64, 0.67 (±0.02) for nn, pn thin, pp; thickness 34, 20, 5 nm and y_Te 2.6, 2.4, 2.7 also differ.

**Literature.** The direction agrees with [C-001].

**Alternatives.** Thickness or Te content could drive the E_F shift.

**Standard practice.** A series at fixed thickness.

**Strongest reading.** Among these three films, higher nominal x goes with E_F nearer the valence edge.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 1b
- **Would settle it:** Fixed-thickness composition series.
- **Summary:** E_F moves as stated, but x differs by 0.03 steps at ±0.02 and thickness varies too.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06
- Registry changes made in this phase: none
