# Group B: Measurement and processing

### B-01: matched sample set

**Check.** Six films and two references appear consistently. Thicknesses are nominal; no thickness or structural characterization is reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Described and consistent across the paper.

### B-02: substrate index and thickness

**Claim (verbatim).** "gives NGaAs = 3.634 and D = 504.7 µm without external input" (Sec. IV)

**Internal evidence.** N D = c(12.242 ps)/2 = 1835.03 um and (N-1) D = c(4.436 ps) = 1329.88 um, so D = 505.15 um and N = 3.6326. The quoted pair predicts delays of 12.236 and 4.434 ps.

**Literature.** Ref. 1 is quoted for N = 3.595 in Sec. II D (not opened beyond abstract).

**Alternatives.** Rounding of the delays cannot account for 0.45 um.

**Standard practice.** P-3, P-10.

**Strongest reading.** N is about 3.63 and D about 505 um.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV
- **Would settle it:** The delays and formula actually used.
- **Summary:** The stated delays give D = 505.15 um and N = 3.633.

### B-03: systematic floor

**Claim (verbatim).** "We adopt this value as the systematic floor on Gs throughout." (Sec. IV)

**Internal evidence.** Two consecutive scans of one piece measure drift and noise only. Table I gives sample-reference thickness differences up to 5.6 um. From Eq. (1), a mismatch dD adds a phase omega (N-1) dD/c, i.e. 0.055 rad per um at 1 THz, or (1+N)/Z0 x phase = 0.68 mS per um. For A637 (-1.4 um) this is -0.95 mS at 1 THz, about the witness's own median modulus of 1.2 mS; for A656 (5.0 um, bare reference) 3.4 mS. The witness also shows |T| up to 1.11 (Fig. 4), which a passive thin cap on an identical substrate would not give at this level. The paper states that the model assumes identical substrates (below Eq. (8)) and describes a correction only for A642.

**Literature.** THz phase retrieval needs the reference and sample geometry to be matched (C-012, abstract only; the estimate above does not depend on it).

**Alternatives.** The mismatch could be corrected in unstated processing ("residual path difference" for A642 may imply an earlier correction); none is described. The estimate takes Table I differences as real; D has no quoted uncertainty. The witness Im Gs falls at about -1.3 mS per THz, against -0.95 predicted (plotted sign convention), consistent with no correction there (hypothesis). Thickness affects phase only, not |T| > 1.

**Standard practice.** P-2, P-4, P-13: a floor needs re-mounted, different bare pieces.

**Strongest reading.** Short-term repeatability on one mounted piece is below 0.5 mS.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV, Table I, Fig. 4, Eq. (1)
- **Would settle it:** Transfer function between two different bare pieces of known D, with and without thickness correction, and the correction applied to each film.
- **Summary:** Repeat scans of one piece omit substrate-thickness and remounting errors.

### B-04: path correction for A642

**Claim (verbatim).** "the transfer function was corrected for the residual path difference to its reference through a phase factor linear in frequency, chosen so that the real part of its sheet conductance remains non-negative" (Sec. IV)

**Internal evidence.** The criterion (Re Gs >= 0) is one-sided: it does not fix a unique delay, and its value is not given. In Fig. 6(a) the A642 minimum is 0.03 mS, i.e. at the boundary. Table I gives D for A642 and its witness reference (508.9 and 503.3 um), which would fix the correction independently (0.31 rad at 1 THz), but the paper does not say it was used. A642 supplies the 25 nm value of Gs (1.05 mS), the 48 % figure and one third of the capped series.

**Literature.** Not applicable.

