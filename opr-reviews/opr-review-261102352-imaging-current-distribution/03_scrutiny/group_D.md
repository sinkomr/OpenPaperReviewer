# Group D: Meander TES, transport and diamagnetic response

Re-read for this group: p3–4; Figs. 3, 4a–d, S4, S10. Fig. 3b was rendered at 300 dpi and read by pixel position as for Fig. 1b. Sources: C-001, C-002, C-005.

### D-01: Meander transport Tc ∼ 78.5 mK

**Claim (verbatim).** See registry. (p3)

**Internal evidence.** No R(T) curve, criterion or current is given in this paper (P-24). Fig. S10 is consistent with the value: at 81.6 mK the DR covers only the lead-adjacent bilayer and does not connect the leads; at 73.2 mK the meander is diamagnetic along its length.

**Literature.** C-005 shows the meander's transport curve (its Fig. 4d) and says the temperature at which the DR first connects the leads "coincides closely with the onset of finite voltage". It does not quote 78.5 mK in its text. Its image series includes 77.0 mK and 73.5 mK panels.

**Alternatives.** The value depends on the measurement current (C-001).

**Standard practice.** A routine value; criterion and current should be stated.

**Strongest reading.** As written, consistent with the DR temperature series here and in C-005.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S10; C-005

### D-02: Lower Tc due to Au-finger inverse proximity and the current distribution

**Claim (verbatim).** "This reduction arises from the additional inverse proximity effect from the Au fingers and the current distribution in the meander." (p3)

**Internal evidence.** No measurement in this paper isolates either cause. The Tc reduction (98.5 → 78.5 mK) is a comparison between two devices that differ in several ways at once: finger presence, bank width (1 vs 5 µm), lead-to-lead path length (a few tens of µm for the square, a meander path several times longer) and area.

**Literature.** The Au-finger part is supported: C-002 found that added Au structures lower the transition, with shifts scaling "approximately as the inverse square of the in-plane N-structure separation distance"; C-005 reports that "Tcχ for much of the meander device is well below Tc0 due to the inverse proximity effect from the Au fingers". Neither source addresses a contribution from "the current distribution". C-001 shows that Tc of Mo/Au TESs depends on lead separation (it "scales as 1/L²"), so the meander's much longer lead-to-lead path alone would remove most of the longitudinal enhancement that lifts the square to 98.5 mK, above Tc0 = 92.8 mK.

**Alternatives.** Loss of the longitudinal-proximity enhancement because of the longer path; wider (5 µm) banks; both are ordinary explanations the paper does not mention. The drop below Tc0 does need a suppressing mechanism, for which the fingers are the natural candidate (C-005).

**Standard practice.** Attribution between several geometric changes needs either a modelled comparison (C-005 has a GL model of both devices) or devices varying one feature at a time.

