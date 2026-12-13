# Group E: Microwave response

Re-read: Sec. II.C (pp. 5–6); Fig. 4 and Fig. S10 at 200 dpi (embedded raster panels compared pixel by pixel); Fig. 5 at 250 dpi; SI S1 (device B cooldowns); Bergeret et al. [48] (C-001); Carrad et al. [76] (C-002); Ueda et al. [75] abstract (C-008).

### E-01: half-integer Shapiro plateaus in the reference junction

**Check.** Fig. 4(c) (2.25 GHz) and Fig. S10(c) (3 GHz) are voltage histograms with bright lines at integer multiples of hf/2e and weaker features at ±½ hf/2e near −20 to −15 dBm (red arrows). In Fig. 4(b) the V_DC(I) traces show the corresponding plateaus. The half-integer features are faint but visible in both datasets. Pixel comparison of the embedded images shows that Fig. 4(a,c) and Fig. S10(a,c) are distinct measurements, not duplicates (P-19). Whether the SQPC was depleted during these measurements is not stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-02: half-integer steps as evidence of high interface transparency

**Claim (verbatim).** "Previous observations of half-integer Shapiro steps have been attributed to highly transparent, near-ballistic transport channels [75]. Their observation provides further evidence of the high transparency of the SNS interfaces." (p. 6)

**Internal evidence.** Only the observation (E-01) is offered. Neither the reference junction's own CPR nor the temperature or gate dependence of the half-integer steps is shown.

**Literature.** Ueda et al. attribute half-integer steps in a short ballistic nanowire junction to a skewed CPR, and report that "the half-integer steps disappear as the temperature increases or transmission of the junction decreases" [C-008, abstract]. The citation is accurate. Its result was obtained in a short junction, whereas the reference junction here is 1.4 µm wide and 500 nm long.

**Alternatives.** Half-integer steps also arise when a junction sits in a loop with a second junction, because SQUID interference produces an effective second harmonic. Here the reference junction is part of the SQUID with the SQPC, and whether the SQPC was depleted is not stated. They also arise from capacitive or underdamped dynamics and from inhomogeneous current distribution in wide junctions. None of these is excluded.

**Standard practice.** The tests Ueda et al. used: disappearance with temperature and with reduced transmission (gate).

**Strongest reading.** The reference junction shows half-integer Shapiro features, which are consistent with a skewed CPR and hence with transparent interfaces. Other ordinary causes are not excluded.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c); C-008
- **Would settle it:** the gate and temperature dependence of the half-integer steps with the SQPC fully depleted.

### E-03: V-shaped features at V_G = −570 mV

**Check.** Fig. 4(d,e) show several overlapping V-shaped fans in dV/dI vs V_SD and power, originating from bias positions inside ±Δ*/e and spreading with power. Fig. S10(d,e) at 3 GHz show the same pattern. The observation holds. The bias axis is in units of Δ*/e, but no Δ* for device B is reported (Q-12), so the positions cannot be checked against 2Δ/n.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: photon-assisted MAR at lower transparencies

**Claim (verbatim).** "Under microwave irradiation, the QPC exhibits photon-assisted multiple Andreev reflections at lower transparencies" (Abstract)

**Internal evidence.** The evidence is the V-shaped fans of Fig. 4(d,e) and Fig. S10(d,e) at V_G = −570 mV, on the riser of the first plateau. The paper does not measure the sideband spacing, compare it with hf/ne, compare 2.25 and 3 GHz quantitatively (S5 says only that features "are shifted in microwave power"), or simulate the response. Without Δ* for device B, the zero-power MAR positions cannot be assigned to orders n. At 2.25 GHz, hf/e ≈ 9.3 µV, which is small compared with Δ*/e ≈ 60–80 µV. In that regime the discrete photon sidebands merge, and a classical ac-voltage modulation of a nonlinear I–V (features shifted by ±V_ac, growing as 10^(P/20)) also produces V-shaped fans.

**Literature.** Carrad et al. [76] establish photon-assisted MAR by showing that the n-th order fan has modulation period ΔV_n = hf/ne and that this scales with frequency: "photon assisted tunneling (PAT) of MARs produces characteristic oscillating sidebands at quantized energies, which depend on MAR order" [C-002]. The paper cites this correctly but does not carry out the test that made the identification in [76].

**Alternatives.** (i) Classical rectification or ac-voltage averaging of the MAR structure: it gives V-shaped envelopes without resolved hf/ne sidebands. (ii) Heating at high power: it would smear the features but not produce a V shape. Option (i) is not excluded.

**Standard practice.** Resolve the sideband spacing for at least two MAR orders and two frequencies, and compare with hf/ne (P-8; AH-5 for assigning n).

**Strongest reading.** On the riser of the first plateau, the MAR structure of the SQPC splits into V-shaped fans under microwave drive, consistent with photon-assisted MAR as in [76]. The quantum (photon-assisted) character is not separated from a classical ac modulation.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d,e); Fig. S10(d,e); SI S5; C-002
- **Would settle it:** extraction of the fan modulation period for each MAR order at 2.25 and 3 GHz, compared with hf/ne, with Δ* for device B stated.

