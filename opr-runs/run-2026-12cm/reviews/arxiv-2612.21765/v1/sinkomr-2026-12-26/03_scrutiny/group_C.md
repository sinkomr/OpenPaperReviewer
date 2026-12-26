# Group C: Magnetism

### C-01: effective moments

**Check.** p_eff recomputes to 4.31, 4.71, 5.08, 5.42; measured 4.31, 4.80, 4.90, 5.48. The inset slopes reproduce p_eff and Θ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed calculated moments match; measured values agree within 4 %.

### C-02: Weiss temperature rises

**Check.** Table S5 and the 1/χ slopes agree. No fit uncertainty is given, which does not affect the trend.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Θ runs from −58.5 K to 106.9 K.

### C-03: FM cluster fraction

**Claim (verbatim).** "Our estimate of the fraction of FM clusters (fFM ) is 18.7, 31.3, 8.6, and 4.7 % for x = 0.05, 0.10, 0.15, and 0.20, respectively" (p. 3; SM Table S6)

**Internal evidence.** The table arithmetic recomputes. It subtracts a fully aligned free Gd moment (7x µB) parallel to the Mn moment. With the opposite sign, (M_sat + 7x)/(3 + x) gives 42, 76, 75 and 92 % (calculation). Neither treats canting or the slope still present in M(H) at 70 kOe.

**Literature.** Gd moments couple antiferromagnetically to Mn in La1−xGdxMnO3 [C-010] and in the model for Gd1−xCaxMnO3 [C-011]; neither is this composition.

**Alternatives.** Ferrimagnetic alignment, canted antiferromagnetism and unsaturated moments all change the estimate.

**Standard practice.** The Gd–Mn coupling needs to be measured or bounded (P-24).

**Strongest reading.** The measured saturation moments are far below full ferromagnetic alignment; the fraction is not determined. The paper calls the estimate crude.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Table S6; C-010; C-011
- **Would settle it:** Element-specific magnetisation (XMCD at Mn and Gd) or neutron diffraction.
- **Summary:** The values assume Gd moments parallel to Mn; antiparallel coupling would give about 42, 76, 75 and 92 %.

### C-04: FM transition for x ≤ 0.15

**Check.** Fig. 5(a–c) shows the χ′ peak, finite χ″ and third harmonic, and Fig. 4 shows hysteresis. The volume fraction is judged under C-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** χ′, χ″, third harmonic and M(H) hysteresis agree on a ferromagnetic component.

### C-05: AFM transition near 160 K

**Claim (verbatim).** "around 160 K in Fig. 5(d) exhibits essential features of the AFM transition [33, 34]: a maximum in the real part χ′ac , zero imaginary part χ′′ac , and zero third harmonic χac,3rd (top inset). We associate this AFM transition with the formation of the AFM clusters" (p. 3–4, Fig. 5(d))

**Internal evidence.** The broad maxima are near 148 K (cooling) and 156 K (warming), not 160 K (read from Fig. 5(d), ±2 K). Zero χ″ and third harmonic exclude a net moment; they do not show antiferromagnetic order.

**Literature.** In Nd0.5Ca0.5MnO3 the susceptibility looks antiferromagnetic between T_CO and T_N while neutrons find no magnetic order [C-009].

**Alternatives.** Suppression of ferromagnetic correlations by charge or orbital ordering produces a susceptibility maximum. Nothing in the paper excludes it.

**Standard practice.** AFM order is established with neutrons or a local probe (P-23).

**Strongest reading.** Ferromagnetic correlations are cut off near 150 K with a broad, lossless maximum.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(d); C-009
- **Would settle it:** Neutron diffraction on x = 0.20 through 100–170 K.
- **Summary:** A broad χ′ maximum without loss or harmonic also occurs without long- or short-range AFM order setting in.

### C-06: first AFM-like ac signature

**Claim (verbatim).** "This is the first case where ac susceptibility and its third harmonic provide an unambiguous AFM-like signature in a CO manganite" (p. 4)

**Internal evidence.** Asserted without a survey. The evidence is a null in χ″ and the third harmonic.

**Literature.** No survey of earlier ac work is cited.

**Alternatives.** A paramagnet with changing correlations gives the same nulls.

**Standard practice.** Priority claims need a survey.

**Strongest reading.** The data show a broad lossless maximum.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 5(d)
- **Would settle it:** Remove the priority wording or document a literature search and confirm the order independently.
- **Summary:** The signature is the absence of loss and harmonic, which is not unambiguous; priority is not demonstrated.

### C-07: spin-glass-like characteristics