**Strongest reading.** The meander's Tc is lower than the square's and below Tc0; inverse proximity from the Au fingers is a supported cause of the suppression below Tc0 (C-005). The role of "the current distribution" is not shown, and the longer lead-to-lead path is an unmentioned contributor to the difference from the square.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p3; C-001; C-002; C-005
- **Would settle it:** the GL model of C-005 run with and without fingers (and with the square's lead spacing), or Tc measured on meanders with and without fingers.

### D-03: Lower critical current than the square device "despite" larger area

**Claim (verbatim).** See registry. (p3)

**Internal evidence.** The observation is in the data: the meander's up-sweep switches at about 3.1 mA (Fig. 3b), below about 3.7 mA for the square (Fig. 1b). The framing is not. In the meander the current does not spread over the 100 µm × 100 µm area: at 0 %Rn it is "primarily confined to the bilayer meander" (E-01, Fig. 4i), a strip roughly 10–20 µm wide judging from Figs. 3a and 4a, against the 50 µm wide square. So the meander's current density at a given current is higher, not lower, and a lower switching current is expected. The bath temperatures also differ relative to Tc (62/78.5 ≈ 0.79 against 86/98.5 ≈ 0.87), which does favour a higher Ic for the meander, as the paper says. The switching current of a self-heating, membrane-isolated device also depends on thermal runaway, not only on the film's critical current (P-25).

**Literature.** Not needed.

**Alternatives.** Narrow strip width, long weak-link length (C-001: critical current falls exponentially with length), Au-finger inverse proximity.

**Standard practice.** Comparing critical currents across geometries needs the current-carrying cross-section and a stated criterion.

**Strongest reading.** The meander switches at ∼3.1 mA, lower than the square's ∼3.7 mA, even though it sits at a lower reduced temperature. The suggestion that its larger area should lower the current density does not hold, because its current flows in a narrow meander strip.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1b, 3b, 4i; C-001
- **Would settle it:** the meander strip width and the switching current expressed as a sheet current density for both devices.

### D-04: Bias points at 11, 40 and 68 %Rn

**Check.** Recomputed from Fig. 3b with Rs = 180 µΩ and Rn = 6.4 mΩ: at 1.85–1.95 mA, ITES ≈ 0.36–0.40 mA → 10–12 %; at 2.95–3.05 mA, ITES ≈ 0.19–0.20 mA → 39–42 %; at 4.95–5.05 mA, ITES ≈ 0.19 mA → 70–71 %. Labels agree within reading error. Rn's origin and uncertainties are not stated (P-17).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: Uniform DR along the meander, faint DR in fingers at 0 %Rn

**Claim (verbatim).** See registry. (p4)

**Internal evidence.** Figs. 4a and S4a show strong DR along the meander. The fingers show a weak response on the log scale (orange, about −10^0.5 to −10^1 Φ0/A). S2 notes that a pickup loop over a non-superconducting region "may be enhanced by adjacent regions with stronger screening". The fingers are 10 µm wide, so their centre lies 5 µm from the bilayer, comparable to the field-coil radius (3.0–6.0 µm). Part of the faint finger signal can therefore be blur.

**Literature.** C-005 reports finite DR in the fingers only "once the entire MoAu bilayer meander is superconducting", at lower temperature, and Fig. 5a here shows much stronger finger DR at 20 mK. The hedged wording ("suggesting") fits the evidence at 62 mK.

**Alternatives.** Resolution blur from the adjacent bilayer, as above.

**Standard practice.** A line cut across a finger at 62 mK and 20 mK, compared with a blur model, would separate the two.

**Strongest reading.** As written (hedged); the finger response at 62 mK is weak and partly ambiguous.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a, S4a, 5a, S2 text; C-005

### D-06: Continuous path at 11 %Rn; weaker DR at 40 %Rn, especially in the leftmost segment

**Check.** Figs. 4b–c and S4b–c show this directly: a continuous dark meander at 11 %Rn; at 40 %Rn the DR is weaker overall and the left-hand connecting segments are faint.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-07: At 68 %Rn, DR only in the leads and adjacent bilayer

**Check.** Figs. 4d and S4d show strong DR only in bands along the top and bottom leads and slightly into the right-hand segments; the rest is non-diamagnetic.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-08: Finite resistance with an apparently continuous path at 11 and 40 %Rn

**Claim (verbatim).** See registry. (p4)

**Internal evidence.** At 11 %Rn the path is visibly continuous (Fig. 4b). At 40 %Rn (Fig. 4c) the leftmost segment shows only weak DR, which the paper elsewhere says "does not appear to be fully superconducting". "Apparently continuous" and "not fully superconducting" can both describe a weak but connected DR, and the paper's own suggestion (weak segments as the site of dissipation) is consistent with that. The wording is loose rather than contradictory.

**Literature.** Same mechanisms as B-09.

**Alternatives.** Resolution blur can make a sub-resolution normal gap look continuous (named by the paper). Possible probe-field perturbation (A-02).

**Standard practice.** Hedged appropriately.

**Strongest reading.** At 11 %Rn a continuous DR path coexists with finite resistance; at 40 %Rn the path is continuous only in a weak-DR sense.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4b–c, S4b–c, 3b

## Group D summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05, D-06, D-07
- Registry changes made in this phase: none
