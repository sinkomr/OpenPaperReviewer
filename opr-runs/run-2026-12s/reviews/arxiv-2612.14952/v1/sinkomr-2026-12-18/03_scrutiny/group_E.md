# Group E: Combined claims and significance

### E-01: Complementary routes to simultaneously strengthen edge transport and bulk insulation

**Claim (verbatim).** "We demonstrate that dielectric engineering and electrostatic control provide complementary routes to simultaneously strengthen edge transport and bulk insulation in InAs/GaInSb/InAs trilayer quantum wells." (Abstract, p. 1)

**Internal evidence.** The claim has four components, and the evidence for each sits on a different device:
(i) Dielectric → edge: one HfO₂ against one SiO₂/Si₃N₄ Hall bar, wafer A (B-04, Partially Supported).
(ii) Training → edge: the same two Hall bars (B-02, B-03 Supported).
(iii) Training → bulk: one Corbino disk with HfO₂, wafer B (C-04 Supported).
(iv) Dielectric → bulk: no measurement. Table S1 gives ρb,max at 4.2 K, Vg,min = −5 V, of 5.9 (SiO₂/Si₃N₄) and 5.8 MΩ/□ (HfO₂) for the two wafer-A Hall bars, equal within any plausible error, and both at the multiprobe sensitivity floor (σb ≈ 0.17 µS against a floor ≈ 0.2 µS, SI S3), so the data show no dielectric effect on the bulk. Abstract's "simultaneously" is also never realised in one device: training raises the Hall-bar edge λ and the Corbino-disk bulk ρb, but no Hall bar shows a resolved bulk change and the Corbino disk has no edge measurement.

**Literature.** [C-001] reports large device-to-device variation in ρb between two bars of 10 and 70 µm length (approx. 2 and more than 100 MΩ/sq), which limits what a one-per-condition comparison across wafers can show.

**Alternatives.** The parts are independent effects that may or may not be linked by one mechanism; "complementary routes to simultaneously strengthen" edge and bulk needs the combined effect in one device.

**Defence pass (Phase 7).** The authors' strongest reply: "complementary" does not require one device; the dielectric is shown to lengthen the edge (Fig. 2), training is shown to raise both the edge (Fig. 2) and the bulk (Figs. 3–4), the Corbino disk was made with HfO₂ "which yielded the longest edge backscattering length" (p. 5), the different wafer is disclosed there ("fabricated from a different wafer than the previous Hall bars"), and SI S4 notes that all bulk resistivities lie between 3 and 6 MΩ/□ "despite different gaps and gate dielectrics". The review answers this: under that reading the claim rests on B-04 (one pair, Partially Supported) for the dielectric and on C-04 (one disk, different wafer) for the bulk; the sentence of SI S4 shows no dielectric benefit for the bulk, only the absence of a difference at the fit floor (Table S1); and "complementary" (independent, additive gains) is never tested because no device shows both gains. The paper discloses the different wafer in the text, but the abstract and conclusion go on to "simultaneously", so the limitation is not carried into the conclusions and the Major severity stands (headline narrowed, not lost).

**Standard practice.** Show both channels in the same device or on matched devices (P-13, P-14).

**Strongest reading.** Gate training raises the fitted edge λ in two Hall bars (wafer A, 4.2 K) and the maximum bulk resistivity in a Corbino disk (wafer B, 4.2–95 K), and in one pair of Hall bars the HfO₂ gate stack gave a larger λ; no effect of the dielectric on bulk insulation is shown, and edge and bulk improvements are not shown together in one device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S1, p. 18; Figs. 2–4; C-001
- **Would settle it:** bulk (Corbino or fitted σb with a resolved floor) and edge measurements on matched devices that differ only in dielectric, each followed through training.
- **Summary:** edge and bulk gains are on different devices, and the dielectric is not shown to change the bulk.

### E-02: Conclusion version of the same claim, "even at elevated temperatures"

**Claim (verbatim).** "Our results establish dielectric engineering and electrostatic gate training as complementary routes to simultaneously improving edge transport and bulk insulation in quantum spin Hall devices, even at elevated temperatures." (Conclusion, p. 10)

