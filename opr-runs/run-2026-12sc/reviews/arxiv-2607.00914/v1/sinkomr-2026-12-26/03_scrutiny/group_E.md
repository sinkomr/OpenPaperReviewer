# Phase 3: Group E, Interpretation, mechanism and simulation

### E-01: V_PV follows the vortex-dissipative state

**Claim (verbatim).** "The observed photovoltage follows the evolution of the vortex-dissipative state" (Abstract)

**Internal evidence.** V_PV(I_b) rises near I_c and falls near the dV/dI maximum at three temperatures (Fig. 4; D-02, D-03). The transport curves show a sharp or broad switch to R_N, not a resolved flux-flow branch; no magnetic-field, vortex-velocity or I–V shape analysis is given.

**Literature.** Vortex motion is the usual source of dissipation in wide films [C-009]. A current-biased superconductor near its transition also gives a near-field photocurrent through plain heating [C-007].

**Alternatives.** Phase-slip lines, self-heating (electrothermal) switching, inhomogeneous normal domains: not tested. At 13.92 K dV/dI reaches about seven times R_N, a steep jump that flux flow alone does not identify.

**Standard practice.** I–V analysis or field dependence to identify the regime (P-14).

**Strongest reading.** The photovoltage follows the evolution of the current-driven resistive (dissipative) state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; paper: Fig. 4c; C-007
- **Would settle it:** V_PV and I–V against a small perpendicular field, which changes vortex entry but not simple heating in a predictable way.
- **Summary:** It follows the resistive transition; that the state is vortex-governed is not shown by the data.

### E-02: attribution to V–AV pair nucleation

**Claim (verbatim).** "and is attributed to enhanced vortex–antivortex pair nucleation at defect sites" (Abstract)

**Internal evidence.** The support is (a) correlation with dV/dI (D-05) and (b) TDGL (E-06). No vortex or antivortex is detected.

**Literature.** A scanning-tunnelling hot spot can create V–AV pairs where current flows around it [C-008]. Of the works cited as agreeing, ref. 32 reports that the NbN photoresponse is bolometric near Tc [C-006]; refs 2, 27, 28, 31 and 33 concern photon detection in narrow strips [C-012]–[C-016].

**Alternatives.** Bolometric [C-007]: the tip raises the local temperature, lowering I_c or raising the local resistance; the signal then peaks where the voltage is most sensitive to temperature, vanishes in the normal state, and is larger where Tc is lower. All observed trends follow. The paper calls its own far-field response bolometric (p.3). Magnitude (calculation, order of magnitude): from Fig. 4, dI_c/dT ≈ (525 − 45 µA)/0.2 K ≈ 2400 µA/K and dV/dI ≈ 2 mV/µA near the transition, so |∂V/∂T| ≈ 5 V/K for the whole strip (20 µm × 1 mm). A small heated patch changes the voltage roughly in proportion to its share of the strip area, f. For a 0.5–1 µm patch f ≈ 1–5×10⁻⁵, so δV = 1 µV needs δT ≈ 1 µV / (f × 5 V/K) ≈ 4–20 mK. The far-field beam shifts Tc by 180 mK. So heating a few per cent as strong suffices. The estimate is good to a factor of several; heating is not excluded on size.

**Standard practice.** A discriminating observable (P-14): field odd/even behaviour, modulation-frequency or power dependence, bias-polarity, or a sub-gap photon energy.

**Strongest reading.** The data are consistent with a local, tip-induced suppression of superconductivity acting on a current-biased strip; V–AV pair nucleation is one possible microscopic route, shown to be possible in a simulation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: p.3; C-006; C-007
- **Would settle it:** A measurement whose outcome differs between vortex nucleation and local heating, e.g. V_PV against small perpendicular field and against THz power (threshold or linear).
- **Summary:** A model shows the mechanism can give the features; no measurement separates it from bolometric response.

### E-03: peaks are defects of reduced superfluid density

**Claim (verbatim).** "we reveal photovoltage peaks within the bulk associated with nanoscopic defects of reduced superfluid density" (Abstract)

**Internal evidence.** Localized peaks exist (C-08). No superfluid-density, gap, Tc or composition measurement is made at any peak. The paper states that one-to-one correlation with electron microscopy is not possible (p.7); Nb-depleted regions elsewhere (F-05) are offered as plausible candidates.

**Literature.** Granular NbN can have a reduced, fluctuating phase stiffness [C-004]; this does not locate defects in this device.

**Alternatives.** Thickness or surface features that change tip–sample coupling, local variations of THz absorption or thermal anchoring, contamination from resist processing, grain-boundary resistance. Topography in Fig. 1d argues only against large height features.

