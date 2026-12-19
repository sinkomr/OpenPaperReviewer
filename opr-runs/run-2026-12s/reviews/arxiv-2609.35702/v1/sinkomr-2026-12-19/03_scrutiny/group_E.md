# Group E: Single-emitter linewidth and spectral diffusion

### E-01: Linewidths of 750 MHz and 675 MHz

**Check.** The 750 MHz value comes from the Lorentzian fit to the average of Fig. 4a, which carries no printed number or uncertainty. The 675 MHz value is cited to SI Fig. S8, but Fig. S8 is the dataset taken without any repump ("we probe 250k times at 240 pW", caption; SI p.11 says the linewidth there is "slightly narrower"), and its panel (b) reads 675 ± 40 MHz. The main text describes 675 MHz as the result of selecting drift-free scans from the repumped series. The selection rule is not given. SI Table 2 gives fitted widths of 737–911 MHz (mean 829 MHz) for repumped time-slice spectra, so 675–830 MHz is the range seen. The value is therefore of the right order, but its provenance is unclear.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6, Fig. 4a, Fig. S8, Table 2
- **Would settle it:** the fit values and uncertainties for the repumped drift-free scans, with the selection rule.
- **Summary:** About 700–800 MHz is shown; the 675 MHz figure is plotted for the no-repump dataset.

### E-02: Transform limit 1.45 MHz

**Check.** 1/(2π × 109 × 10⁻⁹ s) = 1.46 MHz. For 121 ns (Sample A) 1.32 MHz, as in the text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed 1.46 MHz.

### E-03: Spectral diffusion dominates the single-emitter linewidth

**Claim (verbatim).** "The measured linewidth exceeds this limit by more than two orders of magnitude, indicating that spectral diffusion on timescales up to seconds dominates the observed broadening." (p.6)

**Internal evidence.** 675 MHz / 1.45 MHz = 465 (2.7 orders), so the first half is correct. For the cause, the paper offers: the ensemble TSHB hole of 50 MHz at 60 µs; bunching on microsecond to 20 µs scales (Fig. 4c); a 140 MHz shift of the line after each repump, recovering in 0.2 s (Fig. S11); and the linewidth quoted at 3 K. No magnetic field is stated, and no analysis of the nuclear-spin structure of 51V (I = 7/2, natural abundance 99.75 %) is made. The TSHB hole is not the single-emitter width; the repump shift (0.14 GHz) accounts for at most a fraction of 675 MHz. The TSHB spectra (Fig. S7a, sideband range 0.1–400 MHz, SI p.10) show one hole with flat wings and no side structure, which argues against a resolved hyperfine comb within ±400 MHz in Sample A; it does not exclude the unresolved multiplet of a single emitter, whose spread is set by a hyperfine interaction of order 200 MHz (C-002) and, from the standard A(I+½) splitting I recall (not checked in a source), exceeds that window.

**Literature.** Wolfowicz et al. measured the same ~750 MHz line in single implanted V⁴⁺ with a field of 0.1–0.15 T and say it is "likely broadened by the many unresolved electron and nuclear spin states ... in addition to the more typical inhomogeneous strain and spectral diffusion" (C-001). Cilibrizzi et al. measured about 600 MHz on single centres and write that the transition is "broadened ... by the presence of 16 hyperfine levels", with a hyperfine interaction of about 200 MHz, a linewidth that falls as the applied field rises, and phonon dephasing and spectral diffusion as further possible causes (C-002). Both are the sources the paper uses as its benchmark ([15, 16]).