**Internal evidence.** Same as E-01. In addition, "even at elevated temperatures" applies to both channels, but the edge λ was measured only at 4.2 K (SI S2); the only elevated-temperature data are the Corbino ratios 1.6 (80 K) and 1.3 (95 K) (Fig. 4b). "Establish" is stronger than the abstract's "demonstrate" given one device per condition. The conclusion's closing paragraph also says that "gate training also improves bulk insulation, as directly demonstrated by Corbino measurements", which is C-04.

**Literature.** Ref. [12] (C-001) reports that hysteresis limits gate training at elevated temperatures, so the extension of the edge effect is a prediction.

**Alternatives.** None beyond E-01.

**Defence pass (Phase 7).** The authors' strongest reply: "elevated temperatures" refers to the bulk, where Corbino gains are shown to 95 K, and the introduction frames the problem as bulk conduction "particularly at elevated temperatures". The review answers this only in part: the sentence says the routes improve "edge transport and bulk insulation ... even at elevated temperatures", while the Hall bars were measured at 4.2 K, a limitation the paper states in its text (Sec. 2, p. 3: "We measure local and nonlocal four-probe resistances at T = 4.2 K") but the conclusion goes on to ignore (p. 10). So the rubric's exception to the "stated limitation is at most Minor" rule applies, and the finding stays Major: the claim must be narrowed to a bulk-only statement at elevated temperature.

**Standard practice.** As E-01 (P-13, P-14).

**Strongest reading.** As E-01, with the bulk effect measured up to 95 K and the edge effect at 4.2 K only.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI S2, p. 17; Fig. 4b, p. 8; Table S1; C-001
- **Would settle it:** edge λ(T) of a trained Hall bar and the dielectric effect on bulk, as in E-01.
- **Summary:** "establish" and "elevated temperatures" outrun the data: edge only at 4.2 K, dielectric–bulk link unmeasured.

### E-03: A promising route toward robust operation at 77 K and above

**Claim (verbatim).** "offering a promising route toward robust operation at 77 K and above." (Abstract, p. 1; Conclusion, p. 11)

**Internal evidence.** The paper shows no edge measurement above 4.2 K and no Hall-bar bulk measurement above 4.2 K. The only data near 77 K are Corbino ρb,max (wafer B), ≈ 0.020 MΩ/□ at 80 K and ≈ 0.011 at 95 K (Fig. 4a inset, ± 0.002), against 4.9 at 4.2 K: a thermal decrease by ≈ 245 (4.2 → 80 K) that no training gain (1.6×) offsets. A calculation using these values (assumptions: the Corbino ρb transfers to a bar of the wafer-B kind, supported by Table S1 where the wafer-B Hall bar and disk give 3.3 and 2.9 MΩ/□; and the edge conductance of the wafer-A bars at 4.2 K is used for the edge, since no other is available): σb = 50 µS/□ at 80 K; bulk-to-edge conductance ratio = σb·W/(2Ge), with Ge = λ/(h/e²) = 201 µS·µm (λ = 5.2 µm) or 302 µS·µm (7.8 µm). For W = 20 µm: 1000/(2 × 201) = 2.5 and 1000/(2 × 302) = 1.7, independent of L. So in a bar of the paper's width the bulk would carry about twice the edge conductance at 80 K, unless the width is reduced (ratio ∝ W: below ≈ 0.3 requires W ≲ 3 µm) or λ is larger. That does not contradict the claim, which concerns the prospect; but the data presented do not show the prospect, and the one temperature-dependent quantity they show (ρb) declines by two orders of magnitude. Tier 3: the prior best quantization in this system is 60 K in 1–2 µm devices (C-001).

**Literature.** [C-001]: quantization up to 40–60 K, limited by bulk and hysteresis. Ref. [9] (monolayer WTe₂, 100 K) is the cited benchmark; not opened.

**Alternatives.** Material quality improvement, the paper's own suggestion (SI S4), may dominate over training.

