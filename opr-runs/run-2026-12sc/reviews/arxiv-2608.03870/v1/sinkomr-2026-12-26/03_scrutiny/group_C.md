# Group C: Normal state and fermiology

### C-01: Bulk full metal

**Check.** All fv maps show a single branch at 0.25 for n below about −3.5×10^12 cm^-2, as a fourfold-degenerate simply connected Fermi surface requires (Luttinger sum: 4 fv = 1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** fv sits at 0.25 at high density in every FFT map.

### C-02: Gate-tracking boundaries

**Check.** ED Fig. 1b plots Rxx against the two gate voltages and the marked features run close to constant V1 or V2; the behaviour is well documented for thick rhombohedral stacks [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** ED Fig. 1b shows features parallel to each gate axis.

### C-03: Fringe rotation in Region II

**Check.** The rotation is visible in the Fig. 2a data; panels 2b-e are drawings, and no map in gate-voltage coordinates at field is shown, which would be the direct display.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The 2 T map shows tilted fringes in Region II.

### C-04: SC2 and SC3 are single-surface

**Check.** SC2 (D<0) and SC3 (D>0) lie outside the Region III wedge in Figs. 1d and 2a; SC2 extends to near the wedge boundary. The vertical charge distribution itself is inferred from the electrostatic model, not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Their positions fall outside the gate-tracking wedge, SC2 at D<0 and SC3 at D>0.

### C-05: Parent phases of SC2 and SC3

**Check.** At D = −0.085 V/nm the single branch splits near n ≈ −2.9, next to SC2 (n ≈ −2.8 from Fig. 1c); at D = +0.4 V/nm a low-frequency branch starts at −4.0, next to SC3. The fields used for the FFT are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The fv maps change character close to the densities of SC2 and SC3.

### C-06: SC1 parent: electron-hole semimetal

**Claim (verbatim).** "the doping dependence of the Shubnikov–de Haas oscillations favors an electron-hole semimetal interpretation with reduced spin/flavor degeneracy for the parent state of SC1" (Same section; Fig. 2g)

**Internal evidence.** Fig. 2g near n = −1.15 shows branches at fv ≈ 0.7 and ≈ 0.1-0.25; a difference near 0.5 would fit a two-fold degenerate electron-hole pair. The paper states no frequencies, sum rule or uncertainty, and does not show what the layer antiferromagnet would predict.

**Literature.** A similar semimetallic parent is reported in thicker stacks [C-007].

**Alternatives.** A layer antiferromagnet, which the paper itself keeps as "a nearby alternative".

**Standard practice.** Quoted frequencies with the Luttinger sum check, as in [C-001] (P-10). (P-10)

**Strongest reading.** The data are compatible with a reduced-degeneracy semimetal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g
- **Would settle it:** A table of FFT frequencies at SC1 with the sum rule evaluated for each candidate.
- **Summary:** The frequencies are not extracted or compared with the two candidates quantitatively.

### C-07: No large anomalous Hall response

**Claim (verbatim).** "the absence of a large anomalous Hall response disfavors a purely valley-polarized parent" (Sect. "Suppression of spin-triplet superconductivity")

**Internal evidence.** Neither the main figures nor the Extended Data contain Rxy, a field-sweep or a hysteresis loop. The methods say transverse resistance was measured.

**Literature.** No citation supports the statement for this device.

**Alternatives.** A valley-polarized parent with small or compensated Hall response, or unmeasured hysteresis.

**Standard practice.** Antisymmetrized Rxy(B) with sweep directions at the SC1 and SC2 parent states, as in [C-002] (P-7). (P-7)

**Strongest reading.** Nothing about valley polarization is established by shown data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: no Rxy data in any figure
- **Would settle it:** Rxy(B) hysteresis sweeps above Tc at the parent states of SC1 and SC2.
- **Summary:** No Hall-resistance data are shown anywhere in the paper.

### C-08: Spin-polarized two-valley parent

**Claim (verbatim).** "this suggests a parent with spin polarization and two-valley participation" (Same section)

**Internal evidence.** A half-metallic frequency fixes a two-fold degeneracy only; which quantum number is lifted rests on the unshown Hall data (C-07). No in-plane field or spin-sensitive measurement is reported. SC2 sits at a full-metal to PIP boundary (C-05), with fv near 0.3 at its density, not inside a half metal.

**Literature.** Spin-polarized parents have been inferred elsewhere from in-plane field response [C-001, C-010]. Ref. [16]'s bare-R5G pocket at a nearby (n, D) has an annular half-metal parent without anomalous Hall effect [C-001]; the paper does not use this, and it is another device.

**Alternatives.** Valley-polarized and spin-degenerate, spin-valley locked, or unpolarized parents.

**Standard practice.** In-plane field dependence of the phase boundaries and Hall hysteresis (P-7). (P-7, P-10)

**Strongest reading.** The parent of SC1 has reduced degeneracy in some flavor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g,h
- **Would settle it:** Parent-state phase boundaries under in-plane field, plus Hall sweeps.
- **Summary:** Oscillation frequencies give degeneracy, not which of spin or valley is polarized; the Hall evidence is not shown.

### C-09: Layer polarization and Fermi surfaces identified

**Claim (verbatim).** "Gate-tracking features, quantum oscillations, and self-consistent band-structure calculations identify the layer polarization and Fermi-surface character of the relevant carriers." (Abstract)

**Internal evidence.** Gate tracking and fv establish where surface pockets exist and their degeneracy. For SC1 both surfaces are occupied (Fig. 3g), two parent states are left open (Fig. 3i,j), and no measurement says which pocket carries the pairing. Layer polarization is calculated, not measured; the calculations use two flavors, two candidate states and literature parameters.

**Literature.** The wedge-shaped regime structure agrees with earlier work [C-007].

**Alternatives.** Another pocket, both pockets together, or a different parent.

**Standard practice.** A sensitivity check of the calculated layer weights, and a measurement that separates the surfaces such as layer-resolved capacitance (optional). (P-10, P-12)

**Strongest reading.** Single- or dual-surface character of each pocket's neighbourhood is identified; the pairing carriers of SC1 are not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sect. on normal state; Fig. 3f-j
- **Would settle it:** A measurement or robust calculation that fixes the active pocket of SC1.
- **Summary:** Regimes are identified; which pocket of the dual-surface SC1 parent pairs is not.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-06, C-08, C-09
- Registry changes made in this phase: none
