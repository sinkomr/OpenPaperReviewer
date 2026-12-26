# Group F: Interpretation, comparison and significance

Re-read before judging: Abstract, Introduction (pp. 2-5), p. 7 (contacts, grease), p. 19 (caveat), pp. 21, 24-25 (Conclusions); groups C-E.

### F-01: The heterostructure exhibits partial thermal rectification

**Claim (verbatim).** "Without electrical bias, the heterostructure exhibited partial thermal rectification" (Abstract; title; Conclusions: "both transient and steady-state thermal measurements demonstrated clear thermal rectification")

**Internal evidence.** The data show a reproducible ~15% direction dependence of the plate-to-plate ΔT and of the rear-plate rise time for one specimen (C-05, C-07, C-08, C-09). Whether this comes from the heterostructure depends on what share of the measured thermal resistance is the specimen's. The paper gives no Q and no absolute κ. It reports that the response was "sensitive to the amount of grease applied" (p. 7), i.e. that the contacts change the result, and says the asymmetry "may reflect contributions from both the intrinsic thermal response of the heterostructure and the external thermal contacts" (p. 19). Transient and steady-state ratios come from the same runs (p. 8), so they are not independent confirmations.

**Literature.** For the 0.46 mm × 22.8 mm² specimen, Si's conductivity (101-132 W m⁻¹ K⁻¹ [C-001]) gives a specimen resistance of ≈ 0.15-0.20 K/W; the Al and Mo layers and their interfaces add < 1% (interface conductances 50-360 MW m⁻² K⁻¹ [C-002]). A ΔT of 36-43 K across the specimen alone would need ~180-290 W, which a resistive heater under quartz wool does not deliver while the cold plate warms by only ~40 K. So nearly all of ΔT falls across the two dry specimen-plate contacts. For a 15% change in the total to come from inside the specimen, its internal resistance would have to change by far more than its own size. The established two-segment mechanism needs segments of comparable resistance whose κ(T) differ [C-003, C-004]; here Si is >99% of the specimen's resistance, and Tian et al. note that interface contact resistance reduces rectification [C-004].

**Alternatives.** (i) Contact resistances that differ between the Cu/Al and Cu/Si faces and depend on temperature (the contact on the hot plate runs hotter), which flips with the specimen; (ii) hot and cold plates that are not equivalent; (iii) unequal Q (C-03). None is tested by a control (P-7, P-8).

**Standard practice.** Thermal rectifiers are demonstrated by measuring the heat current in both directions and comparing with a model built from the components' κ(T) [C-003], and by showing that a symmetric control does not rectify (P-7, P-32, P-33).

**Strongest reading.** The specimen-plus-contacts assembly in this apparatus shows a reproducible ~15% direction dependence; its origin is not identified, and the magnitudes point to the contacts rather than the heterostructure.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 7 (grease sensitivity, no Q); p. 19 (contact caveat); Table 1 (geometry); Figs. 4-5; C-001; C-002; C-003
- **Would settle it:** the same direction-reversal protocol on a symmetric control specimen (bare Si of the same size), plus thermometry on the specimen faces or a measured Q so that the specimen's own resistance is isolated from the contacts.

### F-02: Bias modulates the behaviour ("bias-tunable")

**Claim (verbatim).** "heat transfer with electrical bias provides an additional means to modulate this behavior." (Abstract; title "Bias-tunable")

**Internal evidence.** One forward current (value not stated), one heating direction (Si-to-Al), no reverse bias, no biased Al-to-Si run, so the rectification itself was never measured under bias and cannot have been tuned. The only bias effect is the 7% τ change of D-02, which is not separated from run-to-run and heating differences. The "20%" figure (D-03) mixes direction and bias.

**Literature.** Current-induced changes in interface conductance exist [C-002] but are far too small to matter through 0.46 mm of Si (D-02).