**Defence pass (Phase 7).** The authors' strongest reply: this is an outlook ("a promising route"), not a result; the conclusion (p. 11) pairs it with "continued improvements in material quality" and limits it to "this material system"; SI S4 names material quality as the main limit at 77 K; the bulk is the limiting factor at elevated temperature (introduction) and gains in it are shown at 80–95 K; and Ref. [12] (C-001) already showed edge quantization to 60 K in this material family. The review answers this only in part: it holds that the outlook is not contradicted, but the abstract sentence carries none of these qualifications, no edge measurement above 4.2 K supports it, and the paper's own numbers give a bulk conductance larger than the edge conductance at 80 K in a 20 µm bar (assumptions above). The qualified conclusion version (p. 11) is closer to what the data can carry; the abstract version must be narrowed to it, which is the rubric's Major test (narrowed, survives). Major stands.

**Standard practice.** An outlook of this kind rests on at least one measurement of the channel in question at elevated temperature (P-12, P-13).

**Strongest reading.** Gate training raises the maximum bulk resistivity of a Corbino disk by 1.3–1.6× at 80–95 K, where ρb is ≈ 0.01–0.02 MΩ/□; whether either approach helps edge transport above 4.2 K is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a inset and 4b, p. 8; SI S2; C-001
- **Would settle it:** λ(T) and σb(T) of a trained HfO₂ Hall bar up to 77–95 K.
- **Summary:** only the bulk gain (1.3–1.6× at 80–95 K) is shown; no edge data above 4.2 K, and the data imply bulk conductance ≈ 1.7–2.5× the edge in a 20 µm bar at 80 K.

### E-04: Electrostatic disorder limits both channels

**Check.** The claim is "suggest"; evidence is B-03 (Hall bars, wafer A) and C-04/D-05 (Corbino, wafer B). The registry flagged it headline "no": a hedged discussion inference, resting on D-02 and D-11. No direct disorder measure is shown. Alternatives: training changes the gate field and band structure (Ref. [46]); parasitic edge channels (B-04) are not disorder in the sense meant. The stated limitations (distinct mechanisms, different devices) are in the sentence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** a hedged inference from effects measured on different wafers and devices with no direct disorder measure.

### E-05: 30 meV wafer has higher bulk resistivity than 39 meV wafer

**Check.** Table S1: 5.9 and 5.8 MΩ/□ (wafer A, 30 meV) against 3.3 (Hall bar) and 2.9 MΩ/□ (Corbino; wafer B, 39 meV), at Vg,min = −5 V, 4.2 K. The wafer-A values coincide with the multiprobe floor (σb ≈ 0.17 µS from 5.9 MΩ/□ against a quoted sensitivity ≈ 0.2 µS), so they are at best lower bounds on ρ (an unresolved σb gives ρ ≥ 1/σ_floor ≈ 5 MΩ/□); the direction (A ≥ B) therefore holds, and the paper's own caveat ("does not isolate the influence of gap size") is stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** direction supported (wafer-A values are limits at the fit floor); the paper states it does not isolate the gap.

### E-06: Material quality is the main limiting factor

**Check.** Asserted in SI S4 without a measurement: no mobility, defect density or growth comparison is shown; Table S1 shows only four devices on two wafers with different gaps, dielectrics and training. It also sits uneasily with the paper's thesis that dielectric and training change the bulk and edge by factors of 2–4, and with Ref. [12], which attributes device-to-device bulk variation to defects (not tested there either).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** bulk resistivity against a defect or mobility measure across wafers.
- **Summary:** asserted in the SI without data.

### E-07: Multiprobe analysis agrees with the Corbino measurement

**Check.** Table S1: 3.3 against 2.9 MΩ/□, a 14 % difference between different devices on wafer B, in which the Hall-bar value is only about 1.5 times the fit floor (3.3 MΩ/□ ↔ σb ≈ 0.30 µS against ≈ 0.2 µS). It is a single comparison at one resistivity; for wafer A the extraction is at the floor and untested. The statement is supported within these limits.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** one agreeing pair near the fit floor; the wafer-A extraction has no such check.

### E-08: Further gains through improved dielectric quality and passivation

**Check.** An outlook inferred from the hysteresis correlation (B-06); no passivation or dielectric-quality variation was made. The paper words it "suggesting".

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** a device with lower hysteresis and its λ.
- **Summary:** a stated prospect with no passivation data behind it.

## Group E summary

- Verdicts: 1 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (E-02, E-03)
- Registry changes made in this phase: none
