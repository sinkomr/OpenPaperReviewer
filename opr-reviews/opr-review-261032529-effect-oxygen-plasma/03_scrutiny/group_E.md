# Group E: Near-Tc signature and mechanism

Re-read: Sec. II.B.2, III.B.2, IV.B, IV.C, V; Table I; Fig. 3(a), (b) (page 7, viewed as image).

### E-01: Treated wires fall below A_0s above ~7 K and lose supercurrent at 12.3–12.5 K

**Claim (verbatim).** "Above approximately 7 K the three oxygen-exposed samples fall progressively below A_0s, and their supercurrent vanishes between 12.3 and 12.5 K, whereas A_0s still carries a supercurrent at 13.0 K, the upper limit of the measurement." (Sec. III.B.2, Fig. 3(a))

**Internal evidence.** Fig. 3(a) shows what the text describes. On the temperature scale of the dipstick setup, the last A_0s points lie near 13 K, and the treated samples end at 12.3–12.5 K. The A_0s endpoint, however, is inconsistent with Table I. Its resistive midpoint is 12.13 K and ΔTc (90–10%) = 0.93 K, so the 90% point is near 12.6 K. The R(T) of the same wire (Sec. II.B.2, "the same 500-nm-wide ... bridges") therefore shows nearly the full normal resistance at 12.6 K. Yet the I-V sweeps show a zero-resistance state with Isw > 1 µA at 13.0 K. Both measurements cannot be on the same temperature scale. Sec. III.B.2 notes the related offset (Tcfit exceeds the resistive midpoint by 0.6–1.6 K) but does not reconcile it. Where the thermometer sits relative to the heater-coupled sample, and whether R(T) and Isw(T) were taken in the same setup and cooldown, is not stated (P-17, P-18).

**Literature.** A KL-fit Tc above the resistive Tc has been reported before [C-003]. That concerns an extrapolated fit parameter, not a measured zero-resistance state above the R(T) transition.

**Alternatives.** A thermometry offset between the dipstick and the R(T) setup, or between cooldowns. Nothing in the paper excludes it.

**Strongest reading.** On the Isw-setup temperature scale the treated wires lose their supercurrent below the untreated wire. The absolute endpoint temperatures are not on the scale of Table I.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); Table I; Sec. II.B.2; Sec. III.B.2
- **Would settle it:** R(T) and Isw(T) of each wire in one setup with one calibrated thermometer, showing R(T) at the bias used for the I-V sweeps.

### E-02: The oxygen signature is confined to temperatures near Tc

**Claim (verbatim).** "The oxygen signature is confined to temperatures near Tc, where the supercurrent of the treated wires vanishes at least 0.5 K earlier than that of the untreated wire" (Abstract; Sec. III.B.2; Sec. V)

**Internal evidence.** The near-Tc difference is attributed to oxygen on the basis of one untreated and three treated wires, one each, with no untreated replicate (P-6, P-43). Four points weigh against the attribution.

1. The paper states that the offset between supercurrent and resistive temperature scales, Tcfit − Tc, varies from 0.6 to 1.6 K between samples (Sec. III.B.2). That spread of about 1 K is twice the ≥0.5 K effect, and the effect comes from A_0s having the largest offset: it carries supercurrent about 0.9 K above its own resistive midpoint (E-01).
2. Fig. 3(b) shows that once each sample's temperature is rescaled by its own Tcfit, the four curves coincide for t ≳ 0.6. The near-Tc "signature" is therefore a difference in the temperature scale of each wire. A thermometry or calibration offset between cooldowns would produce exactly this. Fig. 3(b) does not exclude such offsets; the fixed-Tcfit construction absorbs them.
3. The treated endpoints (12.3–12.5 K) are not ordered with dose. C_40s has a higher resistive Tc than A_0s (12.19 against 12.13 K), yet its supercurrent ends earlier, so the supercurrent endpoint does not follow the resistive Tc.
4. Untreated films from the process already differ by about 0.6 K in Tc (Hall bar 11.55 K against A_0s 12.13 K; Appendix A). The comparison wire may be atypical.

No uncertainties are given for the endpoints, and the thermometer calibration is not described (P-13, P-17).

**Literature.** Hortensius et al. found a fitted-Tc offset of 1.6 K in untreated NbTiN wires [C-003]. Offsets of this size thus arise without any oxygen treatment.

**Alternatives.** (a) A thermometry offset between cooldowns. (b) Chip-to-chip variation in the supercurrent temperature scale. (c) Differences in edge damage from different etch times (49 s against 70–80 s). None is tested by a measurement (P-7).

**Standard practice.** Several wires per condition including untreated replicates, measured in the same cooldown on one calibrated stage, with endpoint uncertainties.

**Strongest reading.** In one cooldown series, the single untreated wire kept a supercurrent to higher setup temperatures than the three treated wires. Attribution to oxygen is not separated from wire-to-wire or thermometry differences of the same size, which the paper itself documents.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B.2 (Tcfit offsets 0.6–1.6 K); Fig. 3(a), (b); Table I; Appendix A; C-003
- **Would settle it:** Isw(T) of several untreated and treated wires measured together in one cooldown on a common calibrated thermometer.

### E-03: Constrictions and current crowding excluded

**Claim (verbatim).** "Geometric constrictions and current crowding are thereby excluded." (Sec. IV.C)

