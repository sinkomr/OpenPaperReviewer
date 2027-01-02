# Group A: device and origin of the switching

### A-01: twist angle

**Check.** ns = 11.5e12 cm^-2 = 1.15e17 m^-2 and θ² ≈ ns √3 a²/8 with a = 0.246 nm give θ = 0.0389 rad = 2.23°, as quoted. Four areas give 2.226-2.230° (Table S1); no uncertainty is stated, so the third decimal is not established, but the claim is the two-decimal value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The arithmetic reproduces; no uncertainty is given for the fan analysis.

### A-02: SHG from the top hBN only

**Check.** Fig. 1b shows one 532 nm peak for the "top" trace and none for the "bottom" one. How each layer was addressed inside the stack, and the power and polarization dependence, are not given (P-13). The observation supports a non-centrosymmetric response at the top-hBN position, which is what the sentence claims.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A clear second-harmonic peak appears for one position only.

### A-03: step in the neutrality line at constant top-gate voltage

**Claim (verbatim).** "a shift corresponding to a constant 𝑉𝑡 = −5.7 V , instead of D … is observed" (p. 3)

**Internal evidence.** Fig. 1d shows a step in the neutrality line near Vt = -5.7 V and Fig. 1c near +5.7 V for the opposite scan; Fig. S4 shows the same in (n, D) coordinates. Fig. 2a shows an abrupt jump on the forward sweep at Vt = 5.68-5.69 V (read from the plot's vector coordinates).

**Literature.** Abrupt switching seen through an adjacent graphene layer is reported for parallel-stacked bilayer BN [C-001].

**Alternatives.** A gate-leakage or breakdown event would not be expected to reverse symmetrically with scan direction.

**Standard practice.** One device; the sweep protocol and temperature of the maps are not stated (P-7).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c, d; Fig. S4; Fig. 2a
- **Summary:** The step is visible in both scan directions at a fixed top-gate voltage.

### A-04: switching unchanged in a magnetic field

**Claim (verbatim).** "the ferroelectric switching remains unchanged under magnetic fields, as shown in Supporting Information Fig. S5" (p. 3)

**Internal evidence.** Fig. S5 shows Rxx and Rxy maps against n and D at a single field, 2 T, and one scan direction. It shows no forward-backward pair, no step position and no zero-field comparison in the same coordinates.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Dual-scan maps at several fields, or hysteresis traces against B (P-3).

**Strongest reading.** Quantum oscillations are resolved at 2 T; nothing is shown about the switching.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5
- **Would settle it:** Forward and backward top-gate traces at B = 0 and several fields.
- **Summary:** The cited figure contains no measurement of the switching against field.

### A-05: hysteresis follows the top gate

**Claim (verbatim).** "pronounced hysteresis is observed only in the top gate (Fig. 1f), while absent in the bottom gate (Fig. 1g). This rules out the possibility that the ferroelectricity originates from the bottom hBN or from the TDBG itself." (p. 3)

**Internal evidence.** Fig. 1f shows neutrality peaks at about -1.0 V (forward) and -1.35 V (backward); Fig. 1g traces overlap. The step in Fig. 1c, d at fixed Vt points the same way.

**Literature.** Not needed.

**Alternatives.** An interface of the top hBN (with the TDBG or the top electrode) would also follow the top gate; this bears on A-07, not on the exclusions claimed here.

**Standard practice.** The sweep ranges and history of the two traces are not stated (P-10).

**Strongest reading.** The switching is tied to the top-gate side of the stack.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, d, f, g
- **Summary:** Two kinds of data place the switching on the top-gate side.

### A-06: sweep rate excludes charge trapping

**Claim (verbatim).** "the hysteresis window remains unchanged when we vary the top-gate sweeping rate (Fig. 1f), which effectively excludes extrinsic mechanism such as charge trapping or surface dipole effects" (p. 3)

**Internal evidence.** Only two rates, 30 and 15 mV/s, a factor of two (Fig. 1f).

**Literature.** The cited graphene study found hysteresis changing with sweep rate and then saturating, because trapping had a time scale longer than a few seconds [C-006]. A trap whose time constant is far shorter or far longer than the sweep gives no visible change over a factor of two.

**Alternatives.** Rate alone does not exclude traps. The paper does not use a stronger argument that its own data offer (calculation): in Fig. 1f the forward sweep (from negative Vt) has its neutrality point at the higher Vt. That is the sense expected for a switchable dipole in the gate dielectric, and opposite to the sense of simple injection of carriers from the channel into traps, which moves the neutrality point along the direction of the preceding gate bias. The assumption is that traps exchange charge with the graphene and not with the top electrode; if they exchange with the electrode the sense argument fails. The abrupt jump (A-03) also argues against slow trapping.

**Standard practice.** Several decades of sweep rate, and a sweep-range series showing an onset voltage (P-10).

**Strongest reading.** No rate dependence is seen between 15 and 30 mV/s.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; C-006
- **Would settle it:** Hysteresis width over at least three decades of sweep rate and against sweep range.
- **Summary:** A factor of two in rate cannot exclude trapping, though sweep sense and abrupt jumps count against it.

### A-07: rhombohedral stacking in the top hBN

**Claim (verbatim).** "The ferroelectricity is attributed to the presence of rhombohedral stacking in the top hBN, confirmed by both electrical transport and optical second harmonic generation (SHG) measurements." (Abstract)

**Internal evidence.** Transport places the switching on the top-gate side (A-03, A-05). SHG shows broken inversion there (A-02). The paper itself states (p. 3) that odd-layer AA' hBN also gives SHG with no out-of-plane polarization, so SHG does not select rhombohedral stacking. No stacking-sensitive measurement, layer number or thickness of the top hBN is given. Calculation: Fig. S7d gives ΔVt0 = 0.22 V and P2D = 3 pC/m (Fig. 1f suggests about 0.35 V, B-02).

**Literature.** One parallel-stacked bilayer BN interface gives P2D = 2.25 ± 0.37 pC/m [C-001]; in rhombohedral stacks polarization accumulates with the number of interfaces [C-008, measured on stacks of BN and other layers, read as preprint]. A shift of about one interface's value therefore indicates one net polar interface (or a thin or partly switching domain), not a thick rhombohedral layer. Inference: this assumes the cumulative scaling applies to this top hBN and that the whole device area switches.

**Alternatives.** A single stacking fault or AB-stacked interface inside the top hBN; a polar interface between top hBN and TDBG; the defect-related mechanisms that the paper itself cites (p. 3). Nothing measured separates these.

**Standard practice.** Stacking identification by polarization- and thickness-resolved SHG, surface potential mapping, electron microscopy or a second device (P-13, P-7).

**Strongest reading.** A switchable polarization of about one interface's size is tied to the top-gate side, consistent with a sliding-ferroelectric interface in or next to the top hBN.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, f; Fig. S7d; p. 3; C-001; C-008
- **Would settle it:** Cross-sectional or stacking-resolved imaging of the top hBN, or KPFM and polarization-resolved SHG on the flake used.
- **Summary:** An interfacial polar defect on the top side is supported; the specific rhombohedral assignment is not confirmed by SHG or transport.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-07
- Registry changes made in this phase: none
