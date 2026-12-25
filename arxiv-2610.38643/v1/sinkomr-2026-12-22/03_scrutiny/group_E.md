# Phase 3: Group E, Recombination, transport and interpretation

### E-01: TPV lifetime lengthens

**Claim (verbatim).** "The TPV lifetime increased from ~3.7 µs for the 1.5 h annealed device to ~5.5 µs for the 9 h annealed device, indicating slower recombination kinetics" (Results p.12, Fig. 3f)

**Internal evidence.** Single-exponential fits to the plotted points give about 6.0-6.2 and 4.6 µs, the same ordering but not the printed values. The light bias of the two traces is not stated.

**Literature.** Small-perturbation lifetimes in thin-film cells can be dominated by capacitive decay [C-009].

**Alternatives.** RC discharge with different shunt resistance or capacitance.

**Standard practice.** Matched conditions (P-15).

**Strongest reading.** The photovoltage decays more slowly in the 9 h device under the unstated conditions used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; C-009
- **Would settle it:** TPV with charge extraction at matched carrier density over a range of intensities.
- **Summary:** Longer decay shown; its attribution to recombination is not secured.

### E-02: Jsc-intensity slope rises

**Claim (verbatim).** "The JSC–P slope increased from 0.88 to 0.94, approaching ideal linearity and indicating improved carrier collection" (Results p.12, Fig. S9a)

**Internal evidence.** Digitised points give slopes of about 0.91-0.93 (1.5 h) and 0.97 (9 h). Both devices give about 9 mA cm-2 at 100% intensity, although J-V and EQE differ by a factor near 1.5; the LED (about 200 mW cm-2) spectrum differs from AM1.5G but does not obviously remove that ratio.

**Alternatives.** Different devices or degraded state in the intensity measurement.

**Standard practice.** Same devices, stated spectrum.

**Strongest reading.** The 9 h slope is somewhat closer to 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. S9a, 3c, 3e
- **Would settle it:** Raw intensity series with the fit range stated, on the same devices as Fig. 3.
- **Summary:** Plotted slopes differ, and Jsc at 100% is equal for both cells.

### E-03: Voc-intensity slope falls

**Claim (verbatim).** "the VOC–ln(I) slope decreased from 2.20 to 1.72 kT/q, consistent with a reduced contribution from trap-assisted recombination" (Results p.12, Fig. S9b)

**Internal evidence.** Plotted end points: 1.5 h from 0.154 to 0.270 V and 9 h from 0.448 to 0.557 V over a tenfold intensity range. Slope = dV/(ln 10 x 0.02569 V) = 1.96 and 1.84; fits to 20 digitised points give 1.94 and 1.84. Both curves bend: 10-48% gives about 2.2 and 2.1, 48-100% about 1.6 and 1.5. Over any common range they differ by about 0.1. The drawn dashed lines give about 1.9 and 1.76.

**Literature.** The slope reading follows standard analysis [C-012]; reference [31] is a stability review whose abstract does not mention it [C-008].

**Alternatives.** Choosing different fit ranges for the two curves.

**Standard practice.** One fit range.

**Strongest reading.** The slope changes little, about 0.1 kT/q.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S9b
- **Would settle it:** Publish the Voc(I) data and fit range, with temperature.
- **Summary:** The plotted points give about 1.94 and 1.84 kT/q.

### E-04: Impedance shows better transport

**Claim (verbatim).** "The cell with the optimal response exhibits a more favourable impedance profile, consistent with improved charge transport and reduced interfacial recombination" (Results p.13, Fig. S10)

**Internal evidence.** The optimal cell has the smallest arc (about 1500 Ω). No fit separates series, transport and recombination resistance; if the arc is mainly a recombination resistance, smaller means more recombination. The stated bias is the open-circuit voltage in the dark, which is zero. The Fig. S10a '9 h, 80 nm' arc (about 2300 Ω) matches the 1.5 h arc of Fig. S10b and not its 9 h arc.

**Literature.** Interpretation of impedance needs a model and controlled bias [C-010].

**Alternatives.** Differences in shunt resistance or capacitance.

**Standard practice.** P-16.

**Strongest reading.** Arc sizes differ between devices.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S10, SI-3; C-010
- **Would settle it:** Fit an equivalent circuit at a stated common bias and illumination, and report the resistances.
- **Summary:** No circuit model or usable bias; one panel is mislabelled.

### E-05: Smoothness and low Te0 raise collection

**Claim (verbatim).** "the smoother film surface (RMS roughness of ~6 nm) and the lower residual Te0 (0.4%) reduced recombination losses during carrier photogeneration and transport" (Results p.11)

**Internal evidence.** Only 1.5 and 9 h films have both chemistry and device data. Roughness, Se content, O binding energy, spectrum and energetics change together; the Te0 value is a surface value.

**Alternatives.** Oxidation of the surface, Se loss or a changed contact barrier.

**Standard practice.** Controls (P-3).

**Strongest reading.** Collection improves with annealing time between 1.5 and 9 h; the cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Tables S3, S6
- **Would settle it:** Vary one factor at a time, or correlate across 1.5, 6, 9 and 20 h with all quantities measured.
- **Summary:** Correlation of two conditions; many things change together.

### E-06: Chemical-state control improves performance

**Claim (verbatim).** "highlight chemical-state control as an effective route for improving the photovoltaic performance" (Abstract; conclusion)

**Internal evidence.** Longer annealing to 9 h gives a better cell (D-03); 20 h is worse again (Table S6), with no chemistry measured at 6 or 20 h.

**Alternatives.** Interface, morphology and contact effects.

**Standard practice.** P-3.

**Strongest reading.** Annealing time is an effective processing lever in this device stack.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c, S9, Tables S1-S3
- **Would settle it:** As for B-06 and E-05.
- **Summary:** Annealing helps; the chemical-state cause is not isolated.

### E-07: TeOx:Se is a viable absorber

**Claim (verbatim).** "These results establish selenium-alloyed TeOx as a viable oxide-derived absorber for thin-film photovoltaics" (Abstract; conclusion)

**Internal evidence.** Voc, EQE and intensity data show a working photovoltaic effect. The demonstrated efficiency is about 1.1% (D-04), with near-linear J-V, one device per condition and no stability data.

**Alternatives.** Part of the photocurrent may arise from Te-rich regions, so 'oxide-derived' need not mean an oxide absorber.

**Standard practice.** Statistics and stability.

**Strongest reading.** Films made this way act as a weak photovoltaic absorber.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c-e
- **Would settle it:** Reproducible device statistics, a film-only absorber proof (thickness-dependent EQE) and stability data.
- **Summary:** Photovoltaic action is shown at about 1.1%, not 1.87%.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
