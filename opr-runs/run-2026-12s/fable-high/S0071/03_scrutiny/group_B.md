# Phase 3: Group B — Re O2 edge

Values read from figures carry the reading uncertainties given in `00_extraction.md`.

### B-01: Blueshift and decay of the ~45 eV feature

**Claim (verbatim).** "The positive signal at ~45 eV shifts to higher energies (blueshift) with concomitant decreases in amplitude." (p. 5)

**Internal evidence.** The decrease in amplitude is shown: the 44–45 eV average falls from 9.0 to about 2.7 ×10⁻⁴ between 0.2 and 1.8 ps (Fig. 2d). The shift is not shown. At 0.07 ps the lineout has maxima at 44.95 and 46.15 eV; at 1.7 ps it has one maximum at 46.28 eV and only a shoulder near 45.0 eV (Fig. 2b). No peak position is plotted against delay. In the SVD, component 1, which the SI says is "an order of magnitude more intense" than the rest, has its lower maximum at 45.1 eV at all four delays (Fig. S2a).

**Literature.** Not needed.

**Alternatives.** Two features at fixed energies with different decay rates give the same pair of lineouts as one shifting feature. The 46.2 eV feature moves by 0.13 ± 0.14 eV between the two lineouts, which is not a resolved shift.

**Standard practice.** A fitted peak position against delay, with its uncertainty (P-18).

**Strongest reading.** The ~45 eV feature loses amplitude within about 1 ps while the ~46.2 eV feature persists; spectral weight therefore moves to higher energy, without a demonstrated shift of either peak.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 2b, 2d, p. 5; Fig. S2a, p. 17
- **Would settle it:** peak positions from fits to each delay's spectrum, plotted against delay with uncertainties
- **Summary:** The amplitude decrease is shown; a shift of the ~45 eV peak is not, and the lineouts fit equally well two fixed features with different decays.

### B-02: A steady bleach at ~47.8 eV

**Claim (verbatim).** "There is a decrease in absorption (Fig. 2a, blue) that is centered around ~47.8 eV and does not shift spectrally or experience a decrease in amplitude." (p. 5)

**Internal evidence.** A negative band near 47.3–48 eV is present from time zero to the end of the scan and its position does not visibly move (Fig. 2a). Its amplitude is not constant: the band is darker near 0.38 and 0.92 ps and lighter between, and the negative lobe of SVD component 1 goes from −2.5 to −1.6 ×10⁻⁴ (±0.2) between 0.07 and 1.5 ps, a fall of about a third (Fig. S2a). The second and third components carry a further decaying negative lobe near 46.5 eV (Fig. S2b).

**Literature.** Not needed.

**Alternatives.** Not applicable to an observation.

**Standard practice.** A kinetic trace of the bleach, as given for the positive feature (P-18).

**Strongest reading.** A bleach near 47.5–48 eV persists to 1.85 ps without a visible spectral shift; its amplitude varies and, by the paper's own decomposition, falls by about a third.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, p. 5; Fig. S2a, p. 17
- **Would settle it:** a kinetic trace of the 47.3–48 eV window with its noise level
- **Summary:** The bleach persists without visible shift, but Fig. S2a shows its amplitude falling by about a third, although the claim says it does not "experience a decrease in amplitude".

### B-03: Positive signal at 44–46.5 eV assigned to holes

**Claim (verbatim).** "This suggests that the increased absorption between ~44–46.5 eV is primarily due to the photoexcited hole population in the VBs." (p. 6)

**Internal evidence.** The assignment rests on the state-filling calculation: hole-only spectra are positive at 44–46.5 eV and electron-only spectra are negative above about 47.5 eV (Fig. 2c, Fig. S4). The sign pattern of the data, positive below and negative above, matches. The match in detail is weaker (see B-04).

**Literature.** The paper's method reference says that assigning hole and electron features "on the simple basis of increases or decreases in absorption ... is often impossible" and that in reflection "changes in the real and imaginary parts of the refractive index must be considered" [C-004]. A reference the paper cites for band-gap effects reports that in ZnO carrier-induced screening controls the core-exciton energies "while Pauli blocking remains negligible" [C-009]. The model here is state blocking only and "does not account for carrier density" (SI p. 19).

**Alternatives.** (i) A shift or broadening of the static resonance from screening or lattice heating gives positive and negative lobes around the edge without any state filling; the paper names band-gap renormalisation but assigns it only a tenfold weaker component. (ii) Mixing of the real part of the refractive index into the reflectivity. Neither is tested.

**Standard practice.** P-8, P-22, P-26, P-27. A fluence series would separate state filling, which scales with density, from shifts.

**Strongest reading.** The sign pattern is that expected for holes below and electrons above the edge, and a state-filling calculation reproduces it qualitatively. "Primarily" is not established, because the competing contributions are not modelled.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 2c, p. 5; SI p. 19; C-004; C-009
- **Would settle it:** a fluence dependence of the lineouts, and a calculation that includes screening and the conversion to reflectivity
- **Summary:** The sign pattern fits hole and electron state filling qualitatively; that holes are the primary cause is not shown because screening, heating and reflectivity effects are not modelled.

