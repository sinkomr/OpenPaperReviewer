# Group B: Calculation and effective geometry

### B-01: The 8-12 meV offset is consistent with excitonic corrections

**Check.** The offset is a free, sample-dependent, field-independent shift (8.9, 9.3, 11.2 meV for A, B, C, p. 6), so the GS agreement in Figs. 4a and 6 holds by construction; the claim concerns only the size of the offset. [13] (C-001) reports CI excitons for nanohole-filled (In)GaSb QDs with AFM-based geometry. In its Fig. 4b the difference between the carrier-interaction-free e-h energy and the CI exciton energy is about 12.1 meV at a QD height of 15 nm and 10.4 meV at 17 nm (re-read in Phase 7 from a 400 dpi crop, ±1 meV; In0.094). The paper's offsets (8.9-11.2 meV) lie 0-3 meV below those values, for a larger effective dot, so the sizes are consistent. The excitonic correction for the paper's own geometry was not computed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; paper: p. 6 (offsets)
- **Summary:** The 8.9-11.2 meV offsets are the size of the CI exciton correction in [13] (about 10-12 meV, read from its Fig. 4b); the offset itself is a free parameter.

### B-02: GS and ES energies constrain an effective geometry

**Claim (verbatim).** "The ground- and excited-state energies constrain an effective confinement geometry" (Abstract; Sec. III B, p. 5)

**Internal evidence.** Fig. 4a,b give the GS energy and ES-GS separation against width for heights of 15-35 nm, with "Target" bands for Sample C. Read from the plot (±0.5 meV): GS band 849-853 meV, ES-GS band 31-37 meV. From the slopes in the figure (dE_GS/dw about -1.1 to -1.6 meV/nm, dE_GS/dh about -0.8 meV/nm, d(ES-GS)/dw for the |lz| = 1 family about -0.9 meV/nm and nearly independent of height), the two bands together allow roughly 34 ± 3 nm in width and 31 ± 4 nm in height, with the two anti-correlated (a wider dot needs a taller one to keep the GS). This is my rough estimate from the figure; the paper gives no range. The height range needs both the |lz| = 1 and lz = 0 branches in the ES-GS band; with the GS band and |lz| = 1 alone it is wider (about -2 nm of height per +1 nm of width). Two observables fix two parameters here, and the GS target depends on the free offset (a ±2 meV change moves the height by about ±2 nm). So the data constrain a family of effective geometries around 34 x 31 nm, not a single one. The claim says "constrain", not "determine".

**Literature.** The approach follows [14] (C-002), which also uses nextnano++ with an inverted cone; that source equates the 12 nm AFM nanohole depth with the dot height.

**Alternatives.** The width and height are effective fitting parameters that absorb every other model error (band offsets and deformation potentials from the database, interface grading, facet shape, In distribution). The constraint is on the combination, not on the structure.

**Standard practice.** Fitted parameters with a range (P-3, P-4, P-26): not given here. A constraint by more observables than parameters: the field dependence in Fig. 6 could do this, but it is used as a test, not in the fit.

**Strongest reading.** The Sample C GS energy and ES-GS splitting select a region of the (width, height) plane around 34 x 31 nm (about ±3 nm, anti-correlated) within which the model reproduces both.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b; C-002
- **Summary:** The Fig. 4 target bands select a family of effective geometries around 34 x 31 nm; the claim as worded ("constrain an effective confinement geometry") holds, with no range stated.

### B-03: 34 nm x 31 nm is close to the centre of both ranges

**Claim (verbatim).** "a width of 34 nm and a height of 31 nm bring both quantities close to the center of their experimental ranges (Fig. 4(a,b))" (Sec. III B, p. 5)

**Internal evidence.** Two checks. (1) The GS target band in Fig. 4a (849-853 meV, centre 851) does not match the text for Sample C: its GS is 838 meV (p. 3) and the shift is 8-12 meV (p. 3), which gives 846-850 meV. The plotted band equals 841 + (8 to 12), the Sample B GS energy, or 838 + (11 to 15). The calculated unshifted GS for 34 x 31 nm is 838.5 + 11.2 = 849.7 meV (Fig. 6f and p. 6). Against the plotted band that value sits in its lower quarter, 1.4 meV below the centre; against 846-850 it sits at the upper edge. Neither is "close to the center". (2) For the ES-GS band (31-37 meV, centre 34), the 34 x 31 nm lines (read at 600 dpi: |lz| = 1 about 31 and 34 meV, lz = 0 about 34 meV) fall inside it, the lowest at its edge. The experimental ES-GS value for Sample C is "approximately 36 meV", the upper part of that band.

**Literature.** None needed (a matter of logic and reading the figure).

**Alternatives.** None applicable; this is about wording and labelling.

**Standard practice.** Target bands defined in the text, with their basis (P-15, P-20); here the band for the GS is not reproduced by the stated numbers.