**Internal evidence.** The exclusion rests on the pattern of E-02 (low-T convergence, near-Tc divergence) and on η not falling with dose (D-07). The near-Tc pattern is not established (E-02), and η carries no uncertainty. The argument itself is reasonable: geometric suppression acts mainly at low temperature.

**Literature.** Henrich et al. found that bends in NbN lines reduce the critical current "mostly ... at temperatures well below the superconducting transition temperature" [C-005]. This supports the reasoning step.

**Alternatives.** Edge damage differing between chips, since the etch times differ.

**Strongest reading.** No evidence of dose-dependent constrictions at low temperature. Exclusion as the source of a near-Tc effect follows only if that effect is established.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Sec. IV.C; C-005
- **Would settle it:** as for E-02.

### E-04: Homogeneous disorder quantitatively insufficient

**Claim (verbatim).** "Homogeneous disorder enhancement is quantitatively insufficient as well. The resistivity increase of 20.7% predicts a Tc shift well below the sample-to-sample scatter" (Sec. IV.C)

**Internal evidence.** This rests on the 0.06 K estimate (C-05), which cannot be reproduced. A logarithmic extrapolation of the same input gives ~0.5 K. If the sheet resistance rose by only ~7% (C-01), the disorder increase is smaller still. The comparison also assumes the ≥0.5 K effect is real (E-02).

**Strongest reading.** Not established either way.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05, E-02
- **Basis:** paper: Sec. IV.B, IV.C
- **Would settle it:** a reproducible Tc(ρ) relation for PE-ALD NbN.

### E-05: Partially oxidized surface layer acting by the proximity effect

**Claim (verbatim).** "consistent with a partially oxidized surface layer that acts on the film by the proximity effect" (Abstract; Sec. IV.C; Sec. V)

**Internal evidence.** The mechanism is argued qualitatively. A metallic, weakly superconducting NbN(O) layer between the oxide and the film suppresses the order parameter over ξ(T), negligibly at 4.2 K, where "ξ is small against the film thickness", and across the whole cross section near Tc. Three problems.

1. The phenomenon it explains is not established (E-02).
2. No proximity model (for example [48]) is evaluated with a layer thickness and resistivity to show that it gives ≥0.5 K for the supercurrent but no shift of the resistive Tc. The reconciliation, that the resistive transition "percolates through the least degraded segments", is a further untested assumption.
3. At 4.2 K, ξ ≈ 4.1–4.5 nm, about 40% of the 11–13 nm thickness. "Small against the film thickness" is a stretch.

The proximity layer is "consistent with" the data only in the weak sense that it is not excluded.

**Literature.** The abstract of [11] reports metallic "NbN1−xOx" beneath the dielectric oxides on NbN [C-006], which makes such a layer plausible. Charaev et al. model damaged edges as having about twice the core resistivity [C-002]. That is a different geometry (edges, not surfaces).

**Alternatives.** Those listed in E-02. In addition, a homogeneous change of the temperature scale.

**Strongest reading.** A partially oxidized metallic layer is plausible from the literature, but no observation in the paper requires it.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Sec. IV.C; Fig. 3(b); C-006; C-002
- **Would settle it:** a quantitative proximity-effect calculation compared with replicated Isw(T) and R(T) data.

### E-06: Oxygen narrows the temperature range of the supercurrent from above

**Claim (verbatim).** "At these doses, oxygen narrows the temperature range of the supercurrent from above" (Abstract; Sec. I; Sec. V)

**Internal evidence.** This restates E-02 as a causal conclusion. It stands or falls with E-02, and also with E-01's inconsistency between temperature scales.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 3(a); Sec. III.B.2
- **Would settle it:** as for E-02.

### E-07: No new weak spots at low temperature

**Claim (verbatim).** "The plasma treatment thus creates no new weak spots in the current path at low temperature." (Sec. IV.C)

**Internal evidence.** It rests on η being similar across doses (D-07) and on the absolute 4.2 K currents (D-01). Both hold for the four wires, without uncertainties. B_20s is 18% lower in current and is not explained.

**Literature.** "Efficiencies of about one half are typical for NbN bridges [36]". Charaev et al. found that measured currents "approach the theoretical limit ... but still remain below this limit" [C-002]. Henrich et al. report ≈55% in a straight NbN line [C-005]. Both broadly support the comparison.

**Strongest reading.** No dose-correlated reduction of the low-temperature switching current in four single wires.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II; Sec. III.B.2; C-005
- **Would settle it:** switching-current distributions on several wires per dose.

### E-08: Low-temperature current-carrying capacity not systematically reduced

**Claim (verbatim).** "but does not systematically reduce the low-temperature current-carrying capacity of the wires" (Abstract; Sec. I; Sec. V)

**Internal evidence.** The absolute currents at 4.2 K are 354, 290, 378 and 351 µA, and Isw(0) is 408, 348, 433 and 406 µA. Neither shows a monotonic decrease with dose. For the wires measured, the claim holds. It is limited by one wire per dose, two sweeps per point, and the unexplained B_20s outlier (−18%). With this sample size a systematic reduction of up to ~10–20% is not excluded.

**Strongest reading.** In four single wires, the 4.2 K switching current does not decrease monotonically with dose. Reductions up to ~20% cannot be excluded at this sample size.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B.2; Table II
- **Would settle it:** several wires per dose, with switching-current statistics.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02 (F-group framing)
- Registry changes made in this phase: E-06 split. The registry's E-06 bundled "narrows the temperature range of the supercurrent from above" with "does not systematically reduce the low-temperature current-carrying capacity". These are now E-06 and E-08.
