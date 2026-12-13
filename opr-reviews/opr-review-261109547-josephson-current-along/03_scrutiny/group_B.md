# Group B: Josephson transport observations

Re-read: Sec. III (pp. 3-5), Figs. 3, 4, 5 (Figs. 3 and 5 rendered at 200-220 dpi), Fig. 6.

Values read from the figures and used below: Fig. 3a (dilution refrigerator, 30 mK-1.2 K): zero-resistance state to about ±0.18-0.2 mA; the unshifted 30 mK curve has dV/dI of about 9-10 Ω at high bias. Fig. 3b (1.4-11.3 K): at 1.4 K the zero-resistance state extends to about ±0.08 mA; dV/dI of about 18 Ω at high bias; about 29 Ω at 11.3 K. Fig. 5 (1.4 K): smoothed Ic(0) about 50 µA (normal-field sweep) and about 80 µA (parallel-field sweep).

### B-01: Well-developed Josephson effect across 2 µm

**Claim (verbatim).** "We demonstrate well developed Josephson effect for 2 µm distance between the niobium contacts on the Ti2MnAl surface." (Abstract)

**Internal evidence.** Fig. 3 shows a true zero-resistance state with sharp switching, resistive branches with sub-gap structure, field suppression (Fig. 4), and a field-modulated Ic (Fig. 5). Fig. 3b shows the zero-resistance state disappearing above about 3.4 K while the Nb film stays superconducting to about 9 K (Andreev-like dip at 7.3 K): a direct Nb-Nb short would remain superconducting up to the Nb Tc, so this is good evidence that the supercurrent passes through a weak link. Four-point measurement removes wiring resistance. One junction is shown; the number of devices is not stated (P-11).

Two consistency points. (1) The 1.2 K curve in Fig. 3a and the 1.4 K curve in Fig. 3b, taken in different cryostats, differ by about a factor of two in both Ic (≈0.19 vs ≈0.08 mA) and resistive dV/dI (≈9-10 vs ≈18 Ω), while their product stays near 1.5-1.8 mV; the text says devices are "stable in subsequent cooling cycles" and does not comment on this change. (2) eIcRn ≈ 1.5 mV is comparable to the Nb gap (Δ ≈ 1.76 kTc ≈ 1.4 meV for Tc = 9 K). For a diffusive long junction the scale is eIcRn ≈ 10.82 E_Th [C-010]; with L = 2 µm this needs D ≈ 0.8 m²/s (8000 cm²/s), far above typical metallic values. The product looks like that of a short junction (P-7, P-26). Rn here includes all parallel normal paths and interfaces, so this is an indicator, not a contradiction.

**Literature.** Long-range proximity supercurrents in topological materials (refs 17-23) are established in principle; the paper cites them, not opened here.

**Alternatives.** (a) Nb short or Nb debris: largely excluded by the 3.4 K vs 9 K disappearance (Fig. 3b). (b) Supercurrent over a shorter effective distance (Nb under the flake edge, flake bending into the gap, local contacts closer than 2 µm): not excluded; the IcRn scale points this way. (c) Bulk proximity through Ti2MnAl: see D-04.

**Standard practice.** Junction-length series, device count and Rn reported (P-11, P-26). Not needed for the existence of a supercurrent through Ti2MnAl; needed for "2 µm" to be the relevant length.

**Strongest reading.** A proximity-induced supercurrent flows between Nb leads separated by 2 µm through the pressed Ti2MnAl flake, with a characteristic temperature of about 3.4 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-02: Nb lead critical current 1.5-2 mA

**Check.** The value is said to come from "independent measurements" that are not shown or described. The comparison is plausible for 10 µm × 100 nm Nb leads, but the number cannot be checked.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III p. 3
- **Would settle it:** The Nb-lead V(I) curve and its geometry.

### B-03: Resonances are multiple Andreev reflection

