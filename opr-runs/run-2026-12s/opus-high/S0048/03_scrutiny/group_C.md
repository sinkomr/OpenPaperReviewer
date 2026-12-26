# Group C: Transport and photoconductivity

Passages re-read: p. 3 (resistance and photoconductivity methods), pp. 9–10 (Sec. 3C), p. 15 (Discussion); Fig. 4(a,b) cropped at 300 dpi; Fig. S7(a–d).

### C-01: Semiconducting resistance

**Check.** R rises on cooling from 2.6 MΩ (≈ 272 K) to 13.6 MΩ (45 K), as for a semiconductor. Recomputed (Phase 5, M-6): the slope between 272 and 150 K gives an activation energy of ≈ 34 meV, far below the ≈ 1.3–1.5 eV optical gap [30, as quoted], so conduction is extrinsic (defect or impurity states). That is still semiconducting behaviour.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Summary:** Resistance increases on cooling; the ≈ 34 meV activation shows extrinsic semiconducting conduction.

### C-02: Resistance anomalies at T* and TN

**Claim (verbatim).** "However, it shows two anomalies: one at T*, below which it showed a sudden rise and the second one at TN, below which the resistance becomes temperature-independent." (p. 9; Fig. 4a)

**Internal evidence.** Fig. 4(a) shows a plateau (dR/dT ≈ 0) at 8.6 MΩ between ≈ 115 and 150 K, a roughly linear rise from ≈ 115 to ≈ 45 K, and a flat 13.6 MΩ below ≈ 45 K. The T* line is drawn at ≈ 133 K, not 120 K, and the Raman onset is ≈ 90–100 K (B-03). The rise below the plateau is gradual, not "sudden". The data come from one cooling sweep on one sample. Geometry, contacts, dimensions and resistivity are not given, and no heating sweep or I–V linearity check is shown (P-5, P-17). Data end at ≈ 272 K, although the methods say 300 K. Recomputed: between 115 and 50 K the slope corresponds to only ≈ 3.5 meV; R changes by a factor ≈ 5 over 272–45 K, against ≈ 10⁹ expected for intrinsic conduction across a 1.3 eV gap between 272 and 150 K alone.

**Literature.** No outside source on CrPS₄ transport was opened.

**Alternatives.** (1) A parallel conduction path or an instrumental limit gives a temperature-independent R below 45 K; nothing tests it. (2) A plateau on a single cooling sweep can come from a thermal lag or a change of temperature-control regime; a heating sweep would test this. (3) Extrinsic hopping conduction can change slope without any lattice change.

**Standard practice.** Several samples or contact configurations, cooling and heating sweeps, I–V linearity at a few temperatures, and resistivity with geometry (P-5, P-8, P-17).

**Strongest reading.** On one cooling sweep the four-probe resistance of one sample has a plateau at ≈ 115–150 K and becomes flat below ≈ 45 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); p. 3
- **Would settle it:** cooling and heating R(T) on a second sample with stated geometry, showing the plateau at the same temperature.
- **Summary:** A plateau at ≈ 115–150 K and a flat region below 45 K are visible on one sweep; "sudden" and the placement at T* are not.

### C-03: Photoconductivity drops suddenly around T*

**Claim (verbatim).** "The photoconductivity with temperature also shows a sudden drop around T*" (p. 15; p. 9 "The photoconductivity shows anomalies across T* and TN"; Fig. 4b)

**Internal evidence.** Fig. 4(b) has 12 points (5, 10, 20, 30, 40, 50, 70, 100, 150, 200, 250, 300 K) joined by a spline. The photocurrent has a broad maximum at 150–200 K (4.6 × 10⁻⁵ A) and falls through 3.1 × 10⁻⁵ (100 K) and 1.9 × 10⁻⁵ (70 K) to 1.45 × 10⁻⁵ A (40–50 K). There is no point between 100 and 150 K, so no sudden change near 120 K can be resolved; the T* line is drawn at ≈ 148 K. The I–V curves (Fig. S7) are strongly non-linear in a two-probe geometry, so contact barriers enter the current. A 2 mW laser can warm the sample. One sample, one sweep (P-17).

**Alternatives.** A smooth decrease of photocurrent on cooling is the ordinary behaviour of thermally activated trap release or contact-limited photoconduction. Bolometric contributions are not excluded.

**Standard practice.** Four-probe or ohmic contacts, power dependence, finer temperature steps through 100–150 K (P-8, P-15).

**Strongest reading.** The photocurrent at −10 V falls by ≈ 2.4× between 150 and 70 K after a broad maximum at 150–200 K; neither a sudden drop nor its location at T* is resolved.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); Fig. S7
- **Would settle it:** photocurrent measured every 5 K from 90 to 160 K with ohmic contacts and stated laser power density.
- **Summary:** The photocurrent decreases smoothly below a 150–200 K maximum; the sparse points cannot show a sudden drop at T*.

### C-04: Octahedral distortion changes hopping and transport

**Claim (verbatim).** "The octahedral distortion changes the Cr-S-Cr bond length and angle, which modify the electron hopping strength and hence the electron transport." (p. 15)

**Internal evidence.** No bond lengths or angles are measured; the CrS₆ distortion itself is not established (B-07). The transport is extrinsic (C-01), so it need not track Cr–S–Cr hopping. No estimate links a bond change to the size of the anomaly.

**Strongest reading.** A plausible mechanism, not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: p. 15; Fig. 4(a)
- **Would settle it:** temperature-dependent bond geometry together with a transport model that predicts the plateau's size.
- **Summary:** Asserted without any measurement of bond geometry or a link to the extrinsic transport.

### C-05: Reduced spin scattering makes R flat below TN

**Claim (verbatim).** "the long-range spin ordering reduces spin dependent scattering, which is reflected in a decrease in the slope of resistance as a function of temperature below TN, making it almost T-independent." (p. 15)

**Internal evidence.** In a material whose resistance is set by thermally activated carriers (C-01), less spin scattering lowers R but does not cancel a falling carrier density, so it does not by itself give R independent of T. The flat value is 13.6 MΩ at 0.1 μA (1.4 V). No magnetoresistance or field dependence is shown.

**Alternatives.** A parallel leakage path or measurement limit near 14 MΩ: not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 4(a); p. 15
- **Would settle it:** R(T, H) below 50 K, and R at 4 K measured with several currents and a second contact set.
- **Summary:** The mechanism is not tested, and a parallel conduction path or instrumental limit is not excluded.

### C-06: Photoconductivity change from octahedral distortion

**Claim (verbatim).** "indicating a modification of the electronic structural environment due to octahedral distortion." (p. 15)

**Check.** It rests on C-03, which does not resolve an anomaly at T*, and on B-07, which does not establish a CrS₆ distortion. Trap kinetics and contact effects are not excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-03, B-07
- **Basis:** paper: Fig. 4(b); p. 15
- **Would settle it:** a photocurrent anomaly resolved at the same temperature as an independently measured bond-geometry change.
- **Summary:** An interpretation resting on an unresolved photocurrent feature and an unestablished distortion.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
