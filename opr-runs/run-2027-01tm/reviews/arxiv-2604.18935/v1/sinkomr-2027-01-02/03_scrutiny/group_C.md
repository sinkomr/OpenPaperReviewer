# Group C: Magnetotransport

### C-01: Metallic R(T) with a kink at the MnTe Néel transition

**Check.** Fig. 2c shows a kink near 275 K and a fall on cooling to about 50 K, then a rise. The kink is shown; its assignment to MnTe is not tested, and bulk-like TN is ≈307 K [C-001].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-001
- **Would settle it:** neutron diffraction or magnetometry TN of this film.
- **Summary:** The kink is visible; its attribution to the MnTe transition is untested.

### C-02: Kondo minimum from Mn moments

**Claim (verbatim).** "A Kondo minimum in Rxx (T ) develops at ∼ 50 K, due to the interaction between charge carriers and magnetic moments in MnTe and MBAT" (p.3)

**Internal evidence.** The minimum and the low-temperature rise are shown. The paper itself says δ is "consistent with the scaling of weak localization".

**Literature.** Ref. [30] is the Kondo model, not evidence for this film.

**Alternatives.** Weak localization (which the paper's own negative magnetoresistance fit invokes) and electron–electron interaction give a logarithmic upturn. Neither is separated.

**Standard practice.** Field dependence of the logarithmic slope (P-8).

**Strongest reading.** Rxx has a minimum near 50–55 K with a low-temperature upturn.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c; p.4
- **Would settle it:** the ln T slope as a function of field.
- **Summary:** Localization and interaction explain the upturn equally; no test separates them from Kondo scattering.

### C-03: Fit of R(T)

**Check.** With the printed parameters, Eq. (1) gives 6.15 kΩ at 2 K, 5.54 at 50 K, 5.64 at 100 K, 5.88 at 150 K and 6.45 at 275 K, matching Fig. 2c except below about 10 K, where data (5.98 kΩ at 2 K) flatten and the fit keeps rising. The form has no Bloch–Grüneisen term, so the name and the physical reading of α and β are not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1); Fig. 2c
- **Would settle it:** fit residuals and a fit range statement.
- **Summary:** The empirical form fits from about 10 to 275 K, not at the lowest temperatures.

### C-04: Carrier density

**Check.** The linear high-field Hall data and their temperature dependence are not shown, and no uncertainty is given (P-13, P-16). A single-band density from a stack that contains several conductors is an effective value.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.4
- **Would settle it:** Ryx(H) to 18 T at several temperatures.
- **Summary:** The Hall data behind the density are not shown.

### C-05: Butterfly magnetoresistance and Hall hysteresis

**Check.** Fig. 2a,b show butterfly Rxx(H) up to 20 K, with a weak feature at 100 K, and hysteretic Hall loops up to 100 K, with fits overlaid on the data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The loops are plainly shown.

### C-06: HLN weak localization

**Claim (verbatim).** "the negative magnetoresistance M R ≡ [Rxx (H) − Rxx (0)]/Rxx (0)] is well characterized by the Hikami–Larkin–Nagaoka (HLN) model [33] with α = 1/2 corresponding to weak localization" (p.4)

**Internal evidence.** The overlaid fit follows the data. Gxx is defined as Rxx/(Rxx² + Ryx²) from device resistance, not sheet resistance; for a 10 × 30 µm bar the factor L/W (up to 3, if 30 µm is the voltage-probe spacing) enters any comparison with the prefactor e²/2π²ħ. Fig. 2's caption calls the same fit "weak antilocalization".

**Literature.** HLN is standard; ref. [34] was not opened.

**Alternatives.** Spin-disorder scattering also gives negative magnetoresistance.

**Standard practice.** Fit in sheet conductance with stated prefactor and range (P-4).

**Strongest reading.** An HLN-type form describes the background.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (2); Fig. 2 caption
- **Would settle it:** fit parameters in sheet units.
- **Summary:** The fit follows the data, but uses device rather than sheet conductance and the caption says antilocalization.

### C-07: Two components assigned to MBAT and BAT/MnTe

**Claim (verbatim).** "the hysteretic anomalous Hall resistance RAHE (H) is consistent with a two-component AHE originating from MBAT and BAT/MnTe." (p.4)