### E-05: MAR features shift beyond the measured range

**Claim (verbatim).** "For gate configurations matching the first and second conductance plateau of the SQPC, these MAR features shift to bias voltages beyond the measured range and a power dependence at zero bias dominates (Fig. 4(f,g))." (p. 6)

**Internal evidence.** Fig. 4(f) (V_G = −580 mV) shows no MAR fans inside ±2Δ*/e, and a central V-shaped low-resistance region at zero bias. That the features are absent within the range is shown. That they "shift" beyond it is not: MAR positions 2Δ/n are set by the gap, not by the transmission, and the paper gives no reason for a shift. At higher transmission MAR features weaken, so absence does not imply a shift. The zero-bias power dependence is shown.

**Strongest reading.** At these gate voltages, MAR fans are not resolved within ±2Δ*/e and the response is dominated by zero-bias features.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(f,g)
- **Would settle it:** the same measurement over a wider bias range, showing where the MAR features go.

### E-06: Shapiro replicas at low bias in the few-mode regime

**Claim (verbatim).** "For small bias voltages, Shapiro replicas are observed as modulations of the resistance occur as multiples of the applied frequency hf/2e (Fig. 4(h,i))." (p. 6)

**Internal evidence.** Fig. 4(g,i) (2.25 GHz) and Fig. S10(g,i) (3 GHz) show resistance features that the arrows mark at integer multiples of hf/2e (≈4.65 and ≈6.2 µV). In both, they form V-shaped series spreading with power. Because both figures are plotted in units of hf/2e and the features sit at integer positions in both, their spacing scales with frequency as Shapiro replicas should. The voltage is measured with a differential amplifier across the device (Methods), so a series resistance does not rescale the axis. At 100–200 dpi the features are visible but low in contrast, and no line cuts are given. S5 notes an additional splitting at 3 GHz that is not explained.

**Literature.** Conductance replicas at V = n hf/2e in voltage-biased hybrid junctions are documented in [49] (record checked, text not opened). The observation does not depend on it.

**Alternatives.** Features at multiples of hf/e (quasiparticle photon-assisted tunnelling) would have twice the spacing; the arrows exclude this if correctly placed. Without line cuts, the integer spacing is read from the arrows rather than measured.

**Standard practice.** Line cuts at fixed power, with the feature positions fitted against n hf/2e at two frequencies.

**Strongest reading.** At V_G = −650 mV (few-mode, high-transmission regime), the SQPC resistance shows low-bias features at integer multiples of hf/2e that scale with frequency between 2.25 and 3 GHz, as expected for Shapiro replicas.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(g–i); Fig. S10(g–i)

### E-07: CPR amplitude decreases and skewness changes with power

**Check.** In Fig. 5(a) the traces (offset vertically by ≈4 nA each, offset not stated in the caption, P-18) fall in amplitude from ≈2.3 nA to ≈1 nA with increasing power, and their shape changes. The observation holds as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-14: increasing forward skew above −20 dBm and features near φ = π

**Claim (verbatim).** "Above P = −20 dBm, the CPR becomes increasingly forward-skewed, while additional features emerge near ϕ = π at the highest applied power, P = −18 dBm." (p. 6)

**Internal evidence.** At these powers the CPR amplitude is ≈1 nA. Its skewness is not quantified; no harmonic ratio or skewness parameter is given, and by eye the change is not resolvable at the figure's scatter. The arrows in Fig. 5(a) mark small deviations from the adiabatic fit in the top trace. The power colour bar runs from −50 to −10 dBm while the text gives −18 dBm as the highest power. The arrows sit at φ ≈ 1.7π on the plotted axis, whose origin is not defined relative to the CPR.

**Strongest reading.** At the highest power at 2 GHz the CPR shows small deviations from the adiabatic fit. An increasing forward skew is not demonstrated.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a)
- **Would settle it:** a skewness measure (e.g. I_2/I_1 from harmonic fits) vs power, with uncertainties.

### E-08: opposite skewness trends at 2 and 11.5 GHz

**Claim (verbatim).** "Moreover, comparison of the two highest-power traces reveals opposite trends in the evolution of the CPR skewness at the two excitation frequencies." (p. 6)

**Internal evidence.** No skewness measure is reported. In Fig. 5(a,b) the two highest-power traces at each frequency have amplitudes of ≈1–2 nA. By eye, the 11.5 GHz traces deviate more from their fits, but a sign of the skewness change cannot be read reliably.

**Strongest reading.** The CPR at the highest powers differs in shape between 2 and 11.5 GHz. Opposite skewness trends are asserted, not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a,b)
- **Would settle it:** the same skewness measure as for E-14, for both frequencies.

### E-09: adiabatic model reproduces the amplitude reduction but not the shape

