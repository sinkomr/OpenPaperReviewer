# Group C: C–V and carrier concentration

Method used for both checks: the curves of Fig. 2g were digitized from the figure image embedded in the PDF (axis calibration from the tick positions; reading about ±0.05 pF). Area 7.07×10⁻⁴ cm².

### C-01: integrated sheet charge and 15.6% reduction

**Claim (verbatim).** "Integration of the C–V curves over the bias interval from 0 to −8 V, normalized by the device area and elementary charge, yields a sheet charge density of 3.27 × 1011 cm-2 before irradiation and 2.76 × 1011 cm-2 after irradiation. This corresponds to a reduction of approximately 15.6%" (p. 5)

**Internal evidence.** (3.27 − 2.76)/3.27 = 15.6%, so the arithmetic of the two numbers is right. The curves do not give them. ∫C dV/(qA) from −8 to 0 V is 2.77×10¹¹ cm⁻² before and 2.76–2.77×10¹¹ cm⁻² after: a difference below 1%. The after-curve lies above the before-curve from −8 to about −2.75 V and below it from there to 0 V, and the two parts cancel. The curves run on to about +0.6 V. The before-curve gives the quoted 3.27×10¹¹ if integrated from −8 to about +0.55 V (3.33×10¹¹ to +0.6 V); the after-curve over −8 to +0.55 V gives 3.17×10¹¹, a 3% difference. The quoted pair is consistent with "before" integrated into forward bias and "after" integrated to 0 V.

**Literature.** Not needed.

**Alternatives.** The integral may have been made on data other than those plotted; nothing in the paper says so.

**Standard practice.** Same limits before and after, stated (P-12, P-16).

**Strongest reading.** The plotted curves show no measurable change in the charge modulated between 0 and −8 V.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2g; paper: p. 5
- **Would settle it:** the tabulated C–V data and the integration limits used for each curve.
- **Summary:** Plotted curves integrate to equal charge over 0 to −8 V.

### C-02: reduced apparent carrier concentration

**Claim (verbatim).** "a reduction in apparent carrier concentration" (Abstract)

**Internal evidence.** The inset of Fig. 2g shows lower N after irradiation at the shallowest depths (about 0.93×10¹⁵ against 1.17×10¹⁵ cm⁻³ near 500–700 nm), equal values near 1000–1100 nm and higher values after irradiation beyond that. With depth εA/C and ε_r = 10–12.4 (assumed; not stated), 0 V corresponds to 840–1040 nm before irradiation, so the region of lower N comes from forward bias, where the capacitance is not a depletion capacitance. N from the slope of 1/C² of the digitized curves (ε_r = 10) is, before/after: 1.11/1.20×10¹⁵ (0 to −0.5 V), 1.54/1.76×10¹⁵ (−0.5 to −1.5 V), 3.7/4.1×10¹⁵ (−3 to −5 V). In every reverse-bias interval the value after irradiation is the higher one; ε_r only rescales both. Compared at equal depth near 900 nm, the after value is lower by under about 10%.

**Literature.** Heavy ions do remove carriers in Ga2O3: 5×10⁶–1.3×10⁷ cm⁻¹ for 2096 MeV Ta [C-001]. At 1.3×10⁷ cm⁻² that would be 0.6–1.7×10¹⁴ cm⁻³, or 5–14% of 1.2×10¹⁵ (derived here). So a small removal is physically plausible; this C–V comparison does not show it under reverse bias.

**Alternatives.** Interface states or series resistance changing the capacitance near and above 0 V would produce the shallow difference.

**Standard practice.** Profile from reverse bias, several devices (P-16, P-14); C–V frequency and ε_r stated (P-4).

**Strongest reading.** The apparent concentration is lower after irradiation only near zero and forward bias; the data do not show a reduction in the reverse-biased drift layer.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2g and inset; C-001
- **Would settle it:** reverse-bias C–V to larger voltage on several diodes before and after, with frequency stated.
- **Summary:** Lower N appears only near zero and forward bias.

### C-03: carrier removal or compensation

**Claim (verbatim).** "Together with the carrier concentration profiles, this reduction is consistent with partial carrier removal or compensation associated with irradiation-induced defects." (p. 5)

**Internal evidence.** "This reduction" is the 15.6% of C-01, which the curves do not show, and the profiles differ in the sense claimed only near and above 0 V (C-02).

**Literature.** Removal by heavy ions is established at higher fluence [C-001].

**Alternatives.** Near-surface interface-state or contact changes.

**Standard practice.** P-6, P-16.

**Strongest reading.** Carrier removal of a few percent may occur at this fluence; these data do not establish it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Fig. 2g; C-001
- **Would settle it:** reverse-bias profiles on several diodes showing a change larger than their spread.
- **Summary:** The reduction it interprets is not in the reverse-bias data.

## Group C summary

- Verdicts: 0 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