**Internal evidence.** Two switching steps are clear at 2 and 10 K (Fig. 2b). Nothing ties either step to a particular layer. The high-coercivity component (0.72 T at 2 K, 0.13 T at 100 K, gone by 150 K) is assigned to BAT/MnTe and the low one to MBAT.

**Literature.** Cr2Te3 thin films, here the buffer, are ferromagnets with perpendicular anisotropy, TC ≈ 180 K, coercive field 0.76 T at 2 K (24-unit-cell film) and their own anomalous Hall effect [C-003]. That resembles the component assigned to BAT/MnTe. The resemblance is not proof: the buffer here is 1 nm, thinner than the films of [C-003].

**Alternatives.** (i) AHE of the conducting Cr2Te3 buffer, directly or by proximity; (ii) two regions of different coercivity in one layer; (iii) Mn-doped (Bi,Sb)2Te3. None is tested, and the paper does not mention (i).

**Standard practice.** Films without Cr2Te3, without MnTe and without septuple layers (P-7, P-21). Methods say Bi2Te3-buffered films were grown; their Hall data would address (i).

**Strongest reading.** The film's Hall signal has two hysteretic components at 2–10 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b,d; C-003
- **Would settle it:** Hall loops of the same stack grown without Cr2Te3.
- **Summary:** The layer assignment is untested and the conducting ferromagnetic Cr2Te3 buffer is not considered.

### C-08: Meaning of Ms in Eq. (3)

**Claim (verbatim).** "Ms is the saturation magnetization, Hc is the coercive field" (p.4)

**Internal evidence.** Eq. (3) sets RAHE = (µ0/pe) Σ Ms tanh[…]. µ0M/(pe) has units Ω·m, a resistivity: a thickness is missing. With t = 10 nm, an amplitude R = 6.5 Ω (half that if 6.5 Ω is the full step 2Ms, which does not change the order of magnitude) means ρ = 6.5e-8 Ω·m; with 1/(pe) = 2.7e-8 m³/C this gives M = ρ/(µ0/pe) = 1.9e6 A/m (1900 emu cm^-3), far above what the PNR shows anywhere near the interface.

**Literature.** The anomalous Hall coefficient is not in general the ordinary coefficient 1/(pe).

**Alternatives.** The parameter is a fitted amplitude in ohms.

**Standard practice.** Report the amplitude as a resistance or resistivity.

**Strongest reading.** tanh steps fit the loop shape.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (3)
- **Would settle it:** define the fitted amplitude with units.
- **Summary:** Eq. (3) is dimensionally incomplete and its amplitude is not a saturation magnetization.

### C-09: Critical-exponent fit of Hc

**Check.** Solving H0[1 − (T/T*)^1/2] through the 20 K (0.53 T) and 100 K (0.125 T) points gives T* ≈ 137 K, H0 ≈ 0.86 T, consistent with the other points. The description is good; a coercive field is not an order parameter, so "critical exponent" has no basis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Would settle it:** fitted parameters with uncertainties.
- **Summary:** The empirical form fits, but is not evidence of critical behaviour.

### C-10: Peaks in χ define T*

**Claim (verbatim).** "the differential susceptibility of magnetization, χ = ∂H M (H)|H=0 is found to peak at a characteristic critical temperature T ∗ (< TN ) of ∼ 10 K and ∼ 150 K" (p.4)

**Internal evidence.** Differentiating Eq. (3) gives χ ∝ (Ms/Hm) sech²(Hc/Hm). When Hc is much larger than the step width χ is nearly zero; it jumps to Ms/Hm at the first temperature where Hc vanishes (150 K in Fig. 2d). Each "peak" is one point among zeros.

**Literature.** None needed.

**Alternatives.** The peak marks the loss of coercivity on the sampled grid (100, 150, 200 K), not a critical point.

**Standard practice.** Temperature steps fine enough to resolve a peak.

**Strongest reading.** Coercivity is lost between 100 and 150 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (3); Fig. 2d,e
- **Would settle it:** loops every 10 K from 100 to 200 K.
- **Summary:** The single-point peaks follow algebraically from the fit when coercivity vanishes.

