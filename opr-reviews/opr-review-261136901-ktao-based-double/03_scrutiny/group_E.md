# Group E: Few-electron loading, Device D2

Passages re-read: pp. 6–8; Fig. 4 (page at 250 dpi; panels c and d from the embedded images at full resolution).

Reviewer's readings from Fig. 4d (open circles and solid lines). QDR lines at VSG ≈ 3 mV lie at VBG ≈ 38.6, 39.4 and 40.4 V (spacing ≈ 0.8–1.0 V); the lowest runs from (3 mV, 38.62 V) to (14 mV, 38.25 V), slope ≈ −0.034 V/mV. QDL line 1 runs from about (6.3 mV, 40.25 V) to (11.9 mV, 36.75 V), slope ≈ −0.63 V/mV; line 2 from about (10 mV, 39.8 V) to (17 mV, 36.2 V), slope ≈ −0.51 V/mV. At VBG = 38 V, QDL lines 1 and 2 cross at VSG ≈ 9.9 and 13.5 mV (spacing ≈ 3.6 mV). Data extend to VSG ≈ 3 mV and VBG = 36 V.

### E-01: slopes of the two families

**Check.** The reviewer's readings (≈ −0.034 V/mV; ≈ −0.51 to −0.63 V/mV) agree with the stated values (−0.036; −0.50 to −0.65). How the open circles were picked from Fig. 4c and how the fits were weighted is not stated, and no uncertainties are given (P-2, P-14, P-20).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: side gate acts strongly on QDL; back gate couples more strongly to QDR

**Claim (verbatim).** "The in-plane side gate acts strongly on the adjacent QDL , whereas the back gate acts weakly on both dots and couples more strongly to QDR ." (p. 7)

**Internal evidence.** The slopes give only ratios: |dVBG/dVSG| = αSG/αBG ≈ 36 for one family and ≈ 500–650 for the other (Fig. 4d). A ~15-fold difference in this ratio can come from a stronger side-gate coupling to one island, a stronger back-gate coupling to the other, or both; absolute lever arms (from bias spectroscopy) would be needed to say which, and none is reported for D2. Assigning the steep family to the island nearer the side gate is the natural reading of Fig. 4b. "Larger QDR" (p. 7) is not measured.

**Literature.** Absolute lever arms come from Coulomb diamonds or bias triangles [C-009].

**Alternatives.** As for D-02: an unintended island, parallel rather than series islands. The paper itself suggests partial screening of QDL by the side gate as an alternative reason for the asymmetry.

**Standard practice.** Lever arms of each gate on each dot from finite-bias data (P-25, P-26).

**Strongest reading.** Two charge islands whose ratio of side-gate to back-gate coupling differs by ~15×; the steep family plausibly belongs to the island next to the side gate.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, d; p. 7; C-009
- **Would settle it:** bias spectroscopy giving the absolute side-gate and back-gate lever arms of each family.

### E-03: (0,0) assignment and loading one electron at a time from empty

**Claim (verbatim).** "No transitions appear below the lowest horizontal line or to the left of the leftmost vertical line, so we assign the lower-left region to (NL , NR ) = (0, 0); the two dots are therefore filled with one electron at a time starting from empty." (p. 7)

**Internal evidence.** The only evidence is the absence of further line features in the lower-left of Fig. 4c within the measured window. Below the lowest QDR line (38.6 V) the window extends to 36 V, about 2.6–3 QDR periods. To the left of the leftmost QDL line it extends to VSG ≈ 3 mV: about two QDL periods at VBG = 38 V, and about one period at VBG = 40 V. The signal in Fig. 4c grows strongly towards the upper right (saturated above ~41 V) and the lowest lines are the faintest, the pattern expected if tunnel couplings, and hence line visibility, fall with decreasing gate voltage. The paper itself notes (p. 2) that in sketched STO "the island cannot be emptied while transport through it is still measurable"; it gives no measurement showing that this limitation is absent here. There is no charge sensor, no bias spectroscopy of the first transitions (addition energies), no magnetospectroscopy, and no wider gate range showing the lower-left region remains featureless as tunnel rates are increased (e.g. at larger bias). The data were taken at 12 T, without stated reason.