**Claim (verbatim).** "The dV/dI(I) resistive branches demonstrate a set of resonances, which usually belong to multiple Andreev reflection59." (Sec. III, p. 3)

**Internal evidence.** Fig. 3 shows many sharp peaks in dV/dI versus current. MAR features are expected at voltages 2Δ/ne; the paper plots against current, not voltage, and does not convert or index the peaks, so the assignment is not tested. Sharp peaks at currents above Ic are also produced by switching of weak links in series or of parts of the Nb leads, and by phase-slip centres.

**Strongest reading.** The resistive branches show reproducible sub-gap structure.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** dV/dI plotted against V with peak positions compared with 2Δ/n.

### B-04: Characteristics identical at 30 mK-1.2 K

**Check.** Fig. 3a curves (shifted vertically) have the same switching current and peak positions at 30 mK, 0.2, 0.5 and 1.2 K. This holds within one cooldown; the change between Fig. 3a and Fig. 3b noted under B-01 shows the device is not identical across cryostats. Electron temperature at 30 mK is not verified (P-21), which does not matter for a temperature-independent result.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-05: Zero-resistance state suppressed near 1 T for both orientations

**Check.** Fig. 4: the zero-resistance region is gone at 1 T in both panels. Fine field steps are not shown (0.25-1 T in parallel, 1-2.5 T in normal), so "the same" field is known to within a few tenths of a tesla.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: Fast aperiodic fluctuations in Ic(B)

**Claim (verbatim).** "First of all, Ic(B) shows fast aperiodic fluctuations in Fig. 5 (a) and (b), as depicted by red color." (Sec. III, p. 4)

**Internal evidence.** The raw Ic(B) in Fig. 5 scatters point to point by up to ±20-30 µA around the smoothed curve, about half of Ic, in both orientations. That the scatter is there is plain. Whether it is a property of the device or of the measurement is the subject of B-07 and B-08. The field step is not given; by eye, the points are several mT apart (P-28).

**Alternatives.** Covered in B-08.

**Strongest reading.** Measured Ic at successive field points varies strongly and irregularly.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-07: Ic perfectly stable at fixed field

**Claim (verbatim).** "We check, that our procedure gives Ic values, which are perfectly stable at fixed magnetic field. The maximum Ic deviation over 10 curves at given magnetic field is negligible comparing to the observed fluctuations' amplitudes in Fig. 5." (Sec. III, p. 4)

**Internal evidence.** No number, no error bar, no repeat trace. Fig. 5 plots single averaged values. Nor is it said whether Ic(B) was retraced in the opposite sweep direction or after a cooldown, which is what would show that the pattern is a reproducible function of B rather than of history (P-11, P-12, P-27).

**Strongest reading.** The authors report that repeated sweeps at fixed field agree; the reader cannot check it.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 4; Fig. 5 (no error bars)
- **Would settle it:** Error bars from the 10 sweeps on Fig. 5, and two Ic(B) traces swept in opposite directions overlaid.

### B-08: Fluctuations are controlled by the field

**Claim (verbatim).** "Thus, the fast fluctuations are controlled by the external magnetic field, although they are found to be aperiodic60–62." (Sec. III, p. 4)

**Internal evidence.** Rests entirely on B-07.

**Literature.** The paper cites refs 60-62 as examples of irregular Ic(B) in junctions with multidomain ferromagnetic barriers; they were not opened in this run, and no verdict here rests on them.

