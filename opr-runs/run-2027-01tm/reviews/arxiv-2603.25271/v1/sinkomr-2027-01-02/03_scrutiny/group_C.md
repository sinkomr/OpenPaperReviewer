# Scrutiny, group C: Magnetic orientation (XMCD)

### C-01: What XMCD measures

**Claim (verbatim).** "XMCD provides direct information on the orientation of the ordered magnetic moments" (Abstract; Sec. V)

**Internal evidence.** One beam and field direction (along c), 1.3 T. A smaller signal can mean tilt, smaller moment, incomplete saturation or a changed K-edge response.

**Literature.** The K-edge signal comes through the 4p states and "it is therefore difficult to extract absolute quantitative information" [C-008].

**Alternatives.** Moment reduction, K-edge amplitude change, domains.

**Standard practice.** A second field direction or magnitude known independently at each temperature; field loops (P-11). XES was measured only at 300 K.

**Strongest reading.** It measures the net moment projected on c in 1.3 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. V; C-008
- **Would settle it:** Angle-dependent XMCD or field loops at fixed pressure.
- **Summary:** K-edge XMCD along one axis gives a field-induced projection times an edge-dependent factor, not the orientation by itself.

### C-02: 300 K collinear phase along c

**Claim (verbatim).** "At room temperature, a collinear ferromagnetic phase with moments aligned along the c axis persists up to the structural transition." (Abstract; Sec. V, Fig. 3a, 3d)

**Internal evidence.** 300 K values stay between 1.55 and 1.98 µB to 22 GPa, then fall. The single-spectrum noise is large: equal-width windows without signal in Fig. 3a give an rms of about a quarter of the signal area (my pixel estimate). Fig. 3d shows no error bars; Fig. 2b draws about ±0.07 on the normalised values without a stated derivation.

**Literature.** Ambient-pressure easy axis along c at room temperature is reported [C-003]; 1.3 T exceeds the reported c-axis saturation field [C-003, C-005].

**Alternatives.** A field of 1.3 T can align moments that point elsewhere in zero field, so easy-axis direction under pressure is not tested.

**Standard practice.** Field dependence; collinearity needs neutrons or Mössbauer.

**Strongest reading.** Fe3Sn2 remains ferromagnetic at 300 K with a nearly unchanged field-induced c-axis signal, within large scatter, up to 22 GPa.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3d; C-008
- **Would settle it:** Field dependence of the XMCD at several pressures at 300 K.
- **Summary:** A large c-axis dichroism in 1.3 T persists to 22 GPa; collinearity and zero-field orientation are not measured.

### C-03: Sharp collapse near 20 GPa

**Claim (verbatim).** "At around 20 GPa, the XMCD intensity collapses sharply." (Sec. V, Fig. 3d)

**Internal evidence.** 1.69 µB at 22 GPa, 0.55 at 24 GPa, 0.24 at 30 GPa.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Quote the bracket.

**Strongest reading.** A sharp drop between 22 and 24 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d; paper: Fig. 2b
- **Would settle it:** State the bracket 22–24 GPa.
- **Summary:** The collapse is between 22 and 24 GPa; the signal at 22 GPa is 86% of ambient.

### C-04: Ambient low-temperature tilt

**Check.** No reference is attached to the sentence. Opened sources report a reorientation from c towards the ab plane on cooling [C-003, C-004]. This is a zero- or low-field statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003; C-004
- **Summary:** Ambient-pressure literature reports moments turned to the ab plane at low temperature in low field.

### C-05: Tilt causes the reduced 30 K signal

**Claim (verbatim).** "In our XMCD geometry, this results in a reduced dichroic signal." (Sec. V, Fig. 3b, 3d)

**Internal evidence.** 30 K, 0 GPa reads 0.90 µB against 1.96 at 300 K (ratio 0.46). The field is 1.3 T along the c axis.

