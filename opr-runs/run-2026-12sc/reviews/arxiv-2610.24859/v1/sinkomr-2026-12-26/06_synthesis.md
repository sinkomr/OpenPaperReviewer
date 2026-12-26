# Review of "A 4-20 GHz Superconducting 90deg Hybrid Using Capacitively Loaded Coupled Lines for 2SB Heterodyne Receivers"

| | |
|---|---|
| Paper | arXiv:2610.24859v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a niobium thin-film quadrature hybrid for 4–20 GHz, built from five coupled-line sections with a capacitively loaded centre section, measured at 4 K and used in a 320 GHz sideband-separating receiver. The central result holds in substance: the device works over the band, with amplitude imbalance of about 0.6 dB or less, phase imbalance of about 7° or less, and receiver image rejection of about 10 dB or more. Several statements are stronger than the figures: the plotted phase reaches 97° (stated bound 6°), the receiver data stop at 19.5 GHz and touch about 9.8 dB, the loss is never quantified, and the receiver test cannot show how much the hybrid's mismatch adds to the image-rejection structure. The main reason for caution is that the calibration is checked only on the standard used to make it, while the margins at stake are smaller than the spread between ports.

**In plain language.** A radio-astronomy receiver needs a small circuit that splits and recombines signals with a precise quarter-cycle delay. The authors built one from superconducting metal and showed that it works over a very wide range of frequencies. Its accuracy is slightly worse than some of the quoted limits, and how much signal it loses is not stated.

## 2. What the paper establishes

- A compact two-layer Nb hybrid without air bridges was made and measured cold (C-04, E-06).
- The synthesis values are a consistent equal-ripple 3 dB design (A-01), and the bare coupled line needs capacitive loading in the odd mode (A-04).
- The mean measured amplitude imbalance stays at or below about 0.6 dB over 4–20 GHz (C-01).
- Isolation and reflections are mostly −15 dB or better (C-05).
- In a 2SB receiver the rejection is mostly well above 10 dB, with averages that agree by eye with Fig. 8 (D-02, D-03).
- Measuring the device both on its own and inside a receiver, and showing port-combination error bars and the gain ratio M_DSB, are sound practice.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Phase bound is exceeded in the paper's own figure (C-02)

The text, abstract and conclusion give phase imbalance within ±6°. The measured curve in Fig. 6b reaches 97.1 ± 0.3° near 16.3 GHz and is above 96° in parts of 16–19 GHz, an imbalance of about 7°. The error bars extend to about 101–102°. A bound of about 7° for the port-1 curve is what the figure supports. The paper attributes ripple to residual mismatch (§IV-A); smoothed over 1 GHz the curve still peaks near 96.3°, so on that reading the excess is small, but no uncertainty is given that would support the 6° bound.

![Fig. 6b with a line at 96 degrees](figures/fig6b_phase_96deg.png)

*What to look at: the red measured phase above the black dashed line (96°, that is 6° imbalance). From Fig. 6 of Joint et al., arXiv:2610.24859v1; lower panel cropped, dashed line added.*

#### I-2: "Low loss" is not quantified (C-03)

No insertion loss is given. Fig. 6a shows about −3.8 and −4.3 dB near 18.5 GHz, so the two outputs together are about 1.0 dB below the input; reflection and isolation account for only about 0.2 dB of it. This may be calibration residue or packaging, but the paper does not separate them. §IV-A notes increased insertion loss above 15 GHz, yet the abstract and §V still call the device low-loss. A de-embedded loss with uncertainty would settle it.

#### I-3: "Above 10 dB over the full band" is not shown to 20 GHz (D-01)

Fig. 8 ends at 19.5 GHz, and the upper-sideband rejection at 18.1 GHz is about 9.8 ± 0.3 dB. "About 10 dB or more from 4 to 19.5 GHz" is supported by the plotted points; the 9.8 dB dip is within reading error of 10 dB, so the main gap is the unshown range. The LSB error bar at 5.1 GHz reaches down to about 4–5 dB.