**Literature.** Hanson et al. note that the smallest resolvable currents (~10 fA) set a lower bound on tunnel rates for transport, and that charge sensing determines "the absolute number of electrons in single … and coupled quantum dots … even when the tunnel coupling is so small that no current through the dot is detected" [C-010]. van der Wiel et al. note that the line edges of a double-dot stability diagram are "visible due to off-resonance current" by cotunneling, which is "suppressed by increasing the tunnel barriers" [C-009]; in D2 the full-length lines of both families are seen, so their disappearance toward low gate voltage may reflect suppressed cotunneling. The ZnO double dots the paper cites as comparison were characterized with charge sensing (ref. [48], per its title; record only [C-012]).

**Alternatives.** (i) The dots still hold electrons but their transitions are no longer visible in transport because the barriers have become opaque; (ii) the visible lines belong to islands other than the intended dots (E-02, D-02); (iii) for NL, the window left of the leftmost QDL line is one to two periods wide, so a missing line could be a fluctuation in visibility. Nothing in the paper excludes (i).

Strongest reply available to the authors: in each "empty" strip the other family's lines remain visible (QDR lines to VSG ≈ 3 mV; QDL lines down to 36 V), so transport is not lost everywhere. That shows the device still conducts, but not that the dot whose lines stopped has emptied: an island whose own barrier closes stops showing transitions while the other island's lines continue.

**Standard practice.** For an absolute electron count, a charge sensor or another independent count (P-16, P-8), plus addition energies of the first electrons (P-26).

**Strongest reading.** Fig. 4 shows the lowest-gate-voltage transitions of two islands that are visible in transport within the measured window. Whether these are the first electrons is not established.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, d; p. 7; p. 2; C-010; C-009
- **Would settle it:** a charge sensor (e.g. a sketched SET or QPC next to the dots) showing no further charge transitions in the lower-left region.

### E-04: occupancies (1,1), (2,0), (0,2)

**Claim (verbatim).** "Gating is able to tune through electron occupancies (NL ,NR ) that include (1,1), (2,0), and (0,2) in a second double quantum dot device" (Abstract)

**Internal evidence.** The labels in Fig. 4d count lines from the region assigned (0,0). The cells labelled (1,1), (2,0) and (0,2) lie inside the measured window and are bounded by fitted lines. The absolute labels hold only if E-03 holds; relative occupancies (one and two electrons added to each island beyond the lowest visible state) are shown. Interdot transitions, which in a series double dot separate (2,0) from (1,1) and (1,1) from (0,2) along detuning, are not resolved (p. 8).

**Literature.** [C-009] for the labelling of stability diagrams; [C-010] for absolute counting.

**Alternatives.** As for E-03.

**Standard practice.** As for E-03.

**Strongest reading.** Gating moves D2 through charge states differing by one or two electrons on each island relative to the lowest visible state.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 4d; Abstract
- **Would settle it:** the charge-sensing count of E-03.

### E-05: weak interdot coupling explains parallelograms instead of a honeycomb

**Claim (verbatim).** "Device D2 remains in the weakly coupled limit, where the two dots behave almost independently. The weak coupling also explains why the stability diagram of Device D2 consists of parallelogram-shaped cells rather than a resolved honeycomb." (p. 8)

**Internal evidence.** No line shift at crossings is visible in Fig. 4d at the resolution of the data, which bounds the interdot capacitance from above; it is not quantified. The interdot tunnel coupling is not addressed.

**Literature.** In a weakly coupled series double dot, conductance is expected only near triple points [C-009]; full-length lines of both families (Fig. 4c) need cotunneling through the other dot, i.e. not-weak dot–lead coupling, or a parallel geometry. The paper does not discuss this.

**Alternatives.** Parallel islands, or one island coupled only capacitively, would give the same parallelogram pattern.

**Strongest reading.** The interdot capacitive coupling is below the resolution of the map; that the two islands form a weakly coupled series double dot is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, d; p. 8; C-009
- **Would settle it:** a high-resolution map around one crossing, at finite bias, resolving or bounding the triple-point splitting.

### E-06: gate voltages alone set occupation and configuration

**Claim (verbatim).** "Together, the two double-dot devices show that gate voltages alone set both the occupation and the configuration of the dots" (pp. 7–8)

**Internal evidence.** Combines D1 (configuration, D-04) and D2 (occupation from empty, E-03). Gate voltages do change relative occupation (Fig. 4) and the apparent configuration (Fig. 3); absolute occupation from empty is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03, D-04
- **Basis:** paper: Figs. 3, 4
- **Would settle it:** as for E-03 and D-04.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03 (E-04, E-06, F-01, F-02, F-06), E-04 (F-04)
- Registry changes made in this phase: none (E-04 verdict revised in Phase 7 from Unsupported to Partially Supported; see 07_verification.md)