### C-11: Interfacial TN above 200 K

**Claim (verbatim).** "with an enhanced interfacial TN exceeding 200 K, approaching that of the bulk MnTe" (Abstract)

**Internal evidence.** At 200 K there is no hysteresis (Fig. 2b and p.5), Hc = 0 already at 150 K (Fig. 2d) and ΔRAHE ≈ 0.2 Ω (Fig. 2e). A field-induced S-shaped Hall signal of about 2.7 Ω peak to peak remains, which paramagnetic, superparamagnetic or multi-carrier responses also give. Fig. 2e also reports ΔRAHE ≈ 5.5 Ω at 150 K, where Fig. 2d gives Hc = 0. The text calls ΔRAHE a remanent resistance and the caption calls it the magnitude of the effect; a remanence with no coercivity would need explanation. No transition temperature is extracted. "Néel temperature" is not what an AHE loop measures. The switching at 200 K (Fig. 4) is treated under E-05.

**Literature.** Ref. [20]'s system shows interfacial effects, but its text opened here gives no such ordering temperature [C-001].

**Alternatives.** Cr2Te3, with TC ≈ 180 K [C-003], has the observed temperature scale.

**Standard practice.** Remanence or order parameter against T on the interface alone, with controls (P-9, P-21).

**Strongest reading.** Some hysteretic Hall response of the film persists to at least 100 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2b,d,e; p.5; C-003
- **Would settle it:** layer-sensitive magnetometry (XMCD or PNR with error bands) against temperature on a buffer-free film.
- **Summary:** No hysteresis or remanence at 200 K, no extracted transition temperature, and the buffer is not excluded.

### C-12: MBAT mediates the exchange field

**Claim (verbatim).** "above its own Néel temperature TN ∼ 20 K, Mn(Bi,Sb)2Te4 mediates the exchange field leading to an anomalous Hall effect at the (Bi,Sb)2Te3/MnTe interface" (Abstract)

**Internal evidence.** No film without septuple layers is measured, so no effect of them can be isolated. The paper's own introduction reports AHE in BAT/MnTe without them. The simulation is a ground-state model with a different stacking, which the paper says "is not intended to capture the exact stacking and transport properties of the measured device". PNR shows no moment in the MBAT region (B-02), and the septuple layers themselves are in doubt (A-01).

**Literature.** BAT/MnTe shows proximity Hall effects without MnBi2Te4 layers [C-001].

**Alternatives.** Direct MnTe/BAT proximity; Mn-doped BAT; Cr2Te3 buffer (C-07).

**Standard practice.** Paired growths with and without septuple layers (P-7, P-8).

**Strongest reading.** The film shows an anomalous Hall effect well above the bulk MnBi2Te4 TN.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 1–3; C-001
- **Would settle it:** the same Hall measurement on a matched film without Mn(Bi,Sb)2Te4.
- **Summary:** No measurement varies the septuple layers, so mediation by them is not tested.

### C-13: Earlier AHE below 240 K

**Claim (verbatim).** "Earlier work on BAT/MnTe bilayers has shown anomalous Hall effect (AHE) below 240 K, displaying proximitized OOP magnetic moments [20], but without the important exchange-coupled MBAT layers." (p.2)

**Internal evidence.** Citation only.

**Literature.** The main text of [20] reports anomalous and geometric Hall effects in (Bi,Sb)2Te3/MnTe (on a CrSe buffer), with a sign change near 12 K and a geometric term up to about 20 K; "240" does not appear [C-001]. Its supplement and figure axes were not read.

**Alternatives.** Another paper may be meant.

**Standard practice.** Cite the source that states the number.

**Strongest reading.** Earlier work saw AHE in BAT/MnTe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** the figure or passage in [20] giving 240 K.
- **Summary:** Ref. [20] supports AHE in BAT/MnTe; its text does not state the 240 K limit.

### C-14: Repeatability and in-plane consistency

**Check.** Figs. S6 and S7 were not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S6, S7 not supplied
- **Would settle it:** the two figures.
- **Summary:** Evidence is only in unavailable supplementary material.

## Group C summary
- Verdicts: 1 Supported, 5 Partially Supported, 5 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-07, C-11, C-12
- Registry changes made in this phase: none