**Literature.** At 2 K full saturation along c needs about 1 T and gives 2.17 µB/Fe [C-003]; at 5 K Ms along c is about 2.1 µB/Fe [C-004]; films saturate along c near 1 T [C-005]. The saturated moment is larger at low temperature, not halved.

**Alternatives.** Misalignment, a temperature-dependent K-edge response, a normalisation or field-calibration difference between runs, or a sample-state difference. The paper tests none. Crystal shape alone does not explain it: for a thin c-normal platelet (demagnetising factor near 1), with Ms ≈ 7.4×10⁵ A/m (2.17 µB/Fe, 18 Fe in 489 Å3) and K1 ≈ −75 kJ/m3 [C-003], the field needed to saturate along c is about μ0Ms + 2|K1|/Ms ≈ 0.93 + 0.20 = 1.1 T, below 1.3 T (my estimate).

**Standard practice.** An ambient-pressure field loop at 30 K on the loaded crystals (P-3). Not reported.

**Strongest reading.** The 30 K signal is smaller than the 300 K one; the cause is not established, and a simple tilt does not account for it under 1.3 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-003; C-004; C-005; paper: Fig. 3d
- **Would settle it:** XMCD field loop to saturation at 30 K and 300 K near ambient pressure on the same loading.
- **Summary:** Along c, ambient Fe3Sn2 saturates at about 1 T or below, so a 1.3 T measurement should not see the zero-field tilt.

### C-06: Low-temperature tilted phase stable to higher pressure

**Claim (verbatim).** "At low temperature, a tilted magnetic configuration remains stable to significantly higher pressures" (Abstract; Sec. VII)

**Internal evidence.** 30 K values are near 0.57–0.81 µB from 5 to 31 GPa, 0.32 at 38 and zero at 45; at 300 K the signal is gone by 30–40 GPa. The 38 GPa area is about two to three times the noise of signal-free windows (my pixel estimate). The higher survival pressure is visible.

**Literature.** See C-05 [C-003].

**Alternatives.** The reduced value may reflect the same unexplained factor as at ambient pressure; structure at 30 K was never measured.

**Standard practice.** Low-temperature XRD and field dependence.

**Strongest reading.** Net c-axis dichroism at 30 K persists to about 31–38 GPa.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3d; C-003
- **Would settle it:** Low-temperature XRD and XMCD field loops at 30–40 GPa.
- **Summary:** A finite dichroic signal at 30 K survives to higher pressure than at 300 K; that it marks a tilted configuration is not shown.

### C-07: Signal persists to at least 33–39 GPa

**Claim (verbatim).** "Remarkably, this signal persists up to at least 33–39 GPa." (Sec. V)

**Internal evidence.** Points: 0.64 µB (31 GPa), 0.32 (38), ≈0 (45).

**Literature.** None.

**Alternatives.** None.

**Standard practice.** State the last pressure with a significant signal.

**Strongest reading.** A signal is present at 31 GPa and weakly at 38 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Would settle it:** Give the bound with its noise.
- **Summary:** Data exist at 31, 38 and 45 GPa; the 38 GPa value is already half the plateau and "at least 33–39" is not a defined bound.

### C-08: Low-temperature structural robustness

**Claim (verbatim).** "consistent with the general increase of structural transition pressures at low temperature" (Sec. V)

**Internal evidence.** Neither measurement nor citation.

**Literature.** None cited.

**Alternatives.** The transition pressure could rise, fall or be unchanged on cooling.

**Standard practice.** Cite or measure.

**Strongest reading.** None beyond a conjecture.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V
- **Would settle it:** Low-temperature XRD or a reference.
- **Summary:** No low-temperature diffraction and no reference is given for the stated general trend.

### C-09: 100 K step near 10 GPa

**Claim (verbatim).** "around 10 GPa, the XMCD amplitude decreases and stabilizes at a value comparable to that of the low-temperature tilted phase." (Sec. V, Fig. 3c, 3d)

