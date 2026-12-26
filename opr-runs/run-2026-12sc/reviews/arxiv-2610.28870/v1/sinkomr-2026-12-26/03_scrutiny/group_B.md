# Group B scrutiny: Copper plating and post-plating vertical test

### B-01: Thermal simulation predicts 10.5 MV/m

**Claim (verbatim).** "Figure 11 shows that even for less favorable circumstances – a temperature gradient over cavity of 3 K/m during cooldown, a residual magnetic field of 1 μT, and an intrinsic residual resistance of 5 nΩ – a gradient of 10.5 MV/m could be sustained" (Sec. II-C, Fig. 11, p. 5)

**Internal evidence.** The surface-resistance model, cryocooler map and contact resistances are not stated (deferred to [6], not opened). The model uses 2.4 mm rings and 5 mm copper per side; the cavity has 2.8 mm rings (Sec. II-A) and about 3.6 mm copper. Fig. 25 shows fluxgate readings of 40-130 µT, against the 1 µT assumed.

**Standard practice.** State Rs(T,B), heat-load map and interface conductances (P-7).

**Strongest reading.** Under the model's assumptions the coolers keep the cavity below 5.7 K at 10.5 MV/m.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 11; Fig. 12 text; Fig. 25
- **Would settle it:** The input list, rerun with 3.6 mm copper and the measured Rs.
- **Summary:** Model inputs are not given, the built geometry differs, and the assumed 1 µT is far below the plotted fields.

### B-02: Pulse-plated copper conducts ten times less

**Claim (verbatim).** "When testing them in a cryogenic environment, the latter was about 240 W/m/K at 4.3 K, which is about a factor of ten lower than that measured on similar samples plated at AJ Tuck Co" (Sec. II-C, p. 5)

**Internal evidence.** No data, uncertainty, sample number or residual-resistivity value is given. The comparison rests on [19].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. II-C
- **Would settle it:** κ(T) data for both plating batches.
- **Summary:** Neither sample measurement is shown; the comparison value is cited to a paper not opened.

### B-03: Partial plating reduced the cooldown pinch

**Claim (verbatim).** "Subsequent cryogenic testing of the cavity itself confirmed a reduced mechanical “pinch” during cooldown, as the frequency shift between 300 K and 4.3 K was nearly identical in the tests before and after plating." (Sec. II-C, p. 5)

**Internal evidence.** No 300 K to 4.3 K shifts for the two states are tabulated. 'Nearly identical before and after plating' supports, at most, that the partial layer added little to the thermal contraction shift. A reduction would need a comparison with a fully plated cavity, which is not given. Cooldown also followed handling that changed the frequency.

**Strongest reading.** The partial copper layer did not measurably change the cooldown frequency shift (numbers not shown).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II-C
- **Would settle it:** Both 300 K to 4.3 K shifts, and the single-cell full-cladding value on the same relative scale.
- **Summary:** An unchanged shift shows no added pinch; 'reduced' has no reference and no numbers.

### B-04: Post-plating maximum gradient and Q0

**Claim (verbatim).** "A maximum gradient of only 4.5 MV/m and Q0 of 3.5×109, which corresponds to a peak surface field of 19.4 mT." (Sec. II-C, Fig. 13, p. 5)

**Internal evidence.** Fig. 13 has decade gridlines at 10^8, 10^9 and 10^10. Its points at 4.4-4.5 MV/m lie at Q0 = 3.6-4.2×10^8. Q0 = 3.5×10^9 occurs near 3 MV/m. The gradient and 4.5 × 4.30 = 19.4 mT agree. The value is most simply an exponent slip for 3.5×10^8; the degradation is therefore larger than the text says.

**Strongest reading.** 4.5 MV/m, 19.4 mT, Q0 about 4×10^8.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 13
- **Would settle it:** Correct the exponent or the figure.
- **Summary:** Fig. 13 shows Q0 ≈ 4×10^8 at 4.5 MV/m, about nine times below the stated value.

### B-05: Degradation caused by handling deformation

**Claim (verbatim).** "Prior studies show that such mechanical deformation can damage the Nb3 Sn film [12]. Indeed, the vertical test in liquid helium at 4.3 K, figure 13, showed degraded performance" (Sec. II-C, p. 5)

**Internal evidence.** Q0 at 4 MV/m falls from about 1.1×10^10 (Fig. 9) to about 1×10^9 (Fig. 13). The frequency moved 225.3 kHz (Table I).

**Literature.** [C-003] reports degradation after room-temperature tuning of a few hundred kHz. [12] itself could not be opened.

**Alternatives.** Plating-bath contamination or a different cool-down could also raise losses; neither is discussed. The size and centre-cell localisation favour mechanical damage.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9 against Fig. 13; C-003
- **Summary:** Clear degradation after a 225 kHz handling shift, matching reported sensitivity of Nb3Sn to room-temperature strain.

