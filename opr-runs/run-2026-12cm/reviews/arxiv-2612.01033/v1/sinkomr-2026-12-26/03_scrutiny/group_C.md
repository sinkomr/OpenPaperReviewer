# Group C: AC susceptibility and spin-glass identification

### C-01: Frequency shift of the AC peak

**Claim (verbatim).** "the AC susceptibility reveals a pronounced frequency-dependent shift of the characteristic peak anomaly" (Abstract; p. 3, Fig. 2d: "exhibits a well-defined peak that grows in intensity and shifts upward in temperature")

**Internal evidence.** Maxima read from the vector curves of Fig. 2d: 31.0 K (250 Hz), 28.3 K (500 Hz), 28.7 K (750 Hz), 29.0 K (900 Hz). Only the last three rise, by 0.7 K in total. Fig. 2f instead plots 28.30 K for 250 Hz, 2.7 K below the maximum of the plotted curve. The 250 Hz maximum is very weak and sits on a sloping background, so its position is poorly defined. The χ″ minima (Fig. 2e) do rise in order: 31.4, 32.1, 33.5, 35.4 K.

**Literature.** No outside source bears on it beyond those in the basis.

**Alternatives.** A frequency-proportional instrumental background or phase error changes the shape and position of a weak peak.

**Standard practice.** The frequency range is 250–900 Hz, 0.56 decade (P-14).

**Strongest reading.** The χ″ extremum, and the χ′ maxima from 500 to 900 Hz, move to higher temperature with frequency.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d–f (vector paths)
- **Would settle it:** Background-subtracted χ′ and χ″ over at least three decades of frequency, with peak positions and uncertainties.
- **Summary:** The χ′ maxima do not rise monotonically with frequency; the 250 Hz maximum is the highest.

### C-02: χ″ minimum

**Check.** As a description of the plotted curves this holds. The negative sign, the missing units and the unstated background are treated under C-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Summary:** The plotted minima deepen and move from 31.4 to 35.4 K.

### C-03: Spin-glass identification

**Claim (verbatim).** "both of which confirm the presence of a spin-glassy phase below Tf ." (Abstract; also p. 3 "hallmarks of spin glass formation" and p. 6)

**Internal evidence.** χ′ (no units) is negative, about −2×10⁻⁷ at 2 K, for all frequencies, and its peak height above the near-zero high-temperature value grows from about 0.03 to 1.8 (×10⁻⁷) between 250 and 900 Hz, a factor of about 60. χ″ is negative and grows with frequency. No empty-holder measurement, phase correction or background subtraction is described. The DC cusp appears in ZFC and FC, with χc falling below Tf (Fig. 2b), and specific heat shows a small sharp shoulder near Tf (Fig. 4d).

**Literature.** A spin glass shows a susceptibility cusp whose position depends on frequency, slow relaxation and aging, and no sharp specific-heat anomaly [C-004]; a study of IrMnGa used diffraction, memory, relaxation and AC scaling together [C-010].

**Alternatives.** Antiferromagnetic order, with disorder giving weak irreversibility; cluster-glass freezing; an instrumental background in the AC signal. None is excluded.

**Standard practice.** Relaxation, aging or memory and a test for long-range order are absent (P-14). The claim needs them because the other data are ambiguous.

**Strongest reading.** There is a magnetic anomaly near 31 K with weak irreversibility and a frequency-dependent AC response. A spin glass is possible but has not been shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,d,e; Fig. 4d; C-004; C-010
- **Would settle it:** Aging, memory and relaxation measurements; background-corrected AC data; neutron diffraction below 31 K.
- **Summary:** The AC data show signs of an uncorrected background, and the DC cusp and specific-heat shoulder also fit long-range order.

### C-04: Spin-glass transition at 31 K

**Claim (verbatim).** "namely Co0.4Cr0.4V0.2Nb3S6, which undergoes a spin-glass transition at a freezing temperature Tf∼31 K." (Abstract; Introduction; Conclusion)

**Internal evidence.** The temperature comes from the DC cusp (31.5 K). The AC points of Fig. 2f give Tf = 28.3–29.2 K, below the DC value, whereas a freezing temperature measured at higher frequency should not lie below the quasi-static one.

**Literature.** See [C-004].

**Alternatives.** As under C-03.

**Standard practice.** Covered by the checklist items in the registry entry.

