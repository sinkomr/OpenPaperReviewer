# Group B: Transport characterisation

### B-01: full-film AMR

**Check.** Fig. 1d shows a plateau at about 0.66 % between field directions; current geometry is stated. No uncertainty, after an undescribed drift correction, which is small against this signal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Plainly shown in Fig. 1d.

### B-02: AMR typical, Gd harmless

**Claim (verbatim).** "This AMR signal is typical for a 2 nm NiFe film and it confirms that having Gd present in the stack does not destroy the AMR signal." (p. 3)

**Internal evidence.** A non-zero signal in the Gd-containing stack is shown. "Typical for a 2 nm NiFe film" has no citation and no Gd-free control, and 0.66 % is the value of the whole Ta/Py/Co/Gd/Ta stack, which includes Co and current shunted through Ta.

**Literature.** None cited.

**Alternatives.** Co may contribute to the stack AMR.

**Standard practice.** Gd-free reference film or a cited value (P-3).

**Strongest reading.** The stack with Gd still shows AMR.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 1d
- **Would settle it:** AMR of a reference stack without Co/Gd.
- **Summary:** AMR survives Gd; the comparison with a 2 nm NiFe film is uncited and not like for like.

### B-03: drift correction

**Claim (verbatim).** "All measurements to some degree suffered from linear drift, which we corrected for during data processing" (p. 3)

**Internal evidence.** No procedure, drift size, sweep time, sweep order or raw data are given. In a field sweep that runs monotonically in time, a drift linear in time is indistinguishable from a signal linear in field, so the correction can add or remove exactly the slope that Fig. 4 is read from. Fig. 4a and 4c keep slopes of opposite sense to each other (+0.09 and −0.18 ×10⁻³ %/mT).

**Literature.** None needed.

**Alternatives.** Residual or over-subtracted drift could produce slopes in any panel.

**Standard practice.** Sweep forward and back (or randomise), show raw traces, state the fit used (P-5).

**Strongest reading.** Some linear correction was applied; its effect cannot be judged. The paired signs after the pulse, and the match of the 4b reference with Fig. S3c, make a pure drift origin less likely but do not show the drift removed.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 3; Fig. 4
- **Would settle it:** Raw up and down sweeps with time stamps and the subtracted drift for every Fig. 4 panel.
- **Summary:** An undescribed linear correction acts on data whose result is a linear slope.

### B-04: switching field

**Check.** Jumps in Fig. 2a are at about ±3.2 mT, read to ±0.2 mT. A single loop per axis.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 2a.

### B-05: HK from switching field

**Claim (verbatim).** "Note that HK is straightforwardly extracted from Fig. 2a in the main text as twice the field at which the switch between branches takes place" (Supp. Sec. 2)

**Internal evidence.** Hswitch = HK/2 holds for coherent (Stoner–Wohlfarth) rotation at 45° to the easy axis. Real 8 µm elements usually reverse by domain-wall nucleation and motion, which changes the relation. f from both slope methods scales with this HK.

**Literature.** None.

**Alternatives.** Nucleation-controlled reversal with a larger anisotropy field.

**Standard practice.** Fit the curvature of the reversible branches, or measure HK independently (P-2).

**Strongest reading.** 6.4 mT is HK if reversal is coherent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Sec. 2
- **Would settle it:** An independent HK from a fit of the reversible part of the loops.
- **Summary:** Valid only under coherent rotation, which is assumed.

### B-06: angular dependence

**Check.** Fig. 2b shows cos² and sin 2φ forms with the sinusoidal fits following the points. The printed ρxx expression (1 + Δρ cos²φ/ρ⊥) is consistent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2b follows the standard AMR and PHE angular forms.

### B-07: device AMR and PHE amplitudes

**Check.** Fig. 2b reads 0.022 % (AMR amplitude) and ±0.017 % (PHE, so Δρ/ρ⊥ = 0.034 %). The two differ by a factor 1.5 and no geometry factor or uncertainty is given; as measured values they match the figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches Fig. 2b; the unexplained difference between the two affects f (B-11).

### B-08: permalloy magnetoresistance

**Claim (verbatim).** "the actual magnetoresistance in the permalloy is about one order of magnitude higher, matching well with what was measured in the full film from Fig. 1d." (p. 3)

**Internal evidence.** The model's 0.69 % is the change in permalloy resistivity alone. The 0.66 % it is compared with is the change of the whole stack, diluted by Ta and the other layers, so the two are different quantities: a like-for-like check would compute the stack value of the patterned cross, or the Py value of the film. The electrode widths and W(x) needed to reproduce the calculation are not given. Bulk resistivities are used, with ρTa = 12.4 µΩ cm, and size effects are said to cancel. With the paper's thicknesses, the Py share of the local conductance is 0.11 for ρTa = 12.4 µΩ cm and 0.31 for 180 µΩ cm, so the result depends strongly on the Ta value.

**Literature.** Sputtered β-phase Ta has been measured at about 185 µΩ cm (1850 Ω·nm) [C-008], 15 times the value used. The paper does not state the Ta phase; that its Ta is high-resistivity is a hypothesis.

