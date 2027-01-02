# Group E: QPI and interpretation

### E-01: flat feature in the Td QPI cut

**Claim (verbatim).** "For the Td domain, the QPI line cut (Fig. 4d, right) clearly resolves a nearly flat band feature near the Fermi level (EF )." (III.C)

**Internal evidence.** Fig. 4d shows a horizontal streak at about -5 meV across the full qy range. The field of view, pixel and energy steps, transform processing and set point are not given. A narrow spatially averaged peak modulated by disorder or the set point produces such a streak at all q; by itself it is not a band dispersion.

**Literature.** Set-point effects can add features to transformed dI/dV data, less strongly in grid acquisition than in constant-current maps [C-010].

**Alternatives.** Set point; broadband defect scattering of a localized resonance.

**Standard practice.** Processing and set point stated (P-6, P-12).

**Strongest reading.** Interference intensity is strong at the resonance energy over a wide q range, with no energy shift.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The streak is clearly visible; what it implies is judged in B-12.

### E-02: close agreement with calculation

**Claim (verbatim).** "aligns closely with the calculated band structure, featuring a surface state with weak dispersion in the Γ − Y direction" (III.C)

**Internal evidence.** Theory and QPI are plotted side by side on different axes (ky, qy), without the q-to-k relation or an overlay. The calculated band varies by about 35 meV, mostly below ky = 0.12 1/Å; the streak shows no such variation at small q.

**Literature.** Not needed.

**Alternatives.** Any narrow peak at EF would "align" equally.

**Standard practice.** Overlay with stated q(k) (P-13).

**Strongest reading.** Both show weight concentrated near EF, consistent within tens of meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Would settle it:** the calculated scattering dispersion overlaid on the QPI cut.
- **Summary:** Rough energy agreement only; no quantitative comparison.

### E-03: pronounced dispersion in the shifted-region QPI

**Claim (verbatim).** "the QPI signature in the shifted region reveals that this state exhibits pronounced dispersion (Fig. 4h, right)" (III.C)

**Internal evidence.** Fig. 4h, right, resolves no dispersing branch. The one feature near EF that runs across q is a weak horizontal streak at about -22 ± 5 meV, at the same energy for |qy| from 0 to 0.25 1/Å (profiles of the rendered panel in |qy| bins: maxima at -21, -22 and -26 meV). The calculated band of the left panel, mapped with q = 2k, goes from -85 meV at q = 0 to about -10 meV at |q| = 0.4; with q = k it covers the same energies over half the q range. Neither curve is followed (overlay figure in the synthesis). The shifted cut does differ from the Td cut in lacking the strong streak at EF, which agrees with the loss of the peak but does not show where the weight went. Other blobs near -0.22 and +0.08 eV at small q do not form a branch.

**Literature.** Wang et al. show what a traced dispersion in this compound looks like [C-001].

**Alternatives.** Low signal-to-noise or set-point normalization [C-010] could hide a branch; the colour scale is read from the PDF rendering, not raw data. A faint branch cannot be excluded, so the verdict is not Contradicted.

**Standard practice.** Traced peaks against q with overlay, raw transforms (P-6, P-13).

**Strongest reading.** The shifted region's interference signal near EF is weak and contains a roughly non-dispersing streak. No experimental dispersion is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-08
- **Basis:** paper: Fig. 4h and caption
- **Would settle it:** QPI maps with better signal, with traced dispersion, shown with and without symmetrization and set-point normalization.
- **Summary:** The panel shows no resolvable dispersing branch matching the calculation.

### E-04: direct momentum-space verification

**Claim (verbatim).** "This transition from a flat to a dispersive band driven by surface stacking order provides a direct momentum-space verification for the origin of the suppression of the high-DOS peak." (III.C)

**Internal evidence.** The momentum-space measurement of the "dispersive" side is E-03, which is not established. The remaining dispersive band is a calculation.

**Literature.** Not needed.

**Alternatives.** Suppression from another termination or variant (C-02, C-08).

**Standard practice.** An independent momentum measurement (P-7).

**Strongest reading.** A calculation offers a candidate origin; experiment does not verify it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 4h
- **Would settle it:** a measured dispersion in an identified shifted domain.
- **Summary:** There is no measured dispersion to verify the origin with.

### E-05: dimensionality shift explains the quenching

**Claim (verbatim).** "This shift in dimensionality from a nearly flat 1D-like band to a dispersive state explains the quenching of the sharp resonance at EF ." (III.C)

**Internal evidence.** The calculated Γ-Y variation grows (D-02). No DOS is computed (D-03), no kx dispersion is shown for either slab, and the experimental dispersion is not established (E-03).

**Literature.** Not needed.

**Alternatives.** Different termination; change of surface-layer weight or tunnelling matrix element.

**Standard practice.** Simulated spectra for both geometries (P-16).

**Strongest reading.** The larger calculated dispersion is a candidate explanation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03, E-03
- **Basis:** paper: Fig. 4
- **Would settle it:** calculated LDOS reproducing the measured loss of the peak, plus a measured dispersion.
- **Summary:** A plausible calculated mechanism, not a demonstrated explanation.

### E-06: no clear topological change

**Check.** The paper shows no evidence for a QSHI or other topological change, and the state's weight on two layers (D-04) argues against a decoupled monolayer. The statement claims no more than that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A cautious negative statement consistent with the data.

### E-07: gap from band-edge shifts

**Claim (verbatim).** "but instead arises from slight shifts in the band edges." (III.C)

**Internal evidence.** No band edge is identified, no shift quantified and no simulated spectrum shown. The two measured shifted spectra disagree about the gap (C-05).

**Literature.** Not needed.

**Alternatives.** Correlation, inelastic or set-point effects; a different termination.

**Standard practice.** Simulated spectrum with identified edges (P-16).

**Strongest reading.** A possible explanation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: III.C
- **Would settle it:** calculated LDOS identifying the edges that bound the measured dip.
- **Summary:** The explanation is asserted without any supporting analysis.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
