# Group D: Charge-order and SHG responses on the femtosecond to tens-of-picosecond scale

### D-01: Superlattice reflection "collapsing within ~100 fs"

**Claim (verbatim).** "both the (1/3 1/3 14.5) superlattice reflection (Fig. 2b) ... collapsing within ~100 fs. For the superlattice reflection, this timescale is obtained after separating the coherent oscillation discussed below (Fig. 3a)." (p. 14)

**Internal evidence.** Fig. 2b shows a drop from 0 to about -0.055 across the XFEL response function (instrument response about 30 fs) and a further descent to about -0.10 at about 0.25 ps. The first part is a step-like response at the instrument limit; the second part, as the paper says, is a superposition with the oscillation. The "~100 fs" is derived from the background-plus-oscillation fit, whose background rise time τbg is neither reported nor given an uncertainty (Methods p. 27-28), and t0 is not stated. The traces at three fluences (SI Fig. 7a) show the same step. The amplitude of the prompt response is the issue for the wording: about -0.055 to -0.10 at 3.7 mJ cm^-2 (a 5-10% loss of intensity, rising to about -0.16 by 50 ps), against about -0.65 reached at 1 ns (Fig. 2e, SI Fig. 5b). "Collapse" describes a few per cent of the intensity, about 8-15% of the eventual suppression (0.055/0.65 and 0.10/0.65). SI Fig. 6b gives -0.085 at 150 fs and 3.7 mJ cm^-2 (slope -0.024 per mJ cm^-2). Fig. 2b and SI Fig. 7a differ for the same nominal fluence (dip about -0.10 against about -0.08; plateau about -0.07 against about -0.06), a difference of about 0.01-0.02 and probably within the scatter (Q-17).

**Literature.** For LuFe2O4 the in-plane SHG response has τ1 ≈ 0.12 ps (C-002); no earlier X-ray measurement of this timescale was found.

**Alternatives.** (a) Part of the step is the immediate ionic displacement and not valence melting: the paper accepts that the superlattice intensity contains a displacement term (p. 12), and for a 1.4-THz mode (period 716 fs) the displacement has covered 13% of the shift of its new equilibrium at 60 fs and 36% at 100 fs, by u(t)/u_exc = 1 - cos(2πt/T). (b) Debye-Waller changes at this time are negligible. (c) A rise limited by the 30-fs response is not distinguishable from a rise of a few tens of fs, so "~100 fs" is an upper bound.

**Standard practice.** A fitted rise time with an uncertainty and the rise time of the independent time-zero marker. Not given (P-3, P-5, P-9, P-10).

**Strongest reading.** The superlattice intensity drops by about 5-6% within the XFEL instrument response (≲100 fs), reaching about 10% at 0.25 ps; the remaining melting (to about 65% at 1 ns) takes place much later.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2b, Fig. 3a, Fig. 2e, SI Fig. 5b, SI Fig. 6b
- **Would settle it:** The fitted τbg and t0 with uncertainties, a fit with an alternative background (for example two exponentials), and the raw region-of-interest trace.
- **Summary:** A step of 5-6% within the XFEL response is shown; the rise time has no stated uncertainty, and "collapse" describes a small fraction of the eventual suppression.

### D-02: SHG "collapsing within ~100 fs"

**Claim (verbatim).** "the SHG intensity (Fig. 2c) change immediately after photoexcitation, collapsing within ~100 fs" (p. 14)

**Internal evidence.** Fig. 2c shows the SHG ΔI/I falling from 0 to about -0.3 within about 0.15 ps, reaching about -0.35 at about 0.2 ps, and settling at about -0.24 (+-0.02) from about 1 ps. The instrument response is about 100 fs (Methods p. 27), so the fall is limited by the pump pulse and "~100 fs" is an upper bound consistent with the trace. Against the wording: (i) the change is a 25% intensity decrease, about 13% in amplitude, which saturates at about -0.26 for F ≥ 3 mJ cm^-2 (SI Fig. 6c) and which the paper itself calls "partial melting"; (ii) no error bars are shown (Fig. 2c, SI Fig. 6c: "no per-point uncertainty is available"); (iii) the delay origin of the SHG setup against the XFEL is not described, yet the paper's central comparison is of timescales between the two experiments, which differ in pump duration (100 fs against 30 fs), fluence (3.2 against 3.7 mJ cm^-2), geometry and probe depth (the optical penetration at the SHG wavelengths is not given, against the whole 100-nm film for the X-rays). The saturation of the SHG response and its linear X-ray counterpart is dealt with under B-05.

