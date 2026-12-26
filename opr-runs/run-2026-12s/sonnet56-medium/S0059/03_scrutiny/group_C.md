# Group C: component analysis and comparison

### C-01: both amplitudes increase up to 6 nm

**Claim (verbatim).** "both signal amplitudes increase with Cu thickness up to 6 nm." (Results, p. 8; Fig. 3)

**Internal evidence.** Fig. 3: the hysteretic ratio rises from 0 to 2.55; the sinusoidal magnitude falls from 0.1 to 0.0 between 0 and 3 nm and rises only above 3 nm; 5 nm is missing. Both normalise by an unreported R̄xx. Dividing my branch separations by sheet resistances from the S.I.3 model (95, 48, 27, 17, 12, 9 Ω for 1–6 nm, my calculation) gives a hysteretic ratio of about 0.9, 1.3, 1.8, 2.1, 1.5, 1.5 (10⁻³), peaking near 4 nm and not at 6 nm. Conversely, Fig. 3 against these steps implies that R̄xx falls about 6.5-fold from 4 to 6 nm (36/1.0 to 14/2.55, in mΩ per 10⁻³); the model gives 1.9-fold. The absolute values depend on whether the plotted amplitude is the full step or half of it, which is not stated.

**Literature.** The preprint of [21] states that the sinusoidal term "likely arises as an artifact due to MR contributions from the Cu layer and is not of magnetic origin" [C-001], so its growth is not evidence for stronger orbital coupling.

**Alternatives.** Changing sheet resistance, film continuity or oxidation of thin Cu, and non-magnetic MR in the Cu layer could each shape these curves.

**Standard practice.** Needs measured R̄xx, a stated decomposition and a field dependence (P-2, P-3, P-14, P-17).

**Strongest reading.** In the plotted normalisation the hysteretic ratio rises up to 6 nm and the sinusoidal magnitude rises from 3 to 6 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Fig. S1; S.I.3; C-001
- **Would settle it:** Measured R̄xx per device and the fit procedure.
- **Summary:** Holds only for part of the range and depends on an unreported resistance.

### C-02: saturation and current share

**Claim (verbatim).** "The saturation of the signal amplitudes observed at a Cu thickness of 6 nm, together with the absence of further enhancement at larger Cu interlayer thicknesses, indicates that beyond this point the vast majority of the current already flows through the Cu interlayer." (Results, p. 9)

**Internal evidence.** Only two points, 6 and 25 nm, exist above 4 nm (besides the unplotted 5 nm trace). Both ratios are lower at 25 nm (−5.3 against −7.1; 1.9 against 2.55), and ΔRxy drops by about a factor of five. The model current share in Cu goes from 82 % (3 nm) to 94 % (6 nm), a factor of 1.15, while the plotted hysteretic ratio grows 2.8-fold and the sinusoidal one from zero to 7.1.

**Literature.** None needed.

**Alternatives.** An interface source diluted by a thick parallel channel, which predicts a decline roughly as 1/t at large t, was not considered; a film-continuity or oxidation change between 3 and 6 nm was not excluded.

**Standard practice.** A saturation claim needs intermediate thicknesses between 6 and 25 nm (P-13).

**Strongest reading.** Signals of the same order are seen at 6 and 25 nm (S.I.2 calls them very similar). The current shares rest on S.I.3, not on saturation, and the Conclusion (p. 10) does not use saturation, so withdrawing the sentence leaves the conclusions standing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3; S.I.3
- **Would settle it:** Devices at 8–20 nm with measured resistances.
- **Summary:** Two thicknesses cannot show saturation, and the current share changes too little to explain the trend.

### C-03: sinusoid cancels at 2–3 nm

**Check.** Fig. S1c, d show near-flat plateaus and Fig. 3 gives about 0 at 3 nm; a small slope remains at 2 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen in raw data and Fig. 3.

### C-04: signal dominated by OMR

**Claim (verbatim).** "We can, thus, conclude that the measured signal is dominated by the OMR" (Results, p. 9)

**Internal evidence.** The reversal of the hysteretic sign against CoO/Pt (Fig. S1) shows that a term other than the Pt spin Hall response dominates from 1 nm Cu. The identification as orbital rests on resemblance to CoO/Cu* [21].