### B-04: Agreement of the model with the 0.07 ps spectrum

**Claim (verbatim).** "This theoretical assignment agrees well with experimental spectra immediately following photoexcitation, suggesting that transitions are being probed from deep VBs into CBs near the CBM." (p. 6)

**Internal evidence.** In Fig. 2b the 0.07 ps calculation has maxima at 43.95 and 45.9 eV and a minimum at 44.8 eV; the measurement has maxima at 44.95 and 46.15 eV. The calculated minimum falls within 0.15 eV of the measured lower maximum, and the calculated lower peak is 1.0 eV below it. The upper peak and the bleach near 48 eV agree to about 0.25 eV. Both curves are normalised and vertically offset, so amplitudes cannot be compared. No measure of agreement is given, and the model was evaluated at four cutoff values per carrier.

**Literature.** The method paper compared data with 560 modelled occupations [C-004].

**Alternatives.** Not applicable.

**Standard practice.** A residual or goodness-of-fit and a stated energy alignment (P-21, P-26).

**Strongest reading.** The calculation reproduces a two-peak positive structure and a bleach; the lower peak is displaced by about 1 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b, p. 5; C-004
- **Would settle it:** residuals between model and data for each modelled occupation
- **Summary:** The model gives two positive peaks and a bleach, but its lower peak is 1.0 eV below the measured one and its minimum sits where the data peak.

### B-05: Holes thermalise, electrons hardly

**Claim (verbatim).** "This suggests that there is … significant thermalization of holes at the Re O2 edge following photoexcitation, but minimal thermalization of electrons." (pp. 6–7)

**Internal evidence.** The inference is drawn from two lineouts. The 0.07 ps spectrum is matched with Eh = 3.1 eV and Ee = 2.0 eV; the 1.7 ps spectrum with Eh = 2.0 eV (text, p. 6) or 1.5 eV (Fig. 2 caption) and Ee = 2.0 eV. The change between the lineouts is real: the ~45 eV feature decays (B-01). Three points limit what follows from it.

1. The electron cutoff is already 2.0 eV at 0.07 ps. With the calculated gap of 1.2 eV that is 0.8 eV above the CBM, when a 3.1 eV photon can place electrons up to 1.9 eV above it. An unchanged cutoff therefore cannot distinguish "electrons do not relax" from "electrons relaxed before the first lineout". The instrument response is not stated.
2. The two edges need different electron cutoffs at the same delay, 2.0 eV at Re and 3.1 eV at Se (p. 8). One electron population cannot have both. The paper attributes this to element-specific sensitivity, but its own Re-edge calculation changes strongly between Ee = 2.0 and 3.1 eV (Fig. 2c, bottom; Fig. S4b), so the Re edge is not insensitive to those states.
3. The "thermalised" hole cutoff of 2.0 eV still places holes 0.8 eV below the VBM at 1.7 ps, and caption and text disagree on the value.

The cutoffs are picked from a grid of four by eye.

**Literature.** The method paper stresses that such assignments need the full occupation search and the reflectivity treatment [C-004].

**Alternatives.** Population decay rather than cooling: every assigned feature at both edges, including the Se electron feature, changes with the same 0.7–0.9 ps constant (Figs. 2d, 3d). Auger recombination is established in this material [C-006] and the density here is about one pair per cluster (A-04). Lattice heating is another. None is tested.

**Standard practice.** P-8, P-16, P-21, P-25, P-26.

**Strongest reading.** Between 0.07 and 1.7 ps the Re-edge hole-assigned feature near 45 eV decays while the bleach above the edge changes less, and the state-filling model can mimic this by lowering only the hole cutoff. That is narrower than the claim: it does not show that electrons fail to thermalise.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b and caption, p. 5; pp. 6, 8; Fig. S4b; C-006
- **Would settle it:** the instrument response and time zero, a fluence series, and a fit of both edges at each delay with one shared carrier distribution
- **Summary:** The hole-assigned feature decays while the bleach changes less, but an unchanged electron cutoff cannot exclude sub-resolution cooling, and the two edges need incompatible electron cutoffs.

### B-06: 0.8 ± 0.2 ps and a ~0.4 eV shift

**Claim (verbatim).** "The spectral shift associated with hole thermalization in the VBs occurs on a timescale of 0.8 ± 0.2 ps, with an energy shift of ~0.4 eV (Fig. 2d)." (p. 7)