**Strongest reading.** A single biased Si-to-Al run-set had a slightly shorter τ than the unbiased one.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: pp. 9-10 (one current, one direction); Figs. 4, 6
- **Would settle it:** ΔT∞ and τ in both directions at several forward and reverse currents, with Joule power stated and bias on/off cycling within one mounting.

### F-03: Bias sensitivity shows coupling to the rectifying junction

**Claim (verbatim).** "These results indicated that the transient thermal transport across the Al/Mo/n-Si stack was not only direction-dependent, but also sensitive to the presence of an applied electrical bias, consistent with coupling between heat transfer and the electrically rectifying metal/interlayer/semiconductor junction." (p. 21)

**Check against the four tests.** Evidence: D-02 only. Literature: a 40% current-induced change of a metal/n-Si interface conductance [C-002] would alter the specimen's thermal resistance by < 0.2% here (≤ 2 × 10⁻⁸ against ≈ 4 × 10⁻⁶ m² K/W). Alternatives: Joule heating, contact variation, unequal heat input. Practice: no symmetric (ohmic) control under the same current (P-34).

**Strongest reading.** Not beyond D-02.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Fig. 6; C-002; C-001
- **Would settle it:** the same biased measurement on a non-rectifying control specimen carrying the same current.

### F-04: Coupling between rectification, thermoelectric response and directional heat transport

**Claim (verbatim).** "Together, these results demonstrated that an asymmetric Schottky heterostructure could exhibit measurable coupling between electrical rectification, thermoelectric response, and direction-dependent through-thickness heat transport." (Conclusions)

**Internal evidence.** Three separate observations are made: an electrical asymmetry (B-03), a plate-to-plate thermovoltage (E-03), and a direction-dependent apparent thermal response (C-07). No measurement links them: the thermal asymmetry is not shown to depend on the electrical state (F-02, F-03), and the thermovoltage is not shown to be related to rectification.

**Strongest reading.** The device rectifies electrically, gives a thermovoltage, and shows an apparent directional thermal asymmetry in this apparatus; a coupling among them is not demonstrated.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** F-01, F-03
- **Basis:** paper: Table 1; Figs. 4-7
- **Would settle it:** a measurement in which changing the electrical state (bias polarity and magnitude) changes the directional thermal asymmetry beyond the scatter of a control.

### F-05: Practical platforms for bias-tunable rectification

**Check.** An outlook statement that rests on F-01 and F-02, neither of which is established; as written it is not supported by the results.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** F-01, F-02
- **Basis:** paper: Conclusions p. 25
- **Would settle it:** the measurements named under F-01 and F-02.

### F-06: Literature values 1.43, 1.21, ~50%

**Check.** Kobayashi et al. report "The rectifying coefficient of the device is found to be 1.43" [C-003]; Tian et al. report a "thermal rectification ratio up to 1.21 under 12 K temperature bias" [C-004]; Shrestha et al. report "a maximum thermal rectification factor as large as ~50%" [C-005]. All three as cited, and the paper notes that the metrics differ.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-07: Reviews include values comparable to those reported here

**Claim (verbatim).** "recent reviews have summarized rectification magnitudes across diverse solid-state platforms, including values comparable to those reported here [4]." (p. 3)

**Internal evidence / Literature.** Only the abstract of [4] could be read [C-009]; it says the approaches "are compared in terms of their quantitative performance" but gives no values. Whether values near a 15-20% asymmetry are among them could not be checked.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-009
- **Would settle it:** the full text of [4].

### F-08: Demonstrations in practical Schottky heterostructures are scarce

**Check.** The works cited at this point ([11]-[13], [15], [16], [22], [24]) concern thermal boundary conductance, as the sentence says; [24] (opened, C-002) measures interface conductance, not through-thickness rectification. No contrary example was looked for systematically, so the confidence is low.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low

## Group F summary

- Verdicts: 2 Supported, 0 Partially Supported, 5 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