**Alternatives.** The agreement of 0.69 % with 0.66 % can be coincidental.

**Standard practice.** Measure sheet resistance of the layers and compare like quantities (P-7).

**Strongest reading.** Shunting through Ta (p. 3; Supp. Sec. 4) dilutes the Py signal, so the permalloy value is well above the device value. That narrower statement holds; the match with the film value is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 3; Supp. Sec. 4; C-008
- **Would settle it:** Measured sheet resistances and electrode geometry, with the model applied to both film and device.
- **Summary:** Dilution is plausible, but the match compares a permalloy-only value with a whole-stack value, using an unmeasured Ta resistivity and unstated geometry.

### B-09: quantitative agreement

**Claim (verbatim).** "the experimentally measured AMR and PHE response of the device aligns with expectations, both qualitatively and quantitatively." (p. 3)

**Internal evidence.** Angular dependence and butterfly loops agree qualitatively (B-06). The quantitative part rests on B-08; the PHE formula is off by √2 (A-05, correctable). The zero-field resistances also disagree with the model. It puts the two remanent states at 0.5 ± f/2 of the range from R⊥ to R∥, a mean of 0.50 for any f; Fig. S3a gives (Rx − R⊥)/(R∥ − R⊥) = 0.91 and 0.75 for Ry. R∥ − R⊥ (0.125 Ω, 0.022 %) matches the saturated AMR. Fig. 2a cannot check this, since its high-field Hx value (0.025 %) already exceeds that range.

**Literature.** None.

**Alternatives.** Hypotheses, untested: current in the arms partly follows the arm axis, or arm magnetization lies away from ±45° at remanence; either would also bear on the tip cancellation (A-07).

**Standard practice.** Predicted and measured values side by side (P-12).

**Strongest reading.** The device shows the expected qualitative AMR and PHE behaviour.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-08
- **Basis:** paper: Figs. 2, S3; Supp. Sec. 4
- **Would settle it:** A forward calculation of the device's offsets and slopes from measured resistivities.
- **Summary:** Qualitative agreement is shown; quantitative agreement is not, and the zero-field levels in Fig. S3a do not match the model.

### B-10: model reproduces the loop shape

**Claim (verbatim).** "A solution for the field-dependence of ρxx is shown in Fig. S2b for f = 0.10, which nicely reproduces the shape of the experimentally measured curve in Fig. 2a of the main text." (Supp. Sec. 2)

**Internal evidence.** Figs. S2b and 2a share the butterfly form: two branches per field axis, jumps at ±Hswitch and curved reversible parts. The high-field Hx–Hy separation in Fig. 2a (about 0.016 % at 5 mT, 0.7 of Δρ/ρ⊥) is also close to the macrospin value. The Hx and Hy swings differ, which p. 3 attributes to Oersted fields.

**Literature.** None.

**Alternatives.** The claim is about shape only. The absolute zero-field levels are a separate matter: Fig. S3a disagrees with the model there, judged under B-09.

**Standard practice.** Overlay model and data (P-12); not done, which limits how close the match can be judged.

**Strongest reading.** The model reproduces the shape of the measured loops.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, S2b
- **Summary:** The butterfly shape is reproduced; the claim does not extend to zero-field resistance levels.

### B-11: three estimates of f

**Claim (verbatim).** "All three methods give the same approximate value of f = 0.20 ± 0.05 following from the data in Supplementary Section 3." (p. 5)

**Internal evidence.** The paper's numbers: 0.16 (offset), 0.26 (AMR slope, reproduced with Δρ = 0.022 %), 0.17 (PHE slope, reproduced with Δρ = 0.034 % and the factor ½). With the √2 correction (A-05) the PHE value is 0.12; with the AMR amplitude instead of the PHE one it is 0.19, giving 0.16, 0.26, 0.19 for a single Δρ as in Eqs. S3–S4; with the M↓ slope of Fig. 4d (0.34) instead of 0.46 it is 0.09. No uncertainty is propagated from HK. The offset method assumes a model whose zero-field levels do not match Fig. S3a (B-09).

**Literature.** None.

**Alternatives.** The spread may reflect model error, not random error.

**Standard practice.** Propagate uncertainties and use one stated Δρ (P-2, P-7).

**Strongest reading.** With the corrected formula and the single Δρ of Eqs. S3–S4 (0.022 %, p. 3), the estimates average 0.20, so "approximately 0.20 ± 0.05" largely survives (0.26 is just outside). What is missing is the correction, the Δρ used and the uncertainties. Whether the model behind f holds is judged at B-09.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** A-05
- **Basis:** paper: Supp. Secs. 2–3; Fig. 4d
- **Would settle it:** Corrected formula, one Δρ with justification, and errors on each estimate.
- **Summary:** f ≈ 0.2 survives if one Δρ is used with the corrected formula; with the Δρ apparently used for PHE it falls to 0.12.

## Group B summary

- Verdicts: 5 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-03, B-07
- Registry changes made in this phase: none
