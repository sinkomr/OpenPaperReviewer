# Group B: Ensemble cavity-enhanced emission (Sample A)

### B-01: ZPL up to 121× on resonance, PSB 4.1×

**Check.** Fig. 2d, read on a 300 dpi crop: ZPL peak ≈ 0.55 ± 0.02 Mcounts on a baseline ≈ 0.005 ± 0.002 Mcounts, ratio 110 (range 80–180 given the baseline reading), consistent with 121. PSB (plotted ×10): peak 0.23, baseline 0.053, ratio 4.3, consistent with 4.1. The enhancement width follows the cavity line (SI p.8; Fig. S5). The paper notes that the off-resonance baseline comes from different emitters (those under the waveguide), so "relative to the far-detuned background" is not a same-emitter enhancement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Peak-to-baseline ratios read off Fig. 2d agree with 121× and 4.1×, as defined in the claim.

### B-02: Lifetime 167 → 121 ns (ZPL), 140 ns (PSB)

**Check.** Fig. S5 (cropped at 300 dpi): ZPL time constant far from resonance ≈ 160 ± 10 ns (scatter of the individual fits ±15 ns), minimum ≈ 122 ± 4 ns at zero detuning, β from ≈ 1.0 to ≈ 0.9. The off-resonance ensemble value in the sample's own data is therefore consistent with the literature 167 ns [15]. The PSB value falls to ≈ 145 ± 5 ns in the figure against 140 ns in the text, within the reading uncertainty. "Radiative lifetime" is a misnomer: the fitted time is the total decay time. A stretched exponential (β ≈ 0.9) is fitted without a stated instrument-response treatment (AOM rise/fall 15–20 ns), but the collection AOM opens 2τ_R after the pulse (p.3), which removes the edge.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. S5 shows the on-resonance dip and an off-resonance baseline near the literature value; "radiative" is loose wording.

### B-03: Purcell-enhanced photoluminescence in ensembles

**Claim (verbatim).** "we observe Purcell-enhanced photoluminescence" (Abstract; p.3; Sec. 4)

**Internal evidence.** Three signatures follow the cavity detuning on the same sample: (i) ZPL counts ×121 with the cavity linewidth (Fig. 2d); (ii) the ZPL decay time drops from ≈ 160 to ≈ 122 ns while the PSB time barely changes (Fig. S5, which includes the off-resonance baseline, so the comparison is made within the sample); (iii) the share of ZPL light emitted in GS1–ES1 rises from 90 % to 99.4 % (Fig. 2e). A lifetime change of the ZPL channel only, tracking the cavity line, is the standard on/off-resonance Purcell test [Crook 2020, C-005, which reports on/off-resonance lifetimes of 15.7 and 5.3 ns for a SiC colour centre]. Using Eq. (7) of the SI for the ensemble, a 160 → 122 ns change corresponds to F_P(eff) between about 7 and 70 for η_QE 0.2 to 0.02 (D = 0.25, ξ = 0.9), the same range as the count-ratio bound (≤ 38).

**Literature.** [15] gives the 167 ns site lifetime and D = 0.25 (C-001); C-005 gives the on/off-resonance method.

**Alternatives.** Count enhancement alone would also arise from more emitters being excited in the cavity field, which the paper itself says cannot be separated (SI p.8); the lifetime and branching changes are not explained by that. Heating or charge changes with the cavity tuning are not excluded by a measurement, but would not track the cavity line in the ZPL channel only.

**Standard practice.** Detuning series with lifetime on and off resonance: done for the ensemble (Fig. S5).

**Strongest reading.** In the as-grown ensemble the V ZPL emission is enhanced by the cavity through an increased emission rate and excitation, with an ensemble-averaged F_P of order 10 and an upper bound of about 38.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d–e, Fig. S5; C-005
- **Summary:** The ZPL lifetime, counts and branching all follow the cavity detuning within one sample.

### B-04: Upper bound F_P ≤ 38

