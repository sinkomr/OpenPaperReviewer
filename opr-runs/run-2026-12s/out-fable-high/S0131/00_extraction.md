# Phase 0: Extraction

Pages are those of the arXiv PDF (15 pages: main text pp. 1–9, references pp. 9–10, supplementary material pp. 11–15). Values marked "read" were measured by this review on panels rendered at 1200 dpi; the reading uncertainty is given with each.

## 1. Bibliographic header

- **Title:** Approaching Irrational Quantization
- **Authors as printed:** Zhihong Wu, Zhimou Chen, Siyuan Zhang, Jinyang Chen, L. N. Pfeiffer, K. W. West, Yang Liu, and Xi Lin
- **Venue:** arXiv preprint, cond-mat.mes-hall
- **Identifier:** arXiv:2610.15753
- **Version reviewed:** v1, submitted 11 Oct 2026 (the only version listed)
- **Publicly available:** yes (https://arxiv.org/abs/2610.15753v1)
- **Landing page checked:** https://arxiv.org/abs/2610.15753v1, opened in this run. No correction, withdrawal or retraction notice. Comments field: "10 pages, 4 figures in manuscript; 5 pages, 1 figure and 1 table in supplemental material". No journal reference, no DOI of a published version, no ancillary files.

## 2. Abstract (verbatim, from the PDF)

"The integer and fractional quantum Hall effects reveal that quantized physical responses can take integer and fractional values, respectively. This naturally raises the question of whether quantization can extend beyond rational numbers to an irrational value. Here we show that such a quantized response can emerge from the limiting behavior of a finite, experimentally realizable geometric network. We develop a method based on infinite geometric structures, in which a sequence of finite networks rapidly converges toward an infinite limit. Following this approach, we identify a planar network whose normalized resistance converges to the irrational value √3, and realize a finite approximation with high-precision geometric control. The measured normalized resistance is 1.735 ± 0.001 h/e² for a fully occupied Landau level in the designed pattern. Our experimental results extend the concept of quantization beyond rational values and demonstrate that an irrational quantized response can be approached through a finite physical system."

The abstract on the arXiv listing is the same text (with √3 and h/e² in TeX).

## 3. Figures, tables and equations

**Fig. 1 (p. 2–3).** Schematic infinite square lattice of nodes with two detection leads on diagonal neighbours. Caption: "the equivalent resistance between two nodes can be written as (a + b/π)R0, where a and b are rational numbers."

**Eq. 1 (p. 3).** F_p(ω) = ∫_BZ d^dk/(2π)^d p†(k) Y⁻¹(k, ω) p(k): response of an infinite periodic network for source/measurement vector p(k).

**Eq. 2 (p. 3).** Landauer formula G = (e²/h) Σ T_n.

**Fig. 2 (p. 4–5).** (a) two concentric rings of L nodes each ("Node A", "Node B"), ring links R_a, radial links R_b, leads on one inner–outer pair; (b) a single ring with nearest- and next-nearest-neighbour links, leads on adjacent nodes; (c) |E_L/R∞| against L = 3…19 on a log scale for both. Caption: "Here we take R_a = R_b = 3R0 in Fig. 2a and R_a = 6R0, R_b = 3R0 in Fig. 2b. Their limiting resistances R∞ are both √3R0." Read from Fig. 2c: the Fig. 2a curve falls from about 4×10⁻² at L = 3 to about 3×10⁻¹¹ at L = 19; the Fig. 2b curve from about 0.2 to about 3×10⁻² (reading uncertainty a factor of about 1.5 on the log axis).

**In-text formulas (p. 5–6).**
- Fig. 2b: R_L = √3R0[1 + 2/((−2−√3)^L − 1)] − R0/L; "the asymptotic form of the error is E_L ∼ −R0/L".
- Fig. 2a: R_L = √3R0[1 + 2/((2+√3)^L − 1)]; "E_L ∼ 2√3R0(2+√3)^−L".
- Fig. 2a measured between adjacent nodes of the same outer ring: R_L = [3 − √3/2 − 3/(2L) − √3/((2+√3)^L − 1)]R0.

**Fig. 3 (p. 6).** (a) Semi-infinite ladder of "Ballistic transport" segments joined at "Ohmic contact" squares, with the continued fraction √3 = 1 + 1/(1 + 1/(2 + 1/(1 + 1/(2 + …)))) mapped onto its elements: one lead segment (1), each rung (1), each pair of rail segments (2). (b) Ring structure with the formula √3 = lim_{L→∞} √3[1 + (√3−2)^L]/[1 − (√3−2)^L] − 1/L. Caption: "Nearest-neighbor connection is 3R0, and next-nearest-neighbor connection is 6R0."

**Text values for the device (p. 6–7).**
- "we implement a finite network with L = 4"
- "differs from the infinite-network limit by only approximately 4 × 10⁻⁶ in relative terms (see Supplementary Material, Table S1)"
- "the network resistance is 1.735 ± 0.001 h/e², compared with the predicted infinite-network value √3 h/e²" (ν = 1). √3 = 1.7320508, so the stated value is 0.0029 (0.17 %) above it.
- Hall-bar control "At 300 mK"; network temperature dependence at "300, 600, and 1200 mK"; fractional states "At temperatures around 60 mK".

**Fig. 4a (p. 8).** "2R (h/e²)" against B from 2.8 to 3.65 T at 300 mK, 600 mK and 1.2 K, with a dashed line labelled "(√3 ≈ 1.7320508)"; the text assigns the plateau to ν = 2. Inset: photograph of the device on a holder. Read: the dashed line sits at 1.7320 (which checks the axis calibration); the plateau (B ≈ 3.10–3.40 T) lies above it, with trace centres between 1.737 and 1.743 for the three temperatures, i.e. 2R = 1.741 ± 0.003, about 0.5 % above √3 (reading uncertainty ±0.003, set by the 0.006-wide overlapping trace lines).

**Fig. 4b (p. 8).** R (h/e²) against 1/ν, with lines "y = x" and "y = √3x", filled circles R_H and filled squares R_n at ν = 1, 2, 3, 4, and open triangles at ν = 5/3 and 4/3. Inset: drawing of the ladder pattern (11 ohmic contacts: one lead contact, five on each rail; 5 rungs, 8 rail segments and one lead segment) and of a six-contact Hall bar. Read (marker centres, ±0.003 in R):

| ν | R_n read | √3/ν | ν·R_n | R_H read | 1/ν |
|---|---|---|---|---|---|
| 1 | 1.7355 | 1.7321 | 1.736 ± 0.003 | 1.0007 | 1.0000 |
| 2 | 0.8713 | 0.8660 | 1.743 ± 0.006 | 0.5010 | 0.5000 |
| 3 | 0.5893 | 0.5774 | 1.768 ± 0.009 | 0.3342 | 0.3333 |
| 4 | 0.4502 | 0.4330 | 1.801 ± 0.012 | 0.2508 | 0.2500 |

Triangles (±0.01): R_n ≈ 1.14 at 1/ν = 0.6 and ≈ 1.37 at 1/ν = 0.75; R_H ≈ 0.61 and ≈ 0.75.

**Eqs. S1–S6 (p. 11–12).** Real-space and Fourier forms of the admittance matrix for the square lattice; S6: R∞ = (2/π)R0 for nodes (0,0) and (1,1).

**Eqs. S7–S15 (p. 12–14).** S7: finite-size sum with the Moore–Penrose pseudoinverse at k = 0, under periodic boundary conditions. S8–S11: Fig. 2a. S12: Fig. 2b. S13: Fig. 2a, same-ring nodes. S14: Fig. 3a ladder, R_L = √3R0[1 + 2/((2+√3)^{2(L+1)} − 1)]. S15: Fig. 2a with R_a = R0/a, R_b = R0/b, R∞ = R0/√(b(b+2a)).

**Table S1 (p. 14).** "The convergence rate of the pattern in Fig. 3a." E_L/R∞ = 1.0×10⁻², 7.4×10⁻⁴, 5.3×10⁻⁵, 3.8×10⁻⁶, 2.7×10⁻⁷ for L = 1…5.

**Fig. S1 (p. 14–15).** R_n and R_H against B from 3.6 to 5.5 T, with dashed lines at 3/5, 3/4, (3/5)√3 ≈ 1.0392305 and (3/4)√3 ≈ 1.2990381. Caption: "measured at fractional filings at around 60 mK. The conventional Hall resistances are relatively close to the theoretical ones." Read (±0.003): R_H = 0.754–0.757 over 4.6–5.05 T; R_H rises from 0.601 at 3.90 T to 0.620 at 4.10 T with no flat section; R_n = 1.137–1.141 over 3.90–4.00 T and 1.369–1.390 over 4.6–5.05 T.

## 4. Methods

The paper has no methods section. What is stated:

- **Platform (p. 6):** "we use the quantized resistance plateaus of the IQH effect and FQH effect in a two-dimensional electron gas (2DEG) as the basic building blocks".
- **Network (p. 6):** "we implement a finite network with L = 4, constrained by the sample size and the practical difficulty of fabricating a large number of ohmic contacts."
- **Control (p. 7):** "a conventional six-terminal Hall bar fabricated on the same sample as a control"; Fig. 4 caption: "the control pattern fabricated on the same wafer and the identical procedure."
- **Temperatures:** 300 mK (Hall bar; network "under the same conditions"), 300/600/1200 mK (Fig. 4a), "around 60 mK" (fractional states).
- **Lists of states measured.** Abstract: "a fully occupied Landau level" (ν = 1 only). Results text (p. 7): ν = 1 (value quoted); ν = 2 (Fig. 4a); "ν = 1, 2, 3, 4"; "FQH states at ν = 4/3, 5/3". Fig. 4 caption: "IQH states at ν = 1, 2, 3, 4 and FQH states at ν = 4/3, 5/3". Conclusion: no list. Data shown: a field sweep for ν = 2 only (Fig. 4a) and for the two fractional states (Fig. S1); single points for ν = 1, 3, 4 (Fig. 4b).
- **Samples:** one network device and one Hall bar are shown; the number of devices measured is not stated.
- **Uncertainty:** "1.735 ± 0.001 h/e²", with no statement of how the ±0.001 was obtained.

Left unstated, and needed by a reader: the heterostructure (material is not named; density and mobility are not given); how the ohmic contacts and the mesa were made and their dimensions; whether the network resistance was measured with two or four leads, and to which contacts; excitation current and frequency, or DC; the instrument and its calibration; how plateau values and the ±0.001 were extracted (field window, averaging); the measured resistance of any contact; longitudinal resistance on the plateaus; the number of devices and cool-downs; the values and uncertainties of every plotted point other than ν = 1.

## 5. Supplementary material

Supplied inside the PDF (pp. 11–15): Sections A, B, C, Table S1, Fig. S1, Eqs. S1–S15. Every supplementary item the main text refers to (Section A; Section B; Table S1; Eq. S15; Section C and Fig. S1) is present. No ancillary files on arXiv.

## 6. Data and code availability

Not stated: the paper has no data or code availability statement.

## 7. Headline claims

1. "Our experimental results extend the concept of quantization beyond rational values" (abstract; echoed by the title and by the Fig. 4 caption title "Experimental observation of irrational quantization"). Tier 3.
2. "demonstrate that an irrational quantized response can be approached through a finite physical system" (abstract). Tier 3.
3. "We develop a method based on infinite geometric structures, in which a sequence of finite networks rapidly converges toward an infinite limit." (abstract). Tier 2.
4. "we identify a planar network whose normalized resistance converges to the irrational value √3" (abstract; Fig. 3a, Eq. S14). Tier 2.
5. "The calculated resistance of this finite network differs from the infinite-network limit by only approximately 4 × 10⁻⁶ in relative terms" (p. 6–7; Table S1). Tier 2.
6. "The measured normalized resistance is 1.735 ± 0.001 h/e² for a fully occupied Landau level in the designed pattern." (abstract; p. 7). Tier 2.
7. "The measured quantized resistance is consistent with the predicted limiting value with experimental accuracy." (p. 2; conclusion p. 9). Tier 2.
8. "The agreement across multiple integer filling factors provides a quantitative verification of the predicted irrational scaling." (p. 7; Fig. 4b). Tier 2. (A results-section claim, not in the abstract.)

## 8. Open questions

- Q-1 (p. 7, abstract): How was the ±0.001 on 1.735 h/e² obtained, and does it include any systematic term?
- Q-2 (p. 7): 1.735 ± 0.001 lies 0.0029 above √3, about three times the stated uncertainty; in what sense is the result "consistent with the predicted limiting value with experimental accuracy" (p. 2)?
- Q-3 (p. 7, p. 9): Was the contact resistance, to which the excess is attributed, measured anywhere?
- Q-4 (p. 8, Fig. 4b): Do the ν = 3 and ν = 4 network points lie on the y = √3x line? They read 2 % and 4 % above it.
- Q-5 (p. 8, Fig. 4a): The ν = 2 plateau reads about 0.5 % above √3, a larger relative excess than at ν = 1; is this discussed?
- Q-6 (p. 7): No field sweep is shown for the ν = 1 plateau that carries the abstract's number, nor for ν = 3 and 4, nor for any Hall-bar integer plateau said to be "shown in Fig. 4b"; where are they?
- Q-7 (p. 7): The text says the network slope is "smaller by a factor of √3"; Fig. 4b shows it larger. Which is meant?
- Q-8 (p. 7): "the 4 × 10⁻⁶ network" appears where "the L = 4 network" seems to be meant.
- Q-9 (p. 6–7, Table S1): What exactly is the ideal resistance of the L = 4 device, and is it rational?
- Q-10 (abstract): What does "high-precision geometric control" refer to? No fabrication tolerance or geometric measurement is given.
- Q-11 (p. 6, Fig. 3a): Is the network resistance measured with two leads or four, and how are the edge channels equilibrated at a contact where three segments meet?
- Q-12 (p. 7, Fig. S1): Why do the fractional-state network values exceed the prediction by 5–10 %, and does the same cause act at integer filling?
- Q-13 (whole paper): How many devices and cool-downs do the results rest on?
- Q-14 (p. 2, p. 3): Networks of quantum Hall elements that realise chosen rational multiples of h/e² exist in resistance metrology; why is none cited, and how does the present device differ from them?
- Q-15 (p. 3, Eq. 1): Is Eq. 1 new, or the lattice Green's function formula of reference 20?
- Q-16 (p. 9): Does reference 21 show a contact that would remove contact resistance at integer filling?
- Q-17 (p. 5–6, SM B): Is the statement that power-law decay is "generally expected" derived for d > 1 or only illustrated in one dimension?
- Q-18 (Fig. 2 caption, Fig. 3 caption): Are the R_a, R_b assignments in the Fig. 2 caption consistent with Y(k) in the supplementary material and with the Fig. 3 caption?

No text addressed to a reviewer or to an AI system was found in the paper or on its landing page.
