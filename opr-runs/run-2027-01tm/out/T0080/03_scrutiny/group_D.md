# Scrutiny, group D: Trans-moiré orbitals and artefact tests

### D-01: periodicity at all fillings

**Claim (verbatim).** "emergent ‘trans-moiré orbitals’, which appear on the other, distant side of the moiré interface but nevertheless enforce the moiré periodicity at all measured v’s" (p. 5; abstract)

**Internal evidence.** Maps on D1 (Vbg 0, −30, −50 V), D3 (4–30 V) and D2 (86 V) all carry the moiré period, over about −7 ≤ ν ≤ 9.5 (ED Fig. 9; the SI Fig. 5 caption gives −8.23 for the lowest). The D2 large-D maps are noisy but periodic. No panel was seen to repeat another.

**Literature.** Concurrent work sees the same period-locked behaviour in R4G and R5G [C-002].

**Alternatives.** A filling-dependent electron crystal would change period with ν; the fixed period argues against it here. Topographic setpoint effects are addressed by flat maps outside the band.

**Standard practice.** Several devices and gate values; adequate.

**Strongest reading.** As claimed, for the fillings measured and 2–6 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; paper: ED Figs. 3, 4, 6; paper: ED Fig. 9
- **Summary:** Maps at widely different fillings share the moiré period.

### D-02: hierarchy filled sequentially

**Claim (verbatim).** "We visualize a hierarchy of spatially and energetically distinct trans-moiré orbitals which doped electrons must sequentially occupy" (abstract; p. 5, 9; Fig. 4)

**Internal evidence.** The maps show a cage pattern low in the band, a linked pattern, then a pancake pattern that the paper calls the negative of the first. ED Fig. 3 shows a continuous evolution with bias, with no separate peaks for separate orbitals. Filling was not followed: maps vary the bias at fixed gate.

**Literature.** No source opened establishes separate orbitals.

**Alternatives.** One broadened flat-band peak whose energy shifts by ~12 meV across the cell gives the same sequence. For a Lorentzian of 10 meV full width and site shifts of ∓6 meV, a cut at −6 meV has site intensities 1 and 1/(1+(2·12/10)²) = 0.15, and a cut at +6 meV reverses them. So the cage-to-pancake inversion follows from the potential landscape and does not show distinct states.

**Defence.** The paper says higher orbitals are constant-energy cuts of higher moiré minibands (p. 29), and the model has three minibands (Fig. 5e). But those are separated by a few meV at most, below the width of the measured peak, and no separate peaks are identified in the data; SI 7 (p. 75) notes splitting in some spectra without assigning it to orbitals.

**Standard practice.** Distinct orbitals need distinct spectral features, or filling-resolved measurements (P-21).

**Strongest reading.** The spatial LDOS of the moiré-distant flat band changes with energy from cage-like to pancake-like, so electrons added at low filling would preferentially occupy the cage region.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Fig. 4; paper: ED Fig. 3; paper: ED Fig. 4
- **Would settle it:** Compare the maps quantitatively with constant-energy cuts of a single rigidly shifted lineshape fitted to the line cuts; follow the on-site LDOS versus gate.
- **Summary:** Energy-dependent patterns are shown; distinct states and sequential filling are not demonstrated.

### D-03: hollow-cage shape

**Check.** The network with dark CB regions is clear in D1 at three gate values and visible in D3 (ED Fig. 4f,k); it is faint in the D3 Vbg = 30 V and D2 large-D maps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a,e,i; paper: ED Fig. 3b; paper: ED Fig. 4f,k
- **Summary:** Clear in D1 and seen in a second device.

### D-04: robust across ν and D

**Check.** The pattern recurs across the gate ranges of D1–D3. The one QAH-relevant field point is D2 at ν = 9.5, with noisy maps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED Figs. 4, 6, 9
- **Summary:** Pattern recurs over the measured gate range; large-D evidence is one dataset.

### D-05: setpoint effects negligible

**Check.** Maps at −30 mV are flat on D1 and D3 with the setpoints used for the orbital maps. ED Fig. 5 uses a +100 mV setpoint and does not show an off-band map.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,h,l; paper: ED Fig. 4e,j,o
- **Summary:** Off-band maps are flat under the main setpoints.

### D-06: same-tip control

**Check.** D6 maps are featureless and D3 maps with the same tip show the moiré pattern. This is a good control against a tip origin of the contrast.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: ED Fig. 7
- **Summary:** Same tip gives null on D6 and pattern on D3.

### D-07: no charging peaks

**Check.** Gate maps at three sites of D1 show no bias-dispersing charging lines beyond band features that the simulation also has.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3h; paper: ED Fig. 10
- **Summary:** Gate maps show no charging-peak signature.

### D-08: charging excluded

**Claim (verbatim).** "These observations highlighted the robustness of the trans-moiré orbitals at different tip-sample distances, inconsistent with their interpretations as tip-induced charging features." (Methods, p. 31; ED Fig. 5)

**Internal evidence.** Current setpoints at fixed 100 mV run from 4 pA (panel; caption says 5) to 24 pA. With I ∝ exp(−2κz) and κ ≈ 1.1 Å⁻¹, the height changes by ln(6)/(2κ) ≈ 0.8 Å (0.7 Å for 5 pA), under about 10 % of the tip–sample capacitor spacing. Unchanged patterns over this range are a weak test.

**Alternatives.** Charging is also disfavoured by the absence of charging peaks and by the D- and device-dependence.

**Standard practice.** A few ångström of retraction or a deliberate change of tip gating.

**Strongest reading.** Charging is unlikely, mainly on the evidence of the spectra; the height test adds little.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 5; paper: ED Fig. 10; paper: ED Fig. 7
- **Would settle it:** dI/dV line cuts at tip heights differing by several ångström in constant height.
- **Summary:** Conclusion is plausible, but the height test spans under 1 Å.

## Group D summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