**Check.** 120/3.1 = 38.7. The ratio of count increases equals (1 + F_P) times the ratio of the ZPL to PSB collection-efficiency changes between on and off resonance; because the cavity funnels ZPL light into the fibre mode much better than bulk emission is collected, that second factor is ≥ 1, so the ratio bounds F_P from above. The paper does not make this argument and states only the equal-population assumption. The 3× unexplained mismatch between the observed ZPL:PSB ratio off resonance (≈ 1) and D = 0.25 (SI p.8) does not enter a ratio of ratios.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Arithmetic is right and the bound is reasonable; the justification is only partly stated.

### B-05: 99.4 % of ZPL light in GS1–ES1

**Check.** Fig. 2e right panel (log scale, 100 pm filter steps): on resonance the GS1–ES1 bin is near 3 × 10⁵ and the other three lines are 10²–10⁴, a sum of about 1–2 % of the total, so 99.4 % is the right order but not recomputable to the stated digit from the figure. SI p.10 says "both" percentages are computed from the on-resonance spectrum, which is probably a slip. The off-resonance 90 % is of the same kind.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Order of magnitude confirmed from Fig. 2e; the exact value is not recomputable.

### B-06: TSHB linewidth of 50 MHz on microsecond timescales

**Claim (verbatim).** "transient spectral hole burning linewidths of 50 MHz on microsecond timescales" (Abstract; p.5)

**Internal evidence.** Fig. 2f (300 dpi crop): floor 0.944 ± 0.004, plateau 1.00, Lorentzian HWHM 25 ± 3 MHz; half-depth (0.972) at Δ ≈ 22 MHz. Fig. S7b gives a fitted FWHM of ≈ 52 MHz at 0.23 nW, rising to ≈ 270 MHz at 47 nW. The contrast is 5.6 % at the lowest power. Sweep window 60 µs (SI Sec. 4.3).

**Literature.** The method is that of [38] (C-004), which also uses a carrier with two sidebands and a √3/3 maximum contrast.

**Alternatives.** Power broadening is visible in Fig. S7b (the paper says so); the 50 MHz is the lowest-power measurement and is not claimed to be a limit.

**Standard practice.** A power series with the lowest power reported is shown; the contrast is small but the fit is clean.

**Strongest reading.** The measured hole has FWHM 50 MHz at the lowest power on a 60 µs scan. This is the claim as written (it says "linewidths", not "homogeneous linewidth").

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2f, Fig. S7; C-004
- **Summary:** A hole FWHM of ≈ 50 MHz at the lowest power is shown with its power series.

### B-07: "homogeneous linewidth of 50 MHz"

**Check.** The main text equates the hole (HWHM 25 MHz, FWHM 50 MHz) with a homogeneous linewidth of 50 MHz and cites the wrong panel ("Figure 2d"). [38] treats the fitted hole FWHM as "an upper bound to the homogeneous and spectral diffusion linewidth", the convention the paper follows (C-004). For a Lorentzian pump and probe the hole is a convolution of the two and is twice the homogeneous width, which would make the homogeneous FWHM about 25 MHz (a standard result I recall but did not open a source for in this run). In either convention the number includes power broadening and spectral diffusion over 60 µs, and the SI itself calls it a "proxy" (SI p.10). The trend in Fig. S7b has not saturated. The label "homogeneous" is therefore too strong; "upper bound on the homogeneous plus spectral-diffusion linewidth" is what the data give.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5, SI p.10, Fig. S7; C-004
- **Would settle it:** the zero-power extrapolation of Fig. S7b and a statement of the convention used.
- **Summary:** 50 MHz is an upper bound on the homogeneous plus diffusion width, not the homogeneous width.

### B-08: Bad cavity limit

**Check.** 50 MHz against 19.0 GHz is a ratio of about 400, so the emitter linewidth is far below the cavity linewidth whichever convention is used.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ratio of linewidths is about 400, so the statement follows.

### B-09: Spectral diffusion on 60 µs

**Check.** "May be subject to" is hedged. The hole width (≥ 25–50 MHz) exceeds the 1.3 MHz limit by a factor ≥ 20, and the power series shows that part of the width is power broadening. A concentration of 1.9 × 10¹⁷ cm⁻³ also offers other broadening (instantaneous diffusion), unaddressed. The hedged form is reasonable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The hedged inference follows from a hole width well above the transform limit.

## Group B summary

- Verdicts: 8 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-06
- Registry changes made in this phase: none
