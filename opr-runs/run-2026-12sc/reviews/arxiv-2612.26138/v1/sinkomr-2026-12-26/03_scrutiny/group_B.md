# Group B: Kinks and self-energy

### B-01: Kinks near 70 and 100 meV

**Claim (verbatim).** "we resolve dispersion kinks near 70 and 100 meV in bands assigned to the outer (OP) and innermost (IP0) CuO2 planes, respectively." (Abstract; Fig. 2)

**Internal evidence.** Fig. 2a shows both bends in the raw dispersions; ReΣ peaks in Fig. 2b,c; Fig. 3 repeats them over several cuts. I extracted the Fig. 2b,c points from the PDF's vector graphics: the piecewise-linear intersection is about 99 meV for IP0 across nine choices of fit windows (97–99), and 62–71 meV for OP across nine choices.

**Literature.** Ref. [21] reports about 70–75 and 100 meV for the outer and inner planes of Bi2223 [C-003].

**Alternatives.** Band overlap (B-07) and bare-band choice do not create the bends. MDC fitting near the nearby IP1 band could distort line shapes, but does not plausibly make a bend of this size.

**Standard practice.** P-6, P-12: met in substance by the raw data.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3; C-003
- **Summary:** Both bends are visible in the dispersions and stable to fit windows.

### B-02: Weak momentum dependence

**Claim (verbatim).** "Across the measured momentum range, the corresponding characteristic energies extracted from the real part of the self-energy (ReΣ) remain nearly constant" (Abstract; Fig. 3d)

**Internal evidence.** Fig. 3d: IP0 about 99–104 meV over θ ≈ −7° to 10°; OP about 62–75 meV over −11° to 20°, within or close to the plotted errors. The meaning of those errors is not stated (P-2). In Fig. 2b the OP ReΣ points scatter by about 2 meV rms about a straight line between 75 and 135 meV, more than most of their bars, so MDC-fit errors understate the scatter (P-11). IP0 cut #1 in Fig. 3b is visibly noisy.

**Alternatives.** The range covered is modest, especially for IP0.

**Strongest reading.** As written: nearly constant over the measured range.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b–d
- **Summary:** Plotted energies show no trend beyond the errors over the angles measured.

### B-03: No secondary anomaly resolved

**Claim (verbatim).** "with no resolved secondary anomaly at the other band’s characteristic scale." (Abstract; Figs. 2b,c, 3b,c)

**Internal evidence.** IP0 ReΣ (Fig. 2c) falls smoothly from its peak to about 12 meV binding energy, with no structure near 70 meV; linear-fit residual about 2 meV rms. OP ReΣ (Fig. 2b) has a short plateau near 100 meV and the OP width a small local bump near 101 meV; both are comparable to the point-to-point scatter (about 2 meV), so neither can be called a feature. Off-nodal curves in Fig. 3b,c are noisier and offset, which hides small structure.

**Literature.** Ref. [21] did report a weak 70-meV shoulder in the inner-plane ReΣ of Bi2223 [C-003].

**Alternatives.** A feature below the noise, or merged with the main peak.

**Standard practice.** P-13: no detection limit is stated (see D-04).

**Strongest reading.** As written: nothing is resolved. This is not a demonstration of absence.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c; C-003
- **Summary:** No secondary structure stands clear of the noise, though no detection limit is given.

### B-04: Linewidth change

**Check.** IP0 width rises steeply between about 50 and 110 meV (Fig. 2c). The OP change is weaker: a short flat stretch near 60–75 meV and a steeper rise beyond. The wording "comparable energy" is met.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Width changes accompany the ReΣ peaks, clearly for IP0.

### B-05: IP0 peaks narrower

**Claim (verbatim).** "The IP0 quasiparticle peaks are narrower than those of OP." (Sec. III, p. 3)

**Internal evidence.** Fig. 2b,c FWHM (read ±0.003 π/a): near 50 meV IP0 ≈ 0.038 and OP ≈ 0.058; near 100 meV ≈ 0.075 and 0.085; near E_F both about 0.035–0.042.

**Alternatives.** OP width may include unresolved splitting.

**Strongest reading.** IP0 MDC peaks are narrower at intermediate binding energies, not at E_F.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b,c
- **Would settle it:** State the energy range over which the comparison holds.
- **Summary:** True at intermediate energies; near the Fermi level the widths are about equal.

### B-06: Bare-band robustness test

**Claim (verbatim).** "Although the self-energy amplitudes and line shapes change, the extracted characteristic energies remain almost the same." (Sec. III, p. 3)

**Internal evidence.** The statement is true but could not have come out otherwise. With a linear bare band of slope v′ instead of v, ReΣ′(ω) = r·ReΣ(ω) + (1−r)·ω with r = v′/v. Both straight-line fits transform by the same rule, so their intersection stays at exactly the same energy (for the same fit windows). Checked on the points extracted from Fig. 2b,c: for r = 0.7, 1.0, 1.3 the intersections are identical (OP 66.7, IP0 98.8 meV), while the OP ReΣ maximum moves from about 45 to 82 meV.

**Literature.** Ref. [15] uses a linear bare band to 200 meV and notes that amplitude depends on it while a sub-kink position is relatively immune [C-007].

**Alternatives.** Choices that could move the answer are fit windows and a curved bare band; neither test is reported.

**Standard practice.** P-12.

**Strongest reading.** The intersection energy is mathematically independent of linear bare-band slope; this is no test of the other processing choices. The kinks themselves are not in doubt (B-01).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III; C-007
- **Would settle it:** Variation of fit windows and a curved bare band, with the resulting energies.
- **Summary:** The invariance holds identically for any linear reference, so it tests nothing.

### B-07: Band overlap

**Check.** Fig. 2a shows IP0 and OP crossings well separated in momentum, with IP1 between them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Sheets are separated in the raw data.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
