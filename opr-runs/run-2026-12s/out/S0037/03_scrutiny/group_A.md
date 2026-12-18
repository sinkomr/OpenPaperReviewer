# Phase 3: Group A (device, gaps and heating)

### A-01: Junction area and tunnel resistance

**Check.** App. A1 gives 15.4 × 3.4 µm² (52 µm², quoted as ≈ 50) and RT ≈ 57 Ω, and a specific resistance of 2.9 × 10³ Ω µm². Recomputed: 57 Ω × 50 µm² = 2.85 × 10³ Ω µm², which rounds to 2.9 × 10³ (Device B: 68 × 55 = 3.74 × 10³, quoted 3.7 × 10³). The area is read from SEM and RT from the resistive branch at 100 mK, both approximate and said to be. The numbers are used only in the gap-based plausibility check below. P-3, P-17.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values are internally consistent and stated as approximate estimates.

### A-02: Gap values and their ratio

**Internal evidence.** Fig. 2(b) shows gap values reconstructed from VΣ and Vm by Eq. B2 for 25 mK to about 700 mK, with a BCS-shape curve for Al and an empirical BCS-shape curve for the Cu/Al bilayer (Tc,1 left free, 0.665 K). Recomputed: 87.4/185.0 = 0.472, as stated; Tc,2 = Δ2(0)/(1.764 kB) = 185.0/(1.764 × 86.17) K = 1.217 K, as stated. The values are typical of a thin Al film (Δ ≈ 0.19 meV) and a proximity bilayer. The paper says the gaps are "correlated reconstructions" of the same two features and not independent measurements (App. B), which is the right description. No uncertainty is given on the gaps; Fig. 2 error bars are "position-extraction scatter". The magnetic field present when Fig. 2 was taken is not stated (Q-5); a parallel field of tens of mT lowers a 20 nm Al gap slightly, so the zero-field gaps may differ by a small amount.
**Literature.** [26] (a textbook) is cited for the gap equation; not opened and not needed.
**Alternatives.** Gap suppression by the field or by the proximity effect; neither changes the stated ratio by more than the unreported field would.
**Standard practice.** Gap extraction from the sum-gap and matching-peak features is the usual method for asymmetric junctions (P-28, benchmark [14], C-002). Uncertainty on the ratio is the missing item and would be small (ratio to ≈ 0.01 if the gaps are good to 2 µV).
**Strongest reading.** The junction has gaps of about 87 and 185 µeV, ratio 0.47 ± about 0.02 (my estimate; the paper gives none).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, App. B
- **Summary:** Gap values and ratio follow from the shown features; no uncertainty and no stated field.

### A-03: Gap ratio against [24] and [17]

**Check.** [24] designs the amplifier with Δ1/Δ2 = 0.5 (its abstract: "an energy-gap ratio of Δ1/Δ2 = 0.5"; C-001). [17] states "The S1 IS2 system shows optimal performance when the gap ratio fulfills the condition ∆0,2 /∆0,1 = 0.2 − 0.5" (C-003); its S2 is the smaller-gap Cu/Al bilayer, so its ratio is the same as 87/185 = 0.47. 0.47 lies inside 0.2–0.5. See `04_references/ref_24.md` and `ref_17.md`.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both cited sources report the numbers the paper attributes to them; 0.47 is inside the range.

### A-04: Estimated 68 pW at the hot electrode

**Internal evidence.** Recomputed from the stated inputs: heater voltage VH = 0.19 mV + 7.2 kΩ × 125 nA = 1.09 mV; Ptot = 125 nA × 1.09 mV = 136 pW (paper: 137 pW); PH = Ptot/2 = 68 pW. IH = VB/Rs is fixed by the 1 MΩ resistor, so the arithmetic is sound. The estimate rests on an equal split of each heater junction's power between its two electrodes. The paper says so and states that "Electrode electronic temperatures were not measured directly" (App. A3). Which share goes to the superconducting Al electrode of an S/I/S′ heater biased well above the sum-gap voltage is not established in the paper; a factor of about two is plausible either way, so 68 pW is an estimate good to a factor of order two (speculation, assumption: the partition could be unequal).
**Alternatives.** Not applicable: the quantity is an estimate under an assumption the paper states.
**Standard practice.** An uncertainty on PH is not given (P-3, P-4); the paper adds that the response "changes little between 22 and 73 pW", which limits how much the estimate matters for the amplification results.
**Strongest reading.** The two heaters together dissipate about 137 pW; about half of it is estimated to reach the Al electrode.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3, App. A3 and Eq. A1
- **Summary:** The arithmetic reproduces; the stated 50/50 partition is an assumption the paper discloses.

### A-05: Abstract heating power of 100 pW