### B-06: Damage localised to the centre cell

**Claim (verbatim).** "Analysis of the other passband modes, figure 14, indicated that the damage was localized to the center cell." (Sec. II-C, p. 5)

**Internal evidence.** Fig. 14 is only a field-pattern sketch; the supporting data are Fig. 15, where cells 1 and 3 reach about 44 mT in the 2π/3 mode, far above the 19.4 mT π-mode limit. The π/3 result is not shown. The elimination argument holds if the π-mode field was still flat.

**Standard practice.** Showing all three passband Q(E) curves would make this direct (P-6).

**Strongest reading.** As written, by elimination.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 13, 15
- **Summary:** The end cells reach 44 mT in the 2π/3 mode, so the 19 mT π-mode limit is not in them.

### B-07: End cells can support near 10 MV/m

**Claim (verbatim).** "Scaling the end-cell fields with respect to the forward power, figure 15, suggested that the Nb3 Sn film in the end-cells remained capable of supporting gradients near 10 MV/m." (Sec. II-C, Fig. 15, p. 5)

**Internal evidence.** Fig. 15 plots Bpk against forward power only: 44 mT (cell 1) and 43 mT (cell 3) at 47 W. 44.2/4.30 = 10.3 MV/m is a π-mode equivalent of a 2π/3 field. No Q0 is reported for this mode; the target is Q0 = 1×10^10 at 10-12 MV/m. The curve's flattening with power (14 mT at 0.4 W to 44 mT at 47 W, a factor 3.1 in field for a factor about 120 in power) indicates that losses or coupling change strongly: if the input coupling was fixed, B²/P_f ∝ Q_L² fell by about 12, so Q_L and hence Q0 fell at least about 3-fold (calculation; assumption stated).

**Alternatives.** Field can be reached at very low Q0, where it would not be usable under conduction cooling.

**Standard practice.** Q0(E) for the mode used (P-5).

**Strongest reading.** End cells sustained peak fields of 43-44 mT at 4.3 K in the 2π/3 mode.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 15
- **Would settle it:** Q0 versus field for the 2π/3 mode.
- **Summary:** The end cells reached about 44 mT, but no Q0 is given and the design target is a Q0 at gradient.

### B-08: Tc and penetration depth from frequency shift

**Claim (verbatim).** "The determined values for the critical temperature and effective penetration depth at 10K within the 95% confidence intervals are: Tc = (17.83 ± 0.02) K λ0 = (158.42 ± 2.69) nm" (Sec. II-C, Eqs. 1-6, Fig. 16, pp. 5-6)

**Internal evidence.** Eq. 2 defines Δλ = λ(T) - λ(10 K), but Eq. 4 is λ0(g(t)-1) with g = 1/sqrt(1-t^4), which is referenced to T = 0. At 10 K (t = 0.561) it gives 8.5 nm, not 0, and in Fig. 16 the fit lies above the data at low T by that amount. The 139 plotted points were read from the figure's vector paths and refitted by least squares. Eq. 4 as printed returns λ0 = 158.4 nm, Tc = 17.830 K, reproducing the paper (rms 3.9 nm). With Δλ = λ0[g(t)-g(10 K/Tc)] the result is λ0 = 186.7 nm, Tc = 17.94 K (rms 3.5 nm). With a free offset: λ0 = 174 nm, Tc = 17.89 K (rms 2.3 nm). The cited method paper [C-010] also defines Δλ relative to a starting temperature T0. λ0 is also the T = 0 parameter of Eq. 4, not a value 'at 10K'.

**Alternatives.** Unweighted fit of plotted points; the authors' weighting is not stated, but the printed form reproduces their numbers exactly.

**Standard practice.** Fit the referenced difference and quote model dependence (P-10).

**Strongest reading.** Tc ≈ 17.8-17.9 K and λ0 ≈ 160-190 nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 2, 4; Fig. 16
- **Would settle it:** Refit with the reference term.
- **Summary:** Eq. 4 omits the 10 K reference that Eq. 2 defines; restoring it moves λ0 and Tc far outside the quoted intervals.

### B-09: Frequency shift occurred mostly during cold spray

**Claim (verbatim).** "Additional room-temperature measurements suggested that most of this shift occurred during handling, particularly during the cold-spray step." (Sec. II-C, p. 5)

**Internal evidence.** Table I gives 4 K values only. The caption quotes 27 kHz for plating; no cold-spray value is given.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II-C; Table I
- **Would settle it:** Room-temperature frequencies before and after each step.
- **Summary:** The room-temperature values are not listed; only the 27 kHz plating step is quoted.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: B-05, B-07
- Registry changes made in this phase: none