**Strongest reading.** A magnetic anomaly occurs near 31 K for H ∥ c.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Figs. 2b,d, 4d; C-004
- **Would settle it:** The tests named under C-03.
- **Summary:** A transition or anomaly near 31 K is seen; that it is a spin-glass freezing is not established.

### C-05: Mydosh parameter

**Claim (verbatim).** "we obtain C= 0.04." (p. 3, Results)

**Internal evidence.** Fig. 2f: Tf = 29.18 K at 900 Hz and 28.30 K at 250 Hz. C = 0.88 K / (28.30 K × log10(900/250) = 0.556) = 0.056. No uncertainty is given on C, and the printed formula writes log10 Δf where Δ(log10 f) is meant.

**Literature.** No outside source bears on it beyond those in the basis.

**Alternatives.** None that changes the verdict.

**Standard practice.** Covered by the checklist items in the registry entry.

**Strongest reading.** C is of order 0.05 if the Fig. 2f temperatures are right.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2f, Fig. 2d
- **Would settle it:** State the Tf values, their uncertainties and the formula with Δ(log f).
- **Summary:** The paper’s own Fig. 2f points give C ≈ 0.056, and the Fig. 2d maxima give no monotonic shift.

### C-06: C discriminates canonical from cluster glass

**Claim (verbatim).** "This value falls within the typical range for canonical spin glasses, whose C generally lies between 0.005 and 0.08 [29, 30]. In addition, our result lies outside the range anticipated for superparamagnets and cluster glasses (C = 0.1-0.28)." (p. 3, Results)

**Internal evidence.** The argument uses one number computed from 0.56 decade of frequency. The fitted τ0 of 10⁻⁵–10⁻⁶ s on p. 4 is very slow for single-spin freezing.

**Literature.** A review gives about 0.005 per decade for the canonical CuMn alloys [C-004], a tenth of the value here; [30] attributes its freezing to spin clusters [C-011].

**Alternatives.** Cluster-glass freezing.

**Standard practice.** Covered by the checklist items in the registry entry.

**Strongest reading.** The shift is much smaller than for non-interacting superparamagnets.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-004; C-011; paper: p. 4 fit parameters
- **Would settle it:** Compare τ0 and zν over a wide frequency range.
- **Summary:** C is far below superparamagnetic values but does not separate canonical from cluster glasses.

### C-07: Arrhenius energy barrier

**Claim (verbatim).** "the Arrhenius analysis yields an activation energy Ea ≈ 9.83 kJ/mol that quantifies the energy barrier for this spin-freezing process." (p. 6, Conclusion; p. 3)

**Internal evidence.** The four points reproduce Ea: slope −1183 K gives 9.83 kJ/mol. The intercept gives f0 = 3.6×10²⁰ Hz, some eight or more orders of magnitude above microscopic attempt rates of order 10⁹–10¹³ Hz. The same data fitted with Vogel–Fulcher give Ea/kB = 9.67 K, against 1183 K.

**Literature.** No outside source bears on it beyond those in the basis.

**Alternatives.** Cooperative freezing, for which Arrhenius behaviour is not expected.

**Standard practice.** Covered by the checklist items in the registry entry.

**Strongest reading.** Over 250–900 Hz the four plotted points are roughly linear in 1/Tf.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2f
- **Would settle it:** Report Vogel–Fulcher or critical-scaling parameters over several decades instead.
- **Summary:** The fit implies an attempt frequency near 4×10²⁰ Hz, so Ea is not a physical barrier.

### C-08: Vogel–Fulcher and power-law fits

**Claim (verbatim).** "The Vogel-Fulcher law fitting gives τ0 = 3.98 × 10−5s, T0 = 26.5 K and Ea kB = 9.67 K while the power-law model yields τ0 = 6.6 × 10−6s, TSG = 27.5 K, zv= 1.99." (p. 4, Results)

**Internal evidence.** Inserting the printed parameters at the Fig. 2f temperatures, with τ = 1/f, gives rates of the right order (for Vogel–Fulcher, 681 Hz at 29.18 K against 900 Hz and 117 Hz at 28.30 K against 250 Hz).

**Literature.** No outside source bears on it beyond those in the basis.

**Alternatives.** None that changes the verdict.

**Standard practice.** Covered by the checklist items in the registry entry.

**Strongest reading.** The parameters are of the order needed to describe the four points.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Supply Fig. S2 with uncertainties and the definition of τ.
- **Summary:** The fits are in missing Fig. S2; each has three parameters for four points and no uncertainties.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