**Alternatives.** (i) Unresolved hyperfine and spin structure at low field; (ii) phonon-assisted dephasing at 3 K; (iii) power broadening (not at 240 pW by the paper's data); (iv) spectral diffusion. The paper does not test (i) or (ii), for example by an applied field or a temperature series of the linewidth, and does not mention (i).

**Standard practice.** Excluding the known intrinsic contributions before attributing a width to environmental noise (P-28).

**Strongest reading.** The linewidth of 675–750 MHz is far above the lifetime limit; spectral diffusion is present (fast bunching, post-repump shifts) but its share of the width is not determined, and unresolved hyperfine structure is a documented cause of widths of this size in the same system.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.6, p.7, Fig. 4, Fig. S11; C-001, C-002
- **Would settle it:** the single-emitter PLE linewidth against applied magnetic field (from 0 to the high-field limit of about 0.1 T and above) and against temperature.
- **Summary:** The width is far above the limit, but hyperfine structure, which the paper's own benchmarks cite, is not excluded.

### E-04: Attribution to substrate impurities and implantation damage

**Check.** "We attribute much of this spectral diffusion to charge fluctuations of background impurities ... likely exacerbate" (p.7) is supported only by [40] (C-012), which concerns V2 centres in commercially available bulk-grown 4H-SiC and attributes diffusion there to charges of residual defects and shallow dopants. The paper's two samples (A: as-grown V-doped, B: implanted) are not compared on this point (Sample A has no single-emitter data) and no unimplanted bulk control exists. The statement is hedged ("likely") and sits in the outlook. It depends on E-03: if the width is not dominated by diffusion, the cause is moot.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: p.7; C-012
- **Would settle it:** the same measurement on emitters in a lower-impurity (epitaxial) substrate.
- **Summary:** A plausible hypothesis for the outlook, with no test in the paper.

### E-05: 675 MHz agrees with bulk, so integration does not degrade coherence

**Claim (verbatim).** "the measured single-emitter linewidth of 675 MHz agrees closely with values reported for implanted V4+ centers in bulk SiC [15, 16], confirming that the heterogeneous integration does not measurably degrade the optical coherence of the implanted emitters" (p.8)

**Internal evidence.** The numerical agreement is correct: 750 MHz at 0.1–0.15 T in [15] (C-001) and about 600 MHz in [16] (C-002), against 675 MHz here. The 675 MHz is the value plotted for the no-repump dataset (E-01). The inference is the problem: the sources attribute widths of this size to unresolved hyperfine and spin structure (C-002), or to it in addition to strain and spectral diffusion (C-001) (see E-03), so a comparison at the level of several hundred MHz cannot show whether added spectral diffusion or dephasing of a few tens of MHz is present; measured fields, temperatures and repump schemes also differ among the three. No unstamped emitter in Sample B was measured. The TSHB result (50 MHz) is for another sample.

**Literature.** C-001: "optical properties of shallow, implanted single V⁴⁺ impurities in 4H-SiC appear to be mostly unperturbed" in bulk (their baseline, 15 h stable). C-002 as above.

**Alternatives.** Added broadening from the stamping (strain, interface charge) below the ~100 MHz sample-to-sample variation reported in [15] would not appear.

**Standard practice.** A same-sample control with and without the cavity, or a comparison whose sensitivity is stated (P-29).

**Strongest reading.** No broadening of the single-emitter line beyond the ±100 MHz scatter of bulk values is seen; this is weaker than "does not measurably degrade the optical coherence".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: p.8; C-001, C-002
- **Would settle it:** the linewidth of unstamped single emitters in Sample B under identical conditions, or the high-field linewidth of the cavity-coupled emitters.
- **Summary:** The widths match, but a hyperfine-limited width cannot reveal modest extra dephasing.

### E-06: Post-repump shift of 140 MHz recovering in 21 ms (182 ms)

**Check.** −0.8 pm at 1278.99 nm = c Δλ/λ² = 2.998 × 10⁸ × 0.8 × 10⁻¹² / (1.279 × 10⁻⁶)² = 147 MHz, in line with Table 2 (140–146 MHz). 20.7 ms / 0.114 = 182 ms. The four repump powers give shifts of 140–146 MHz and recoveries of 20.3–22.5 ms.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Conversions recompute and four repump powers agree.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