**Internal evidence.** The abstract says "an estimated heating power of 100 pW applied to this electrode". The text (p. 3) and the Fig. 1(c) caption give 68 pW for the characteristic the abstract describes ("the measured DC current–voltage characteristic exhibits a region of negative differential resistance"). Fig. 6 lists 22, 73, 590 and 2300 pW and "main text: 68". The Fig. 4 text says "approximately 70 pW". No section derives or mentions 100 pW. The difference from 68 pW is 47 %.
**Alternatives.** Rounding of 68 pW to one significant figure would give 70 pW, not 100 pW; the arXiv listing repeats 100 pW.
**Strongest reading.** The hot electrode power is about 70 pW (estimated); the abstract's 100 pW is not supported by the paper's own numbers and the discrepancy does not change any conclusion, since the response is stated to change little between 22 and 73 pW.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 ("approximately 68 pW"), Fig. 1(c) caption, Fig. 6 legend, Sec. II p. 4 ("approximately 70 pW")
- **Would settle it:** the authors stating which number applies and correcting the abstract.
- **Summary:** The abstract's 100 pW disagrees with the 68 pW (≈ 70 pW) in the text, caption and Fig. 6.

### A-06: Heating drives current against the junction voltage

**Claim (verbatim).** "Heating the electrode with the larger superconducting gap drives a quasiparticle current against the junction voltage, enabling the junction to deliver DC electrical power." (Abstract)

**Internal evidence.** Fig. 1(c) (enlarged crop): at VT ≈ 42 µV the current is IT ≈ −1.3 ± 0.05 nA, so IT VT ≈ −55 fW < 0 (power delivered); the characteristic is negative from a few µV up to the sharp rise at ≈ 95–100 µV, with a minimum near −3.8 nA at ≈ 82 µV. Fig. 6(a) shows that the same branch is absent at 0 pW (flat, ≈ −0.15 nA, a small offset), appears at 22 pW, is unchanged at 73 pW, is weaker at 590 pW and absent at 2300 pW. Fig. 6(b) shows the branch on both polarities (mirror-image, bipolar). The tunnelling magnitude is consistent with the BCS model: I computed Eq. (B1) with Δ1 = 87.4 µeV, Δ2 = 185.0 µeV, RT = 57 Ω, a Dynes parameter of 10⁻⁴Δ, a cold electrode at 25 mK and Fermi occupations at a hot-electrode temperature T2. At T2 = 0.40 K the model gives I(10, 25, 42, 60, 80 µV) = −0.23, −0.60, −1.13, −1.98, −4.06 nA and a local slope at 42 µV of −37 nS (rd ≈ −27 kΩ), against the read values −0.2, −, −1.3, −, −3.8 nA and −55 ± 8 nS (rd ≈ −18 kΩ). At T2 = 0.30 K it gives −0.16 nA at 42 µV and at 0.50 K −3.6 nA. This is a calculation of mine, with the stated assumptions (BCS DoS without proximity-effect subgap states, Fermi distributions, no Josephson term); the current at 42 µV scales as about T2⁵–⁷, so the inferred T2 is robust (≈ 0.4 K) but the match in magnitude is only good to the roughly 30 % level shown.
**Literature.** [14] derives that a negative-current region arises for a hot electrode with the larger gap (C-002; `ref_14.md`). Earlier experiments with the same heater design are [17] (C-003). The Al/Cu bilayer facing the barrier follows [25] (C-004).
**Alternatives.** (i) An instrument offset: Fig. 6(a) shows about −0.15 nA at 0 pW, 12 % of the −1.3 nA operating current, which does not create a voltage-dependent NDR. (ii) Heater leakage into the current amplifier: the signal has the shape of a tunnelling characteristic and mirror symmetry in voltage, and a leakage current would not. (iii) Non-thermal quasiparticle injection (the heaters are biased at ≈ 0.55 mV per junction, above the sum-gap voltage ≈ 0.27 mV): this produces the same sign of current if it overpopulates the hot electrode, and the paper does not distinguish it from a hot Fermi distribution (see A-07).
**Standard practice.** A heater-off control is shown (Fig. 6, 0 pW); the heater is varied over two orders of magnitude (P-6, P-8).
**Strongest reading.** Heater-driven heating of the Al electrode produces a bipolar current against the voltage with IT VT < 0 over about 5 to 95 µV, at 25 mK. As written, this is established.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c), Fig. 6(a),(b); C-002
- **Summary:** Shown directly in Fig. 1(c) and Fig. 6; an order-of-magnitude BCS check at T2 ≈ 0.4 K reproduces the size.

### A-07: Interpretation as a temperature imbalance

**Claim (verbatim).** "The junction therefore delivers DC electrical power, converting part of the energy supplied by the thermal imbalance into electrical work." (p. 3)

