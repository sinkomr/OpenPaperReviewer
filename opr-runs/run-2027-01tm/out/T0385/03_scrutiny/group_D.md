# Phase 3: Group D

### D-01: 3 µm shorter than λ

**Check.** Ref. 30 [C-001] reports λ ≈ 4.7 µm for this material (estimates 3 to 6 µm), obtained on other devices; it also had 3 µm devices that needed gate training to reach quantization. The sentence is a fair report of the typical value, not a measurement of λ in this device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** The cited value exceeds 3 µm.

### D-02: Value h/2e2 at around zero current

**Claim (verbatim).** "Strikingly, a robust resistance value emerges at h/2e2 at around zero current" (p. 13)

**Internal evidence.** Fig. 5b and inset: the down-sweep dV/dI has a maximum of ≈ 1.0 × h/2e2 (12.9 kΩ) at I ≈ -0.2 µA and is ≈ 0.8 at I = 0, falling below 0.5 by about +0.25 µA. The inset also shows a shoulder at ≈ 0.8 to 0.9 from about -0.65 to -0.4 µA, so the top is broad, but there is no flat region at h/2e2. A smoothed slope of the black trace of Fig. 5a, digitized at 500 dpi, peaks at ≈ 0.85 (±0.05), a little below Fig. 5b; the differentiation method is not given (P-6). The six-probe geometry does allow h/2e2 for this current and voltage pairing.

**Literature.** Ref. 30 [C-001] shows broad gate plateaus, several lengths and nonlocal data, in transistor mode. Mueller et al. [C-005] find gap plateaus both above and below the helical value in InAs/GaSb devices.

**Alternatives.** A peak whose height happens to be near h/2e2: peak heights in the large device run from 34 to 228 kΩ as VBG changes (Fig. 2c), and this trace is one VBG (0 V). The up-sweep of the same device reaches ≥ 1.3. Bulk shunting of a longer backscattering path can give any value.

**Standard practice.** Quantization is normally shown as a plateau in gate voltage, reproduced across cycles or lengths (P-11, P-10).

**Strongest reading.** In one down-sweep the differential resistance peaks near h/2e2, within roughly 0.85 to 1.0 of it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a,b; C-001; C-005
- **Would settle it:** Repeated sweeps over a range of VBG showing whether the maximum saturates at h/2e2.
- **Summary:** A single peak touches h/2e2; 'robust' and a value at zero current are not shown.

### D-03: Direct evidence of helical edge transport

**Claim (verbatim).** "providing direct evidence of dissipationless quantized transport via topological helical edge states." (p. 13)

**Internal evidence.** The evidence is the peak of D-02. No nonlocal, length, magnetic-field or temperature measurement is shown in memristor mode.

**Literature.** The same material, with devices of the same width and contact separations, showed length-independent and nonlocal quantization in ref. 30 [C-001] (read as preprint). This is good outside support that edge channels exist here. Nonlocal transport is the standard direct test (Roth et al. [C-014]). A resistance of h/2e2 in a four-probe helical geometry is not zero voltage drop: dissipation occurs where the channels equilibrate, at probes.

**Alternatives.** Coincidental value of a bulk-plus-edge parallel resistance; trivial edge conduction (reported in InAs/GaSb-type systems, recollection); not excluded by this device's data.

**Standard practice.** A nonlocal measurement on the Fig. 5 device in the memristor circuit (P-12), a plateau (P-11).

**Strongest reading.** The high-resistance branch is consistent with helical edge transport, given what ref. 30 showed in this material.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b; C-001; C-014; C-005
- **Would settle it:** Nonlocal resistance h/6e2 on the same device during the same down-sweep.
- **Summary:** Consistent with helical edge transport; one peak is not direct evidence of it.

### D-04: Bulk conduction on the up-sweep

**Claim (verbatim).** "During the up-sweep at zero current, the transport is dominated by incoherent bulk conductivity, resulting in a significantly lower differential resistance." (p. 13)