**Alternatives.** (a) Undersampled interference: for a uniform 10 µm wide, 2 µm long junction in perpendicular field the Fraunhofer period is Φ0/(10 µm × 2 µm) ≈ 0.1 mT, smaller still with flux focusing by the Nb leads. Sampled every few mT, any such pattern would look like reproducible, field-controlled "aperiodic" scatter. If current flows in many channels spread over the 10 µm width (the paper's own picture, E-01), this is expected. (b) Vortex entry or flux jumps in the Nb leads, which are history-dependent; abrupt flux penetration in Nb films is documented [C-007]. (c) Changes of the magnetic domain configuration, as the paper suggests (E-06). Nothing in the paper separates these; a sweep-direction test separates (b, c) from (a), and a finer field step separates (a) from the rest.

**Standard practice.** Field step stated; up and down sweeps compared; fine-step scan over a small field window (P-27, P-28).

**Strongest reading.** Ic depends irregularly on B at the sampled points; the cause is open.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: Fig. 5; Sec. III p. 4; C-007
- **Would settle it:** An Ic(B) scan with sub-0.1 mT steps over a few mT, swept both up and down.

### B-09: Strong anisotropy of Ic(B)

**Claim (verbatim).** "The measured critical current dependence on the magnetic field Ic(B) shows strong anisotropy for two magnetic field orientations in respect to the Nb-Ti2MnAl-Nb junction plane." (Abstract)

**Internal evidence.** Figs. 5 and 6 show different shapes: in normal field a plateau with large oscillations within ±0.4 T and a sharp drop near ±0.5 T; in parallel field a peaked decay over about ±1.4 T. The shapes differ clearly. The overall field scale of suppression is similar (0.5 T vs about 1 T, and the zero-resistance state disappears near 1 T in both, B-05), so the anisotropy is one of shape more than of scale. For a planar junction of these dimensions, a strong scale anisotropy (sub-mT vs tesla) would be the ordinary expectation; its near absence is itself notable (see E-01).

**Strongest reading.** Ic(B) has qualitatively different shapes in the two orientations, with comparable field scales.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-10: Standard Fraunhofer-like pattern in parallel field

**Claim (verbatim).** "For the parallel magnetic field, one can see standard Fraunhofer-like Ic(B) suppression pattern." (Abstract)

**Internal evidence.** The smoothed curve in Fig. 5b has a central maximum and a decay with weak side features at about ±0.85 T (minima) and ±1.1 T (maxima). A standard Fraunhofer pattern has zeros at multiples of one period and a central lobe twice as wide as the side lobes. Here (i) minima stay at about 0.3 Ic(0), not near zero; (ii) the first clear minima at about ±0.85 T would make the period about 0.85 T, yet the paper extracts 0.25 T from shallow dips inside the central lobe (C-01); the two readings cannot both be Fraunhofer periods; (iii) the in-plane field direction relative to the current is not given (P-25); (iv) the pattern appears only after an unstated smoothing (P-2, P-10).

**Literature.** Cuevas and Bergeret [C-009] (paper's ref 63) show that in diffusive SNS junctions the Fraunhofer pattern holds for junctions wide compared with the magnetic length, and that the critical current decays monotonically when the width is smaller. For parallel field the relevant width is the thickness of the current-carrying layer, which the paper puts at a few nm (C-03), far below the magnetic length sqrt(Φ0/B) ≈ 90 nm at 0.25 T; the cited theory then predicts a monotonic decay, not Fraunhofer lobes.

**Alternatives.** A central peak with lifted minima arises from non-uniform current distributions, from pair breaking in the leads or the interface, or from averaging over several channels of different area.

**Strongest reading.** In parallel field the smoothed Ic(B) is peaked at zero and decays over about 1 T, with weak side structure.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b, Fig. 6; C-009
- **Would settle it:** The in-plane field direction stated and the raw (unsmoothed, error-barred) pattern fitted with a Fraunhofer form, with the residuals shown.

### B-11: Slow decrease within ±0.4 T and abrupt drop in normal field

**Check.** Fig. 5a and Fig. 6 (blue) show exactly this: smoothed Ic stays between about 0.6 and 1.15 of Ic(0) to ±0.4 T and falls to about 0.35 by ±0.5 T. The observation stands as written; its meaning is E-01.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-06, B-09, B-10, B-11 (C-03, E-01, E-04, E-07)
- Registry changes made in this phase: none