**Internal evidence.** Energy accounting is consistent: the power delivered, ≈ 55 fW, is 8 × 10⁻⁴ of the 68 pW supplied (calculation), well below any bound. The electrode temperatures were not measured (App. A3), Eq. (B1) was not fitted to Fig. 1(c) or Fig. 6, and no thermal model is given. The 22 and 73 pW curves in Fig. 6(a) coincide within the line width (≈ 0.05 nA) from 20 to 90 µV although the estimated power differs by a factor 3.3. In my BCS calculation the current at 42 µV changes by a factor of about 3 between T2 = 0.4 and 0.5 K (exponent ≈ 5–7), and a thermal balance in which the power rises by 3.3 would move T2 by tens of percent; the unchanged curve is therefore not what a simple hot-Fermi-distribution picture with T2 rising with power predicts, unless T2 saturates (speculation; depends on assumptions about the electron–phonon and quasiparticle-trap heat flow, which are not given). The paper's own explanation (A-10) concerns the cold electrode.
**Literature.** [14] gives the mechanism and the requirement that the hot electrode has the larger gap (C-002). [19] reports the same kind of devices with a Cu trap (C-005).
**Alternatives.** Non-thermal quasiparticle injection (see A-06); heating of the cold electrode rather than the hot one is excluded by neither measurement; the paper has no control in which the cold electrode is heated.
**Standard practice.** For a thermoelectric attribution, a fit of Eq. (B1) with the hot-electrode temperature as a parameter (P-26) is the usual check; the data to do it exist.
**Strongest reading.** Heating supplies the energy and the characteristic has the sign, magnitude (for T2 ≈ 0.4 K, my calculation) and bipolar form the theory predicts; that the supply is a thermal distribution at a known hot-electrode temperature is not demonstrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. A3 ("not measured directly"), Fig. 6(a), App. B; C-002
- **Would settle it:** fit Eq. (B1) to Fig. 1(c) and Fig. 6 with the hot-electrode temperature free and show it follows the heater power.
- **Summary:** Sign and size are consistent with a hot-electrode picture; no temperature, fit or heater-on-cold-electrode control.

### A-08: Residual current and critical current

**Check.** Fig. 6(a) shows the current below 20 µV within ±0.3 nA, consistent with "well below 1 nA". The 3.4 µA critical current is not shown. A plausibility check (calculation): the zero-temperature Ambegaokar–Baratoff generalization for unequal gaps, Ic RN = [2Δ1Δ2/(e(Δ1 + Δ2))] K(k), with k = (Δ2 − Δ1)/(Δ1 + Δ2) = 0.358 and K(k) = 1.625, gives 193 µV, so Ic ≈ 193 µV / 57 Ω = 3.4 µA, matching the stated value (formula recalled, not opened in this run; I use it only as a check). The field value is not given (Q-5), so the claim's "well below 1 nA" is shown only in the heated characteristic.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The residual current is visible in Fig. 6; the quoted maximum Ic agrees with a standard estimate.

### A-09: Stability with heating power

**Check.** Fig. 6(a): 22 and 73 pW curves overlap; 590 pW shows a smaller negative current (≈ −3.0 nA) and a lower threshold; 2300 pW shows no negative branch. This is what the text says. The 22 pW and 73 pW curves are separate measurements and do overlap in detail, as repeated measurements of a stable branch would; the 68 pW dashed curve differs slightly in the 0–20 µV region.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 6 shows the plateau and the weakening at 590 pW.

### A-10: Thermal anchoring explanation

**Internal evidence.** No thermal model, no measurement of electrode temperature and no comparison of anchoring with and without the trap is given. [19] states that a Cu trap "drains this heat and keeps the bilayer cold" in its devices (C-005), which supports the idea in general. The observation to explain, however, is that the hot-electrode-driven current is unchanged between 22 and 73 pW; a cold-electrode anchoring argument does not by itself explain why the hot-electrode current does not rise (see A-07).
**Alternatives.** Saturation of the hot-electrode temperature; non-thermal injection; the current being limited by the heater-junction characteristic.
**Strongest reading.** "Consistent with" is a weak statement and not contradicted; it is not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 6, App. A3 (no thermal data)
- **Would settle it:** the same device without the Cu trap, or a measured or fitted electrode temperature versus heater power.
- **Summary:** An untested explanation; it does not address why the hot-electrode current is flat between 22 and 73 pW.

### A-11: Larger-gap electrode must be hotter

**Check.** [14] (arXiv version): "the conditions are met only if the hot superconductor has the larger gap" (C-002), derived for negative differential or absolute negative conductance in a junction between superconductors of unequal gaps. The paper's sentence is the same statement. See `ref_14.md`.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** [14] states the same condition.

## Group A summary

- Verdicts: 8 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-06, A-07
- Registry changes made in this phase: none