**Strongest reading.** 34 x 31 nm places both quantities inside their target bands, the GS near an edge of one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; paper: Sec. II p. 3; paper: Fig. 6f
- **Would settle it:** a stated definition of both target bands and the range of (width, height) that satisfies them.
- **Summary:** Both quantities lie inside the Fig. 4 bands but the GS is not near the centre, and the plotted GS band (849-853 meV) does not follow from the text (838 + 8 to 12 = 846-850 meV).

### B-04: Effective dimensions capture structural details

**Claim (verbatim).** "Although the inverted-conical geometry adopted here does not explicitly include these structural details, its effective dimensions can still capture their combined influence on the electronic confinement." (Sec. IV, p. 6)

**Internal evidence.** The fitted size (34 x 31 nm) differs from the AFM nanohole (50 nm wide, 12 nm deep; [14], C-002): 0.68 times the width and 2.6 times the height. Calculation: cone volume = pi r^2 h / 3 = pi x 17^2 x 31 / 3 = 9.4e3 nm^3 for the fit against pi x 25^2 x 12 / 3 = 7.9e3 nm^3 for the AFM hole, a ratio of 1.19, so the effective dot holds about the same amount of material in a different shape. That is a plausibility point for the claim, not a test. No calculation is shown with graded or Al-enriched interfaces, a facet change, or a different band offset, so the statement that an effective cone "can capture" such details is argued, not shown, and the three samples are all reproduced with one geometry only for the electron-dominated quantities tested.

**Literature.** The paper attributes steeper facets, Al-rich sidewalls and interface smoothing to [27, 28, 10, 29] (not opened here) and [13]. [13] (C-001) reproduces the emission shifts with AFM-based geometry of 15-17 nm height and an interface diffusion width, not with an effective 31 nm cone. [14] (C-002) states that the nanohole depth "directly determines the physical height" of the dots, and its best-matching cone is 12 nm deep and 24 nm wide (C-002).

**Alternatives.** Compensation by database parameters; interface grading with the same dot size; a different lateral or vertical aspect ratio. None is excluded.

**Standard practice.** A model with the independent structural data (AFM, TEM), a test of the interface-grading alternative, and a stated sensitivity of conclusions to the geometry (P-26, P-28). The paper states the limitation (it says the dimensions "differ appreciably") and hedges the spill-out result (Sec. IV, p. 8).

**Strongest reading.** One effective cone reproduces the GS energies and the electron-shell energies of all three samples; whether it also describes the hole confinement, on which Sec. IV rests, is not tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III B p. 5, Sec. IV p. 6; C-002; C-001
- **Would settle it:** the same calculation with a cone matched to the AFM geometry plus an interface-grading parameter, to see which of the spectral and hole results move.
- **Summary:** The effective cone fits the electron-shell data; the claim that it also captures structural details of the confinement is argued from literature, with no test, and the 2.6 times larger height than the AFM depth is not explained.

### B-05: Lattice mismatch and strain values

**Check.** Recomputed with the lattice parameters of [13] Table I (C-001): GaSb 6.08174 Å, AlSb 6.1277 Å, InSb 6.46896 Å. Mismatch of Al0.32Ga0.68Sb to GaSb: 0.32 x (6.1277 - 6.08174) / 6.08174 = 0.32 x 0.756 % = 0.242 %, against 0.24 % stated. For In0.12Ga0.88Sb the dot lattice parameter is 6.08174 x (1 + 0.12 x 6.367 %) = 6.1282 Å and the matrix 6.09646 Å, so (6.09646 - 6.1282) / 6.1282 = -0.518 %, against -0.52 % stated. InAs/GaAs: (5.6533 - 6.0583) / 6.0583 = -6.7 % with recalled room-temperature values, against -6.7 %. The average hydrostatic strain of -1.0 % at 12 % In is in the range of the pseudomorphic-film value (about -0.8 %) and the isotropic-inclusion estimate (about -1.0 %), both from recalled elastic constants (approximate); the strain maps in Fig. 3 are model output, not data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The mismatches 0.24 % and -0.52 % follow from the [13] lattice parameters; the strain values are model output of the right size.

### B-06: Width and height dependence of the p-like and lz = 0 states

**Check.** In Fig. 4b the dashed |lz| = 1 lines for all heights fall on nearly one curve (in two groups, about 34-38 meV at 30 nm and about 21-23 meV at 50 nm width), and the solid lz = 0 lines separate strongly with height (e.g. 20 nm: about 48 to 39 meV across 30-50 nm width; 35 nm: about 30 to 26 meV across 35-50 nm, where that curve starts). Fig. 4a shows the GS decreasing with width and height. The statement matches.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4b shows the |lz| = 1 splitting set by width and the lz = 0 state by height.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-04
- Registry changes made in this phase: none