**Alternatives.** Added delays of about 0 to 0.1 ps keep Re Gs non-negative and move the A642 median from 1.05 to about 2 mS (reviewer's test, no cap term). The orderings of the median and the three descriptors survive; from |T| alone the median cannot exceed about 2.1 mS. Sec. VII says the 25 nm comparison is dominated by the correction.

**Standard practice.** P-6, P-7, P-13.

**Strongest reading.** Some phase correction is needed for A642; its size, and so the 25 nm value, is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV, Sec. VII, Table I, Fig. 6(a)
- **Would settle it:** Apply the delay computed from the measured D values and report Gs for a range of delays.
- **Summary:** The correction is set by the sign of the result, not by an independent measurement.

### B-05: maximum is not instrumental

**Check.** The bare-bare and witness-bare comparisons show no structure near 0.5 THz (gray curve, Fig. 6(a)), and the peak position differs between films (0.36-0.61 THz), which argues against a fixed instrumental feature. The air-referenced substrate curve is asserted, not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Nulls are flat and the maximum differs between films.

### B-06: parametrization not unique

**Claim (verbatim).** "such a parametrization does not yield a unique parameter set" (Sec. III)

**Internal evidence.** Scattering rate at bound and 20-80 % residuals are reported; no fit is shown.

**Literature.** Not applicable.

**Alternatives.** Another parametrization (e.g. Drude-Smith plus oscillators) might behave differently.

**Standard practice.** P-6.

**Strongest reading.** The authors found no stable parametric fit and therefore report Gs, a cautious choice.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** Show the fits and residuals.
- **Summary:** The attempted fits are not shown.

### B-07: Lorentzian fit quality

**Claim (verbatim).** "Equation (14) fits the data to 6–12 % rms" (Sec. III; Table II caption)

**Internal evidence.** Table II parameters are reproduced to about 2 % by refitting the Fig. 6(a) curves over 0.22-1.0 THz; over that window the rms is 6-22 % of the mean (4-10 % of the peak). Over 0.22-1.3 THz the tabulated curves miss the data by 18-38 % of the mean, and over 0.2-1.5 THz by 29-65 %. The window is not stated; Sec. III mentions 0.22-1.30 THz for a different fit.

**Literature.** Not applicable.

**Alternatives.** A different rms normalization could give 6-12 %.

**Standard practice.** P-6, P-7.

**Strongest reading.** Eq. (14) describes the maximum below about 1 THz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II, Fig. 6(a)
- **Would settle it:** State the fit window and rms definition and plot the fits.
- **Summary:** Holds only for some windows and normalizations, neither stated.

### B-08: Fig. 5 reference

**Claim (verbatim).** "Transmission referenced to bare GaAs for each capped/uncapped pair" (Fig. 5 caption)

**Internal evidence.** From Fig. 3(b), sample/bare amplitude ratios equal the Fig. 5 curves for the uncapped films (median ratio 1.000) but equal Fig. 5 times the witness |T| (Fig. 4) for all three capped films (median ratio 1.000, log scatter 0.003 against 0.037 without the witness factor).

**Literature.** Not applicable.

**Alternatives.** No other reading reproduces both figures.

**Standard practice.** P-11.

**Strongest reading.** Uncapped curves are bare-referenced; capped curves are witness-referenced.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b), Fig. 4, Fig. 5
- **Would settle it:** Corrected caption.
- **Summary:** The capped curves are referenced to the Te witness, not bare GaAs.

### B-09: Fig. 6 gives the film alone

**Claim (verbatim).** "so that both yield the conductance of the film alone" (Fig. 6 caption; Sec. V)

**Internal evidence.** For each capped film |T| of Fig. 5 equals |K/(K+Gs)|, K = (1+N)/Z0, with Gs from Fig. 6, to 0.001. With B-08 this means Fig. 6 is Gs = K(1/T2 - 1) on the witness-referenced T2. The exact thin-film result is (K + Gw)(1/T2 - 1), Gw being the witness admittance, so the plotted values are off by the factor K/(K+Gw): median |Gw|/K = 10 %, maximum 17 %. Re medians (0.5-1.2 THz) become 12.8, 5.7 and 1.5 mS against 13.8, 6.0 and 1.05 mS. Sec. V says the witness divides the cap out only approximately, but the caption and Table II present film values.

**Literature.** Not applicable.

**Alternatives.** Sec. V says the witness divides out the cap only approximately, and that bare referencing changes medians by at most 17 % without altering orderings. That does not say the thin-film cap term, which Sec. II E says enters the reported values, is left out. The exact-form values are what the paper's own model gives; they are not the truth if the witness signal is substrate mismatch (B-03).

**Standard practice.** P-2, P-10, P-15.

**Strongest reading.** Fig. 6 gives film conductance to about 10-20 % (more in relative Re terms at 25 nm).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (8), (11), (12); Figs. 3(b), 5, 6
- **Would settle it:** Invert with Eq. (5) including the cap admittance and re-tabulate Table II.
- **Summary:** Capped curves divide by the witness but omit the cap term, leaving about 10 % complex bias.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-04, B-08, B-09
- Registry changes made in this phase: none