**Internal evidence.** The three regimes are visible; only six pressures. Noise in signal-free windows of Fig. 3c is about 20–35% of the signal, and the size of the step depends on the baseline chosen. The larger peak at 1 GPa than at 17 and 25 GPa is nevertheless visible in the traces.

**Literature.** None.

**Alternatives.** Run-to-run normalisation.

**Standard practice.** Error bars.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** Values fall from 1.71 (1 GPa) through 1.20 (11) to about 0.7 (17, 25 GPa).

### C-10: Pressure stabilises the low-temperature phase at 100 K

**Claim (verbatim).** "at intermediate temperatures pressure stabilizes the low-temperature magnetic phase at the expense of the high-temperature one" (Abstract; Sec. V; Sec. VII)

**Internal evidence.** The 100 K signal at 17–25 GPa matches the 30 K one. At 100 K and ambient pressure the signal is 1.71 µB although the reorientation is already under way there at low field [C-003], which is what field-induced alignment would give.

**Literature.** [C-003].

**Alternatives.** Stronger anisotropy under pressure such that 1.3 T no longer saturates is a reasonable alternative that keeps part of the reading, but is not shown.

**Standard practice.** Field loops; temperature sweeps at fixed pressure.

**Strongest reading.** Pressure suppresses the 1.3 T c-axis response at 100 K to the level seen at 30 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; C-003
- **Would settle it:** Temperature sweeps and field loops at 15 GPa.
- **Summary:** The 100 K signal drops under pressure to the 30 K level; identifying both with one tilted phase rests on the unverified tilt reading.

### C-11: Phase diagram

**Claim (verbatim).** "uncovers a rich pressure–temperature magnetic phase diagram" (Abstract; Sec. V)

**Internal evidence.** The run-in heading "Pressure–temperature magnetic phase diagram" has no figure. Three temperatures cannot locate a boundary closely.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** A P–T plot with points and uncertainties.

**Strongest reading.** Three isotherms differ in their pressure dependence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d; paper: Sec. V
- **Would settle it:** Add the diagram with more temperatures.
- **Summary:** Three isotherms are shown; no phase diagram or boundaries are drawn.

### C-12: Conversion of dichroic area to moment

**Claim (verbatim).** "Evolution of the ferromagnetic component along the c axis deduced from the dichroic area (in green in (a-c)) and normalized to 2 µB at ambient condition (300 K and 0 GPa)" (Fig. 3 caption)

**Internal evidence.** Measured on the published image (1208 px wide), shaded pixels divided by the XAS edge step of each panel (about 51 and 47 px): mean shaded area 1.47 for 300 K (0–22 GPa) and 0.80 for 30 K (0–27 GPa), in eV of the ×500 trace; ratio 0.54. Integrals of the digitised traces give 0.52–0.70 as the baseline and window are varied. Fig. 3d gives 0.73/1.76 = 0.41. The shading starts below the level of the signal-free parts of the traces, and measured from that level the 300 K areas are about half as large. Integration limits and baseline are not stated. Fig. 2b draws error bars of about ±0.07 on the normalised 300 K values without saying how they were obtained; Fig. 3d shows none, and signal-free 5 eV windows at 300 K have an rms of about a quarter of the signal.

**Literature.** None.

**Alternatives.** The shading may be illustrative rather than the integral used, or a baseline was removed that the figure does not show.

**Standard practice.** Stated integration window, table of areas and errors (P-5).

**Strongest reading.** The ordering 30 K below 300 K holds; its size and the absolute areas depend on an unstated baseline. The text draws only qualitative comparisons and quotes no moment value, so a stated integration rule and errors would leave the conclusions as written.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-d
- **Would settle it:** Release spectra and the integration script, with areas and errors.
- **Summary:** The 30 K/300 K area ratio measured on Fig. 3a–c is about 0.5–0.7 against 0.4 plotted; integration window, baseline and errors are not stated.

## Group C summary

- Verdicts: 2 Supported, 8 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-10
- Registry changes made in this phase: none