**Claim (verbatim).** "This model reproduces the measured reduction in CPR amplitude but does not account for the observed evolution of the skewness or the emergence of additional features." (p. 6)

**Internal evidence.** The formula matches Bergeret et al. Eq. (4) [C-001]. The paper does not say whether α is fitted per trace or calibrated against power. If α is free per trace, the amplitude reduction is reproduced by construction, and the test of the model is whether α ∝ 10^(P/20), which is not shown (AH-4). In Fig. 5(b) the fits deviate visibly from the data at intermediate powers, not only in the top traces. The second half of the claim (shape not accounted for) is shown, at least at 11.5 GHz.

**Literature.** Bergeret et al. state that the adiabatic approximation "fails to describe the current at high frequencies or for highly transmissive" channels [C-001]. At 11.5 GHz, hf ≈ 48 µeV is comparable to Δ*, so deviations there are expected.

**Strongest reading.** The adiabatic model, with an effective coupling per trace, describes the amplitude decrease at 2 GHz. It does not describe the CPR shape at 11.5 GHz. Whether the coupling follows the applied power is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-001
- **Would settle it:** the fitted α vs microwave power at both frequencies, compared with α ∝ 10^(P/20).

### E-10: non-equilibrium ABS occupations play an important role

**Claim (verbatim).** "This suggests that non-equilibrium ABS occupations play an important role [46, 47]." (p. 6)

**Internal evidence.** The only evidence is the deviation from the adiabatic fits (E-09). Three conditions that would rule out other causes are not reported. The microwave drive on S1 "also has a weaker influence on the reference junction" (p. 5); in Fig. 4(a), at 2.25 GHz and in another cooldown, the reference junction's zero-resistance region closes near −27 dBm. Whether the reference baseline was remeasured at each power is not stated (Q-11). Electron heating is not assessed (P-32).

**Literature.** Non-adiabatic transitions between Andreev states distort the CPR, according to Bergeret et al.: "the microwaves can induce transitions between the Andreev states leading to a large suppression of the supercurrent at certain values of the phase" [C-001]. [46] and [47] were not opened.

**Alternatives.** (i) Changes in the reference junction's switching under drive, which alter the SQUID baseline and shape. (ii) Heating, which would reduce skewness, although an increasing forward skew, if shown, would argue against it. (iii) A miscalibrated or unfitted α (E-09). None is excluded.

**Strongest reading.** The deviations from the adiabatic model are consistent with the non-equilibrium ABS dynamics predicted by theory, which is the plausible reading at 11.5 GHz. Effects of the drive on the reference junction are not excluded.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 4(a), Fig. 5; C-001
- **Would settle it:** the reference junction's switching current and SPD measured under the same drive with the SQPC depleted, at each power and frequency used in Fig. 5.

### E-11: CPR changes beyond the adiabatic response reflect excited-state occupation

**Claim (verbatim).** "… as well as microwave-induced CPR changes beyond the adiabatic response, reflecting the occupation of excited Andreev states." (Sec. I, p. 1)

**Internal evidence.** This is the introduction's summary of Fig. 5, worded more strongly ("reflecting") than the results section ("This suggests …", E-10). The deviations from the adiabatic fits are visible at 11.5 GHz (E-09). Their attribution rests on E-10.

**Literature.** As E-10 [C-001].

**Alternatives.** As E-10.

**Strongest reading.** Under microwave drive the CPR changes in ways the adiabatic model does not capture, most clearly at 11.5 GHz. That this reflects excited-state occupation is plausible but not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-10
- **Basis:** paper: Fig. 5; p. 6; C-001
- **Would settle it:** as E-10, plus a non-adiabatic (two-level or Keldysh) calculation compared with the 11.5 GHz data.

### E-12: distinct regimes of photon-assisted Andreev processes and phase locking

**Claim (verbatim).** "Under microwave irradiation, distinct transport regimes dominated by photon-assisted Andreev processes and phase-locking effects are determined." (Sec. III, p. 6)

**Internal evidence.** The paper shows two distinct regimes: MAR fans on the riser (E-03) and Shapiro-like replicas on the plateaus (E-06). The phase-locking (Shapiro) part stands. The photon-assisted label for the first regime rests on E-04.

**Strongest reading.** Two gate-dependent microwave-response regimes are shown: MAR-related fans at low transmission and Shapiro replicas at high transmission.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: Fig. 4(d–i)
- **Would settle it:** as E-04.

### E-13: same qualitative behaviour at 3 GHz

**Check.** Fig. S10 shows, at 3 GHz, integer and half-integer steps in the reference junction, MAR fans at −570 mV and low-bias replicas at −650 mV, as stated. A pixel comparison of the embedded images confirms that S10 is a separate dataset from Fig. 4 (no shared noise or fine detail).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group E summary

- Verdicts: 5 Supported, 6 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-06, E-11 (F-06)
- Registry changes made in this phase: E-07 split into E-07 (amplitude and shape change) and E-14 (increasing forward skew, features near π); E-11 trimmed to the CPR assertion of its sentence.