**Literature.** The in-plane SHG in LuFe2O4 falls with τ1 ≈ 0.12 ps and τ2 ≈ 0.29 ps (C-002); this is consistent with the timescale seen here, and with the SHG trace.

**Alternatives.** None for the timescale. The wording is the issue.

**Standard practice.** Time-zero determined for each setup with a reference signal, error bars on the delay scan (P-5, P-22).

**Strongest reading.** The in-plane SHG intensity falls by about 25-35% within about 0.15 ps, limited by the 100-fs instrument response, then settles at -0.24 within about 1 ps.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2c, SI Fig. 6c, p. 14, p. 27
- **Would settle it:** A statement of how time zero was fixed in the SHG and XFEL experiments, and error bars on the SHG delay scans.
- **Summary:** An instrument-limited fall of the SHG by about 25-35% is shown; it is a partial, saturating change, not a collapse, and the common time origin with the XFEL is not documented.

### D-03: Slow decay of the superlattice reflection does not follow the lattice shape

**Check.** In Fig. 2b the intensity goes from about -0.08 at 3 ps to about -0.16 at 50 ps, monotonically; Fig. 2a rises to a minimum at 15-16 ps and recovers partly. The shapes differ, as stated. The inference to be drawn from the difference is a separate claim (G-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two traces in Fig. 2a,b have visibly different shapes.

### D-04: SHG plateau, consistent with the LuFe2O4 result

**Check.** Fig. 2c is flat at about -0.24 (+-0.02) from about 1 to 50 ps. Ref. 22 reports that the in-plane SHG "hardly returns to the value before photoexcitation" after 200 ps (C-002). The statement matches both.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c; C-002
- **Summary:** The plateau in Fig. 2c agrees with the persistent suppression reported in ref. 22.

### D-05: X-ray responses scale linearly with fluence, with fluence-independent dynamics

**Claim (verbatim).** "The photoinduced X-ray-diffraction responses reported here, including the coherent oscillation discussed below, scale linearly in amplitude with pump fluence over the investigated range, without any accompanying change in their dynamics." (p. 12)

**Internal evidence.** SI Fig. 6a,b: Δq at +15 ps (0.5-5.1 mJ cm^-2) and ΔI/I at 150 fs (0.5-4.0 mJ cm^-2) are linear with intercepts (-2 +- 3)e-5 Å^-1 and (1 +- 3)e-3. SI Fig. 7: the superlattice trace from -0.6 to 3 ps at 0.93, 1.86 and 3.7 mJ cm^-2 collapses "approximately" when divided by fluence, which includes the dip and rebound. The responses "reported here" also include the synchrotron data out to 100 ns (Fig. 2d,e). Their fluence dependence was not measured; SI p. 14 concludes that the XFEL result "applies equally to both" because the same fluence was used, which does not follow: a response that is linear at 150 fs and at 15 ps can become nonlinear at 1 ns, because the ns response is the one that depends on how far the lattice is heated and the superlattice intensity depends steeply on temperature (SI Fig. 2b). The superlattice intensity at about 1 ns (-0.65) is seven times larger than the linear extrapolation from 150 fs (-0.024 × 3.7 = -0.09). The SHG response is not linear (SI Fig. 6c) and its dynamics were not tested at different fluences.

**Literature.** Not applicable.

**Alternatives.** An approach to saturation or a thermal nonlinearity of the superlattice intensity at the ns delays.

**Standard practice.** A fluence series at the delays of each reported feature (P-6, P-24); here fluence series at three delays (150 fs, 15 ps, fs-to-3-ps shapes) and none at the ns delays.

**Strongest reading.** The XFEL responses at 150 fs, at 15 ps and across the first 3 ps scale linearly with fluence between 0.5 and about 4-5 mJ cm^-2, with approximately fluence-independent dynamics. The synchrotron (nanosecond) responses were not tested for fluence linearity, and the SHG is sublinear.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** none
- **Basis:** paper: SI Figs. 6-7; SI p. 14
- **Would settle it:** The synchrotron delay scan at 0.5 ns to 1 ns repeated at two or three fluences.
- **Summary:** Linearity is shown at 150 fs and 15 ps; for the nanosecond data it is assumed, and the ns conclusions depend on it.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (F-09, H-01), D-02 (H-01), D-05 (G-02, G-03, G-06)
- Registry changes made in this phase: none