#### I-4: The receiver test does not confirm that the hybrid does not dominate (D-08)

By the paper's Eq. 1, the worst measured imbalance alone gives about 23 dB, so it cannot by itself explain the 10–13 dB minima. That part stands. But the hybrid's reflections and isolation of −13 to −17 dB can also shape the rejection, as the paper notes in §IV-A, and reflections can dominate 2SB rejection once balance is good [C-004]. No cascade model or reference-hybrid run separates them. The imbalance alone is also comparable to the 21.9 dB LSB average.

## 4. Minor and cosmetic points

- Eqs. 16–17 are wrong as printed: Eq. 16 has the opposite sign, and Eq. 17 gives −1/R1. The correct forms from the paper's definitions are R1 = (M_U/M_L)(M_DSB − M_L)/(M_U − M_DSB) and R2 = (M_U − M_DSB)/(M_DSB − M_L) (D-04).
- Fig. 8a gives a mean LSB − USB noise-temperature difference of about 18 K, not 10 K (D-05).
- M_DSB is nearer 0.8–1.05 than 0.85–1.05 and rises to 1.58 at 19.5 GHz (D-06).
- The abstract's "10–20 dB" does not match averages of 18.5 and 21.9 dB and peaks above 30 dB (D-09).
- Table II units should be nH/m and pF/m (A-03).
- The loaded-line model gives Z0e = 207.0 Ω where the unaffected even mode is 205.7 Ω; subsection length and evaluation frequency are not stated (A-05).
- Cold-short residuals do not bound transmission error (B-01); other ports are only summarised by a ±4° spread (B-02).
- The causes given for the simulation mismatch are untested (B-03).
- No match requirement is stated for "suitable" matching (C-06).
- Lower complexity than a Lange design is argued, not shown (E-05).
- The cited 4–20 GHz comparison receiver could not be checked (E-04).
- Eqs. 14–15 use S21/S31; Figs. 6 and 7 imply the outputs are ports 3 and 4 and S21 is isolation (methods, Topic 5).
- SiO₂ thickness: 400 nm in Fig. 4, 350 nm in §III (methods, Topic 2).
- Wording: "seperating" (§I), "rejection ration" (§II), "4–20,GHz" (§IV-A), "integrated in a 2SB." (§IV-B).

## 6. References

Cited prior Lange hybrids [12], [13] and the ALMA roadmap [10] support their use (abstracts; [10] full text). Reflection-limited rejection in [19] supports the paper's use; [18] and [20] concern RF-side reflections and support it in part. [29] shows tandem couplers over about one octave. [30] supports the synthesis basis. The Kerr memo [41] and the comparison receiver [42] could not be read. The ALMA technical requirement [11] was not opened, so the 13 and 15 dB figures are unverified.

## 7. Methods

- Calibration: single short-circuit compensation, with its limits stated; no independent cold check.
- Design: coherent and recomputable in its ideal form; final geometry and lengths not reported.
- Derived figures: bounds should be read from the data and loss stated.
- Receiver test: a good usability check; it cannot isolate the hybrid's share.
- One device; no data statement.

## 8. What would settle the open questions

No Critical finding stands. For the Major ones, in order:

1. A cold thru or known two-port through the same compensation, with an uncertainty on |S31|, |S41| and phase (I-1, I-2).
2. Tabulated maximum phase imbalance and insertion loss from the existing data (I-1, I-2).
3. Image-rejection data up to 20 GHz with the minimum and its uncertainty (I-3).
4. A cascade calculation with measured S-parameters, or a run with a second hybrid (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: amplitude imbalance below 0.6 dB | established |
| C-02: phase imbalance within ±6° | established in part |
| C-03: low loss, compact | established in part |
| D-01: image rejection above 10 dB over the full band | established in part |
| D-08: hybrid does not dominate the rejection | established in part |
| E-06: practical building block | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Equal-ripple synthesis, Table I | 1 | Supported | none | High |
| A-02 | Targets give 26 dB | 1 | Supported | none | High |
| A-03 | Table II parameters | 1 | Partially Supported | Minor | High |
| A-04 | Bare line: even right, odd high | 1 | Supported | none | High |
| A-05 | Optimised 207.0 / 10.3 Ω | 1 | Partially Supported | Minor | Medium |
| A-06 | Nb has negligible RF resistance | 1 | Supported | none | Medium |
| B-01 | Cold-short residuals | 2 | Partially Supported | Minor | Medium |
| B-02 | Other ports comparable | 2 | Partially Supported | Minor | Medium |
| B-03 | Cause of discrepancies | 2 | Unsupported | Minor | High |
| C-01 | Amplitude below 0.6 dB | 2 | Supported | none | High |
| C-02 | Phase within ±6° | 2 | Partially Supported | Major | Medium |
| C-03 | Low loss | 2 | Partially Supported | Major | Medium |
| C-04 | No air bridges | 1 | Supported | none | High |
| C-05 | About −15 dB isolation and reflection | 1 | Supported | none | High |
| C-06 | Matching suitable | 2 | Partially Supported | Minor | Medium |
| D-01 | Rejection above 10 dB, full band | 2 | Partially Supported | Major | High |
| D-02 | Averages 18.5 / 21.9 dB | 2 | Supported | none | Medium |
| D-03 | Above 11 / 15 dB nearly everywhere | 2 | Supported | none | Medium |
| D-04 | Eqs. 16–17 | 1 | Contradicted | Minor | High |
| D-05 | LSB noise 10 K higher | 2 | Contradicted | Minor | High |
| D-06 | M_DSB 0.85–1.05 | 1 | Partially Supported | Minor | High |
| D-07 | Structure consistent with reflections | 2 | Supported | none | Medium |
| D-08 | Hybrid does not dominate | 2 | Partially Supported | Major | Medium |
| D-09 | Abstract 10–20 dB | 1 | Partially Supported | Minor | High |
| E-01 | Earlier Lange hybrids | 1 | Supported | none | Medium |
| E-02 | ALMA upgrade IF band | 1 | Supported | none | High |
| E-03 | Earlier receivers | 1 | Supported | none | Medium |
| E-04 | Wideband receiver toward 4–20 GHz | 1 | Cannot Evaluate | Minor | Low |
| E-05 | Less complex than Lange | 2 | Partially Supported | Minor | Medium |
| E-06 | Practical building block | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Rashid et al. 2014 | abstract | confirmed |
| C-002 | Billade et al. 2012 | abstract | confirmed |
| C-003 | Khudchenko et al. 2017 | abstract | confirmed |
| C-004 | Hesper et al. 2017 | abstract | corrected |
| C-005 | Khudchenko et al. 2023 | abstract | confirmed |
| C-006 | Khaira et al. 2022 | abstract | confirmed |
| C-007 | Malo-Gomez et al. 2009 | abstract | confirmed |
| C-008 | Carpenter et al. 2022 | full_text | corrected |
| C-009 | Cristal and Young 1965 | abstract | corrected |
| C-010 | Kerr et al., ALMA Memo 357 | none | unverified |
| C-011 | Hesper et al. 2022 | none | unverified |
| C-012 | ALMA System Technical Requirements | none | unverified |

## Appendix C: Limits of this review

- Values from Figs. 6 and 8 were digitised from the images embedded in the PDF; numerical data are not available. Overlapping traces prevented recomputing the average rejections.
- Most sources were read as abstracts only. Repository and NRAO hosts holding open copies were refused by the session's network policy.
- Verification tried one open copy of [19] on each of two other listed hosts (pure.rug.nl, repositorio.uchile.cl); both were refused by the network policy.
- [11], [41] and [42] were not opened. Background references were mostly not record-checked.
- The loaded-line recomputation assumes lossless lines and reads Table II as per metre.
- No supplementary material exists or was supplied.
- Checklist items P-18 and P-19 are unverified judgement.