**Claim (verbatim).** "The additional feature around 140 K for x = 0.20 in Fig. 5(d) shows characteristics of the spin-glass transition" (p. 4, Fig. 5(d))

**Internal evidence.** The χ′ and χ″ peaks and a negative third harmonic are shown. Against a glass: the χ′ peak height is about 1.85 on cooling and 0.65 on warming; the dc FC curve falls below its 136 K peak (Fig. 3) and does not level off; the frequency shift is at the reading limit (C-08).

**Literature.** A frequency-dependent peak temperature is the usual test; spin glasses give ΔTf/(Tf Δln ω) of about 0.001–0.08 [C-005].

**Alternatives.** A first-order or canted-ferromagnetic transition of a minority phase, with domain dynamics, gives loss, harmonics and hysteresis. It is not excluded.

**Standard practice.** Glassiness normally needs a scaling or relaxation test (P-22).

**Strongest reading.** A minority ferromagnetic-like anomaly with strong thermal hysteresis occurs near 137 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(d); Fig. 3; C-005
- **Would settle it:** Aging, memory and relaxation measurements, and ac data over several decades of frequency.
- **Summary:** A χ′/χ″ peak and harmonic exist, but hysteresis, the FC curve and a marginal frequency shift do not establish glassiness.

### C-08: frequency shift 0.002

**Claim (verbatim).** "we estimate a relative freezing-temperature shift ∆Tf /|Tf ∆log(2πf )| ≈ 0.002, which is much smaller than typical values for canonical spin glasses" (p. 4, Fig. 5(d) inset)

**Internal evidence.** Marker temperatures read from the inset at 28, 231, 777 Hz: 137.65, 137.74, 137.81 K (±0.05 K). ΔTf = 0.16 ± 0.07 K. Δlog10 = 1.443 and Δln = 3.32. ΔTf/(Tf Δlog) = 0.16/(137.7 × 1.443) = 8 × 10^-4; with ln, 3.4 × 10^-4. A value of 0.002 would need ΔTf ≈ 0.4 K (log10) or 0.9 K (ln).

**Literature.** The ln-based spin-glass range is about 0.001–0.08 [C-005], so the figure's value is below it.

**Alternatives.** A shift this small is what a non-glassy transition would show.

**Standard practice.** The raw Tf values are needed (P-14).

**Strongest reading.** The shift is very small, smaller than printed; the comparison 'smaller than canonical spin glasses' stands.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(d) inset; C-005
- **Would settle it:** Tabulate Tf at each frequency with uncertainties.
- **Summary:** The inset gives about 0.0008 with log10 and 0.0003 with ln, not 0.002.

### C-09: frozen FM clusters

**Claim (verbatim).** "We associate this behavior with the collective freezing of tiny randomly oriented FM clusters, consistent with the small estimated FM fraction fFM ≈ 4.7%" (p. 4)

**Internal evidence.** Offered as an association. The two inputs are judged under C-03 and C-07.

**Literature.** A shift below the spin-glass range does not point to cluster freezing [C-005].

**Alternatives.** A minority canted or ferrimagnetic phase with long-range order.

**Standard practice.** A size-sensitive probe is needed.

**Strongest reading.** A small minority phase with a net moment is plausible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03, C-07
- **Basis:** paper: Fig. 5(d); SM Table S6
- **Would settle it:** Small-angle neutron scattering or NMR for cluster size; aging tests for freezing.
- **Summary:** Neither glassy freezing nor the cluster fraction is established, and cluster size and orientation are not measured.

### C-10: AFM and CO coincide

**Claim (verbatim).** "the AFM transition in Ca1−x Gdx MnO3 (x = 0.20) occurs at the same temperature as the CO transition [Figs. 2 and 5(d)], which is in line with the most recent neutron diffraction study" (p. 4)

**Internal evidence.** The data show features near 145–155 K in both ρ and χ.

**Literature.** Ref. [36] is on La1−xCaxMnO3 with 0.51 ≤ x ≤ 0.69 [C-004, record and search summary only], which is not the same electron count; whether it reports coincident temperatures could not be checked.

**Alternatives.** One transition (for instance orbital order) can produce both features.

**Standard practice.** Needs neutrons.

**Strongest reading.** The resistive and susceptibility features occur at similar temperatures.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-02, C-05
- **Basis:** paper: Figs. 2, 5(d); C-004
- **Would settle it:** Neutron diffraction on this sample.
- **Summary:** Neither order is identified independently; the cited neutron study covers a different composition range.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-09
- Registry changes made in this phase: none