**Literature.** The preprint of [21] reports CoO/Cu* with the opposite sign to CoO/Pt and calls it OMR [C-001]. Ding et al. report orbital torque from a Cu/CoO interface [C-003].

**Alternatives.** Spin current from Pt passing through Cu (a Cu spacer transmits it [C-006]) would keep the CoO/Pt sign and so does not by itself explain the reversal. A change of spin-dependent scattering at the new Cu/CoO interface is not tested.

**Standard practice.** A Cu-containing control with a non-oxygen interface, or a Pt-free trilayer, is missing (P-4, P-15).

**Strongest reading.** A Cu-dependent term opposite in sign to CoO/Pt dominates, consistent with OMR.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S1; C-001
- **Would settle it:** CoO/Cu/(non-SOC cap) and a Pt-containing control without the Cu–O interface.
- **Summary:** A second dominant term is shown; its orbital nature is inferred from resemblance.

### C-05: amplitude ratio matches CoO/Cu*

**Claim (verbatim).** "the CoO(5 nm)/Cu(6 nm)/Pt(2 nm) sample exhibits a signal whose sinusoidal and hysteretic components, specifically their amplitude ratio, closely match those of the pure OMR observed in CoO(5 nm)/Cu(6 nm)" (Results, p. 6)

**Internal evidence.** From Fig. 3 the ratio of sinusoidal to hysteretic term at 6 nm is 7.1/2.55 = 2.8.

**Literature.** From Figs. S4b and S5 of the preprint of [21] [C-001] I estimate about 2 when the sinusoidal amplitude is taken as in its Fig. S5b fit (hysteretic 0.25 %, against 0.255 % here; sinusoidal near 0.5 %, ±20 %). Raw peak-to-peak over raw step is about 1 there and 1.6 in Fig. 2d here (22/14 mΩ). The published version of [21] was not read.

**Alternatives.** Reading uncertainty and different temperature or device could account for part of the difference.

**Standard practice.** A comparison of ratios needs both sets of numbers side by side (P-11).

**Strongest reading.** Hysteretic amplitudes agree; the ratios agree only to within about 30–40 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-001
- **Would settle it:** A table of both components for both samples.
- **Summary:** Hysteretic values match; the ratio differs by a factor near 1.4 in my reading.

### C-06: absolute change and lower resistance

**Check.** Branch separation here (about 14 mΩ) and in the preprint of [21] (about 16 mΩ in the example of its Fig. S5a) are comparable [C-001]. The "slightly lower" longitudinal resistance is not shown. The hysteretic ratio (0.255 % against 0.25 %) is essentially equal, not larger; the sinusoidal one is larger. Narrower: the ohmic changes are comparable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, 3; C-001
- **Would settle it:** R̄xx of both samples.
- **Summary:** Comparable in ohms; the resistance comparison is not shown.

### C-07: OMR stronger than SMR (cited)

**Check.** The preprint of [21] gives 0.28 % for CoO/Cu* against 0.0078 % for CoO/Pt at 150 K [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited preprint reports this.

### C-09: spin and orbital contributions disentangled

**Claim (verbatim).** "By systematically varying the Cu interlayer thicknesses, we disentangle the spin and orbital contributions to the magnetoresistive response." (Abstract)

**Internal evidence.** The analysis splits the trace into hysteretic and sinusoidal terms (Fig. 3), not into spin and orbital ones. No fit gives a Pt spin part and a Cu orbital part at any thickness. The split procedure is not described in this paper.

**Literature.** The preprint of [21] uses the same split to separate a magnetic (hysteretic) from a likely non-magnetic (sinusoidal) term [C-001], not spin from orbital.

**Alternatives.** The sign change can be a sum of two terms, but their sizes are not determined; current shares from S.I.3 are not used to decompose the signal.

**Standard practice.** A decomposition needs a two-channel model with measured resistances, checked against the data (P-5, P-6, P-17).

**Strongest reading.** The thickness series shows two competing contributions of opposite sign.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3; S.I.3; C-001
- **Would settle it:** A parallel-channel model fitted to hysteretic amplitudes with measured R.
- **Summary:** Two opposing terms are visible but never quantitatively separated.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