**Internal evidence.** Fig. 2d is the ΔOD averaged over a fixed window, 44–45 eV, against delay: an amplitude trace, not a peak position. Its fitted constant is printed as 0.8 ± 0.2 ps. Checked by eye: the fit falls from 9.0 to a plateau of 2.7 ×10⁻⁴, so one time constant after the peak it should be near 5.0 ×10⁻⁴, and the trace at 0.95–1.0 ps lies between 4.2 and 5.3 ×10⁻⁴. The constant is therefore in keeping with the trace. The fit function, the treatment of the plateau and the origin of ±0.2 are not stated; the scan ends 1.85 ps after time zero, about two time constants. No figure shows a 0.4 eV shift (see B-01), and the pre-zero baseline sits near −1 ×10⁻⁴.

**Literature.** Not needed.

**Alternatives.** An amplitude decay in a fixed window is equally what population loss gives.

**Standard practice.** P-3, P-9, P-18.

**Strongest reading.** The 44–45 eV signal decays with a time constant of about 0.8 ps to a non-zero plateau. The "spectral shift" and its size are not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d, p. 5; p. 7
- **Would settle it:** peak position against delay, and the fit model with its parameters
- **Summary:** A 0.8 ps amplitude decay in the 44–45 eV window is shown; Fig. 2d is not a spectral shift and no figure shows the stated 0.4 eV.

### B-07: SVD components assigned to holes, band-gap renormalisation and electrons

**Claim (verbatim).** "The first component is best described by hole thermalization in the VBs, as demonstrated by our BSE theory in Figure 2c (top). The second and third components are well described by band gap renormalization (BGR) and absorption by electrons in the CBs." (p. 7)

**Internal evidence.** SI Note 3 keeps three singular values and ascribes "component 1 to holes, component 2 to electrons, and component 3 to band gap renormalization". Three problems:

1. A single SVD component is one fixed spectrum times one time trace, so it cannot describe thermalisation, a change of spectral shape. In Fig. S2a the maxima stay at 45.1 and 46.3 eV with a height ratio of 0.84–0.85 at 0.07 and 1.5 ps.
2. Component 1 contains the negative lobe near 48 eV that the main text assigns to electrons, so it is not a hole spectrum.
3. Components 2 and 3 are shown only "as a weighted average" with unstated weights (Fig. S2b), so their separate assignment cannot be examined; main text and SI give the two in opposite order.

No singular values are shown. Also, at 1.5 ps component 1 has the 45.1 eV peak at 0.85 of the 46.3 eV peak, yet the 1.7 ps lineout in Fig. 2b shows about 0.5.

**Literature.** No benchmark source for SVD practice was opened; this is judgement (P-28).

**Alternatives.** SVD components are orthogonal by construction; physical spectra are not.

**Standard practice.** Singular values, each component's spectrum and time trace, and a model-based fit before physical labels are attached (P-9, P-11, P-28).

**Strongest reading.** Three components reconstruct the Re-edge map (Fig. S2c); their physical labels are by inspection.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Note 3 and Fig. S2, p. 17; p. 7; Fig. 2b
- **Would settle it:** singular values, each component shown separately, and a global fit with physically constrained spectra
- **Summary:** One SVD component has a fixed shape and cannot represent thermalisation; components 2 and 3 are shown only as an unspecified average, so the physical labels are not demonstrated.

### B-08: Band-gap renormalisation at ~46.5 eV

**Claim (verbatim).** "In addition to photoexcited electron and hole dynamics, SVD reveals that BGR is observed around ~46.5 eV." (p. 7)

**Internal evidence.** The only evidence is Fig. S2b: a derivative-like shape, positive near 44.7 eV and negative near 46.5 eV, at most 8 ×10⁻⁵, which decays over the scan. The paper describes BGR as "causing a red shift of the XUV transition to the CB immediately following photoexcitation". No shift of the edge is measured against delay or fluence, and the combined curve mixes what the SI calls the electron component with the BGR component.

**Literature.** The reference cited for the mechanism studies ZnO and reports that photoexcited carriers tune Coulomb screening and core-exciton binding energies, giving spectral blue shifts [C-009]. It supports carrier-induced screening as a mechanism in general; it does not report a red shift from gap narrowing, and it is in a different material and regime.

**Alternatives.** A derivative-like residual arises from any small shift or broadening of the main feature: thermal shift, changing line width, or the difference in decay rates of the 45 and 46.2 eV features (B-01). Orthogonality forces the residual of component 1 into such a shape.

**Standard practice.** A fluence series, since renormalisation scales with density (P-8, P-27, P-28).

**Strongest reading.** A weak derivative-like component near 44.7–46.5 eV exists in the decomposition. Its cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: Fig. S2b, p. 17; p. 7; C-009
- **Would settle it:** edge position against fluence and delay, from fits to the raw spectra
- **Summary:** The BGR label rests on a tenfold weaker, derivative-like SVD residual shown only as a weighted average; no edge shift is measured and the cited source reports blue shifts in ZnO.

## Group B summary

- Verdicts: 0 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03 (C-08, E-04, F-02), B-05 (C-07, D-01, D-02, D-05), B-06 (D-02), B-07 and B-08 (F-02)
- Registry changes made in this phase: none