**Internal evidence.** Fig. 5b: up-sweep ≈ 0.05 to 0.1 × h/2e2 (about 1 kΩ) at zero current. Two helical edges alone, even perfectly ballistic, cannot give a four-probe value this far below h/2e2 in this geometry, so another conducting path is required.

**Literature.** Consistent with gate-voltage behaviour outside the gap in ref. 30 [C-001].

**Alternatives.** Trivial edge or interface conduction instead of bulk bands; either is a non-helical parallel path and does not change the memory contrast.

**Standard practice.** No further test is needed for the claim as a statement of the dominant path.

**Strongest reading.** Transport on the up-sweep at zero current is dominated by a non-helical, highly conducting path, most naturally the bulk.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Summary:** A resistance about ten times below the edge value requires bulk conduction.

### D-05: 1.3 h/2e2 and its cause

**Claim (verbatim).** "… reaches approximately 1.3 h/2e2, exceeding a quantized value because of the reduction in phase coherence length[33,39]." (p. 13)

**Internal evidence.** The up-sweep points reach the top edge of the Fig. 5b axis (≈ 1.35) near -7 µA, so the maximum may be larger than 1.3 and cut off; Fig. 5a gives local slopes of the same order. No λ is determined.

**Literature.** Lunczer et al. [C-006] (HgTe) and Meyer et al. [C-008] (gate training changes scattering time in TQWs) make history-dependent backscattering plausible; neither measures this device.

**Alternatives.** Added series contribution from a different bulk state, or a changed current distribution at large bias, where the probe potentials and the gate voltage change with current. Not excluded.

**Standard practice.** The full range of the data should be plotted (P-9); a mechanism needs more than one length (P-5).

**Strongest reading.** The up-sweep maximum in the gap is at least 1.3 h/2e2, and shorter λ is a plausible reason.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,b; C-006; C-008
- **Would settle it:** Plot the full range; measure two separations.
- **Summary:** The value is a lower bound as plotted and the cause is not tested.

### D-06: Persistence at elevated temperature

**Claim (verbatim).** "… quantized edge transport up to 60 K[30], indicating that the coherence underlying the memristive functionality can persist at elevated temperatures." (p. 13)

**Internal evidence.** No memristor data above 4.2 K are shown.

**Literature.** Ref. 30 [C-001] reports quantization to 60 K in 1 and 2 µm devices but to 40 K in the 3 µm device, the length used here, and says hysteresis shifted the gap out of reach of the up-sweep at 50 and 60 K for that device. It used gate training at each temperature.

**Alternatives.** At higher temperature the trapped-charge hysteresis and bulk leakage may remove the contrast or misalign the gap with zero bias.

**Standard practice.** Temperature-dependent memristor sweeps.

**Strongest reading.** The material has shown edge quantization at raised temperature in transistor mode, so this is worth testing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Memristor loops and dV/dI at 20, 40 and 60 K.
- **Summary:** The cited result holds for shorter, gate-trained transistor devices; memristive coherence at temperature is not shown.

### D-07: Switching between edge and bulk states

**Claim (verbatim).** "These results establish that memristive switching between a low-resistance of incoherent bulk states and a high-resistance of the coherent helical edge states can be realized in a single device." (p. 13)

**Internal evidence.** Fig. 5 shows two clearly different zero-current differential resistances for the two sweep directions (≈ 0.8 and ≈ 0.07 × h/2e2), one sweep, one device. The low state is bulk (D-04); the high state is consistent with edge transport (D-03).

**Literature.** See D-03 [C-001].

**Alternatives.** As D-03 for the high state.

**Standard practice.** Repeated switching and a direct edge test (P-7, P-10).

**Strongest reading.** A history-dependent contrast of about ten between a bulk-conducting state and a state with resistance of the helical-edge size.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5; C-001
- **Would settle it:** As D-03, plus repeated cycles.
- **Summary:** The contrast is shown; that the high state is coherent helical transport is consistent but not established.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03, D-04 (D-07, E-03, E-06)
- Registry changes made in this phase: splits or merges, or none: none