**Standard practice.** Correlative mapping of the same area after marking it (P-7).

**Strongest reading.** Position-specific enhancements of the response exist; defects with weakened superconductivity are a plausible hypothesis for them. The limitation stated on p.7 is not carried into the abstract's wording.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.7; paper: Fig. 2; paper: Fig. 3
- **Would settle it:** EDX or STEM of the very region containing the 12.52 µm peak (with lithographic markers).
- **Summary:** Peaks are shown; no defect or superfluid density is measured at their positions.

### E-04: vortex resistivity

**Check.** An opened study of wide films states that for widths above the coherence and penetration lengths a vortex mechanism is assumed [C-009]. Refs 23–25 were not opened. Phase-slip and thermal routes also exist.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Established for wide films.

### E-05: TDGL reproduces the features

**Claim (verbatim).** "The simulated current-space map (Fig. 4e) reproduces the main features observed in the experimental current-space maps: an increased signal at the edges whose magnitude decreases towards the bulk, and a local photovoltage peak" (p.6)

**Internal evidence.** Fig. 4e shows edge enhancement and a central peak. The defect was placed by hand near the observed position, with a chosen 1 % Tc reduction, so the peak's presence and position are inputs. No downturn is reproduced (the paper states this). No quantitative comparison of amplitude, width or current scale is made.

**Consistency check (calculation).** With the equation on p.9, a uniform state ψ = f·exp(iqx) obeys f² = ε − q², J = (ε − q²)q, ε = 1 − T/Tc = 0.02. The maximum is J_dp = (2/3√3) ε^{3/2} = 0.385 × 0.00283 = 1.09×10⁻³. The axis of Fig. 4e, J_b/J_GL (×10³) = 1.2–1.6, read as J_b = (1.2–1.6)×10⁻³ in the units of p.9, is 1.1–1.5 times this depairing value, where no uniform superconducting state exists. The equilibrium |ψ| would be √0.02 = 0.14, while Fig. 4f has a scale to 0.98. Both may be resolved by other normalisations (J_GL and |ψ| relative to values at T), but the paper does not define them.

**Literature.** Ref. 38, cited for the generalized TDGL method, could not be read [C-011].

**Alternatives.** A thermal-only (local resistance) model would also give a larger response at a low-Tc spot; it was not run.

**Standard practice.** Define units, report a no-defect and no-vortex comparison, vary defect strength (P-15).

**Strongest reading.** A TDGL calculation with a chosen defect produces maps with the same qualitative shape: the listed features are visible in Fig. 4e, the defect is stated as an input (p.6) and the missing downturn is stated (p.7). The unit mismatch calls for definitions, not a change of conclusion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e; paper: p.9
- **Would settle it:** Definitions of J_GL and the |ψ| scale, the input decks, and maps without the defect and with varied hotspot strength.
- **Summary:** Qualitative resemblance with a hand-placed defect; stated current densities and order-parameter scale do not fit the stated equations.

### E-06: experimental width in coherence lengths

**Check.** Fig. 4e spans 0–7.8 µm and p.9 gives that width as 1120 ξ(0), so ξ(0) ≈ 7.0 nm and the 20 µm strip is 20/0.0070 ≈ 2.9×10³ ξ(0). A ratio of 10⁴ would need ξ(0) = 2 nm. The simulated strip is therefore about 2.6 times narrower than the device, not ten times. Read as an order of magnitude, 2.9×10³ is still (barely) nearer 10³ than 10⁴; no other ξ(0) is given.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e; paper: p.9
- **Would settle it:** The value of ξ(0) used.
- **Summary:** The paper's own simulated width in µm implies a ratio near 3×10³.

### E-07: reduced binding energy

**Check.** The simulation shows snapshots and a voltage map; no V–AV energy is evaluated. A free-energy or threshold-current comparison with and without the defect would make this testable.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.7
- **Would settle it:** Computed nucleation threshold with and without the defect.
- **Summary:** No binding energy is computed or measured.

### E-08: sensitivity to vortex regimes

**Check.** The V_PV maximum lies near the dV/dI maximum at two temperatures (D-03). That this point is a flux-flow instability, with quasi-phase-slip lines beyond it, is inferred from literature, not measured here. A response that dies in the normal state and peaks where dV/dI is large is also what heating gives. Established: V_PV is sensitive to the approach to the resistive switch.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; paper: Fig. 4c
- **Would settle it:** Identification of the instability from I–V analysis, e.g. a Larkin–Ovchinnikov fit or time-resolved transport.
- **Summary:** The maximum sits near the resistive switch; a flux-flow instability and a change of vortex regime are not established.

## Group E summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-03, E-05, E-06
- Registry changes made in this phase: none
