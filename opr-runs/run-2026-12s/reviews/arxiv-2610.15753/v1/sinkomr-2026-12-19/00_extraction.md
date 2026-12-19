# Phase 0: Extraction

Page numbers are those of the 15-page PDF of arXiv v1 (main text pp. 1-10, supplementary material pp. 11-15). Values read off plots were read from panels rendered at 400 dpi.

## 1. Bibliographic header

- **Title:** Approaching Irrational Quantization
- **Authors as printed:** Zhihong Wu, Zhimou Chen, Siyuan Zhang, Jinyang Chen, L. N. Pfeiffer, K. W. West, Yang Liu, Xi Lin
- **Server and identifier:** arXiv:2610.15753 [cond-mat.mes-hall]; version reviewed: v1, submitted 11 Oct 2026 (the only version listed)
- **Public:** yes (https://arxiv.org/abs/2610.15753v1)
- **Arxiv listing comments:** "10 pages, 4 figures in manuscript; 5 pages, 1 figure and 1 table in supplemental material"
- **Notices on the landing page:** none found. The abstract page (opened 2026-12-19) shows no correction, expression of concern, withdrawal or retraction, no journal reference and no DOI other than the arXiv-issued one. No ancillary files are listed.

## 2. Abstract (verbatim, p. 1)

"The integer and fractional quantum Hall effects reveal that quantized physical responses can take integer and fractional values, respectively. This naturally raises the question of whether quantization can extend beyond rational numbers to an irrational value. Here we show that such a quantized response can emerge from the limiting behavior of a finite, experimentally realizable geometric network. We develop a method based on infinite geometric structures, in which a sequence of finite networks rapidly converges toward an infinite limit. Following this approach, we identify a planar network whose normalized resistance converges to the irrational value √3, and realize a finite approximation with high-precision geometric control. The measured normalized resistance is 1.735 ± 0.001 h/e² for a fully occupied Landau level in the designed pattern. Our experimental results extend the concept of quantization beyond rational values and demonstrate that an irrational quantized response can be approached through a finite physical system."

The abstract on the arXiv listing is word for word the same as in the PDF.

## 3. Figures, tables and equations

- **Fig. 1 (p. 2 figure, p. 3 caption).** Schematic of a square-lattice network. Caption states the equivalent resistance between two nodes of the infinite square lattice of equal resistors R0 is (a + b/π)R0 with a, b rational.
- **Eq. 1 (p. 3).** F_p(ω) = ∫_BZ d^dk/(2π)^d p†(k) Y⁻¹(k,ω) p(k): infinite periodic network response (derivation in Suppl. A, Eqs. S1-S6). Eq. S6: R∞ = R0 ∬ dk_x dk_y/(2π)² [1 − cos(k_x+k_y)]/(2 − cos k_x − cos k_y) = (2/π) R0 (p. 12).
- **Eq. 2 (p. 3).** Landauer formula G = (e²/h) Σ T_n.
- **Fig. 2 (p. 4 figure, p. 5 caption).** (a) two-layer concentric-ring ladder, nearest-neighbour only, R_a = R_b = 3R0, exponential finite-size error; (b) single ring with nearest- and next-nearest-neighbour links, R_a = 6R0, R_b = 3R0, power-law error; (c) |E_L/R∞| versus L, 2 ≤ L ≤ 20, log scale: Fig. 2a curve falls from about 2×10⁻² (L = 3) to about 10⁻¹¹ (L = 19) in a straight line; Fig. 2b curve stays near 10⁻² to 10⁻¹. Both have R∞ = √3 R0. Text-stated closed forms (p. 5): R_L = √3R0[1 + 2/((2+√3)^L − 1)] for 2a (Eq. S11, p. 13); R_L = √3R0[1 + 2/((−2−√3)^L − 1)] − R0/L for 2b (Eq. S12); error E_L ~ 2√3R0(2+√3)^(−L) for 2a and ~ −R0/L for 2b. Measuring between two adjacent nodes on the same outer ring of 2a gives a 1/L error (Eq. S13).
- **Fig. 3 (p. 6).** (a) semi-infinite ladder labelled "Ohmic contact" (yellow squares) and "Ballistic transport" (grey links), with the continued fraction √3 = 1 + 1/(1 + 1/(2 + 1/(1 + 1/(2 + …)))) drawn on it; "This can be viewed as Fig. 2a cut in half." (b) three-layer concentric ring with power-law error, "more difficult to realize".
- **Eq. S14 and Table S1 (pp. 13-14).** R_L = √3R0[1 + 2/((2+√3)^(2(L+1)) − 1)] for the Fig. 3a pattern. Table S1: E_L/R∞ = 1.0×10⁻² (L = 1), 7.4×10⁻⁴ (2), 5.3×10⁻⁵ (3), 3.8×10⁻⁶ (4), 2.7×10⁻⁷ (5). Text (p. 6-7): the L = 4 network "differs from the infinite-network limit by only approximately 4 × 10⁻⁶".
- **Eq. S15 (p. 14).** R_∞ = R0/√(b(b+2a)) for R_a = R0/a, R_b = R0/b; "√2R0" for a = 1/4, b = 1/2.
- **Fig. 4a (p. 8).** Network resistance, plotted as "2R (h/e²)", against B (2.8-3.65 T) at 300 mK, 600 mK, 1.2 K; dashed line at √3 ≈ 1.7320508. Plateau between about 3.05 T and 3.4 T for all three temperatures; plateau level read as 2R ≈ 1.740 ± 0.003 h/e² (dashed line at 1.7315 on the same scale, offset about +0.009), so R(ν = 2) ≈ 0.870 ± 0.002 h/e² against √3/2 = 0.866. The edge of the plateau on the high-field side moves to lower B with rising temperature. Inset: photograph of the device on a holder. Curves carry no error bars. No ν = 1 trace is shown anywhere in the paper.
- **Fig. 4b (p. 8).** R (h/e²) against 1/ν; red line y = x ("R_H", conventional Hall control, black circles), blue line y = √3 x ("R_n", network, black squares), FQH points (open triangles) at ν = 4/3 and 5/3. Read from the 400 dpi crop (reading uncertainty about ±0.004 h/e²):

| ν | R_H read | R_H expected | R_n read | √3/ν expected | R_n offset |
|---|---|---|---|---|---|
| 1 | 1.000 | 1 | 1.737 | 1.732 | +0.005 (+0.3 %) |
| 2 | 0.50 | 0.5 | 0.871 | 0.866 | +0.005 (+0.6 %) |
| 3 | 0.33 | 0.333 | 0.588 | 0.577 | +0.011 (+1.8 %) |
| 4 | 0.25 | 0.25 | 0.449 | 0.433 | +0.016 (+3.7 %) |
| 5/3 (open) | 0.615 | 0.6 | 1.145 | 1.039 | +0.105 (+10 %) |
| 4/3 (open) | 0.758 | 0.75 | 1.381 | 1.299 | +0.082 (+6.3 %) |

  No error bars. Inset: layout of the network pattern (a ladder with about eleven yellow contact pads) and the Hall-bar control pattern, "fabricated on the same wafer and the identical procedure". Caption: data "include IQH states at ν = 1, 2, 3, 4 and FQH states at ν = 4/3, 5/3".
- **Text values for Fig. 4 (p. 7):** "the network resistance is 1.735 ± 0.001 h/e², compared with the predicted infinite-network value √3 h/e²" (ν = 1); the offset from √3 is +0.0029 (2.9 times the quoted ±0.001; 1.7×10⁻³ relative, about 76 Ω). Control Hall bar: six terminals, 300 mK, "several well-developed IQH plateaus are observed, as shown in Fig. 4b" (Fig. 4b shows no field sweep). Temperature series at ν = 2 at 300, 600, 1200 mK. FQH measured "around 60 mK".
- **Fig. S1 (p. 14 figure, p. 15 caption).** R_H and R_n against B (3.6-5.5 T) at around 60 mK. R_H plateaus read 0.61 (3/5 line) and 0.757 (3/4 line); R_n plateaus read about 1.14 at ν = 5/3 (dashed line at (3/5)√3 = 1.0392305) and about 1.38 at ν = 4/3 (dashed line at (3/4)√3 = 1.2990381); no R_n plateau coincides with the dashed lines. Caption: "The conventional Hall resistances are relatively close to the theoretical ones." Field positions of plateaus imply density about 1.5×10¹¹ cm⁻² (ν = 2 at about 3.2 T; calculated, not stated in the paper).

## 4. Methods (as stated)

There is no Methods section. What is stated:

- A two-dimensional electron gas ("2DEG", p. 6; the wafer and its source are not described); "a conventional six-terminal Hall bar fabricated on the same sample as a control" (p. 7); Fig. 4b caption: control pattern "fabricated on the same wafer and the identical procedure".
- Network: L = 4 pattern of Fig. 3a, "constrained by the sample size and the practical difficulty of fabricating a large number of ohmic contacts" (p. 6); ohmic contacts at nodes, ballistic (quantum Hall) links between them (Fig. 3a legend).
- Temperatures: 300 mK (ν = 1 network, Hall control), 300/600/1200 mK (ν = 2 network), "around 60 mK" (FQH). Fields 2.8-5.5 T shown.
- Quoted uncertainty: ±0.001 h/e² on the ν = 1 value; no stated origin.
- The network design values are derived analytically in Suppl. A-B (Eqs. S1-S15); numerical values in Table S1.

**Samples listed:** one network device (L = 4, Fig. 3a pattern) and one Hall-bar control, same wafer. Abstract: "the designed pattern"; Results: "a conventional six-terminal Hall bar … as a control" and "the quantum network"; Fig. 4b caption: "the device pattern used to realize the quantum network and the control pattern". Figures show data for both. The number of devices measured, cooldowns and contacts per device are not stated.

**Left unstated:** wafer structure, density, mobility; how R0 (a bar between two contacts, h/(νe²)) is mapped onto the lithographic pattern and which resistor values the L = 4 pattern uses (the Fig. 3a continued fraction implies elements of R0 and 2R0 only; Fig. 2 uses 3R0, which would need elements of 3R0); the number of nodes and contacts and which two contacts were measured; whether the measurement is two- or four-terminal (the text implies contact resistance enters the network value, so at least partly two-terminal); the Hall-bar measurement geometry; excitation current, frequency, lock-in settings, how ±0.001 was derived; a calibration reference for the instrument; temperature calibration; the ν = 1 trace; reproducibility across cooldowns or devices; ν-dependent contact quality; how the "finite ohmic contact resistance" was estimated; fabrication details (lithography, etching or gating, contacts); data and code availability.

## 5. Supplementary material

Supplied and included in the PDF (pp. 11-15): Sections A (integral calculation), B (finite-size error analysis), C (fractional fillings), Table S1, Fig. S1, Eqs. S1-S15. The main text refers to "Supplementary Material, Section A", "Section B", "Table S1", "Section C and Fig. S1", "Eq. S15"; all are present. No ancillary files are listed on arXiv. Nothing referred to is missing.

## 6. Data and code availability

None stated.

## 7. Headline claims

1. H1. "Here we show that such a quantized response can emerge from the limiting behavior of a finite, experimentally realizable geometric network." (Abstract; p. 1). Tier 3.
2. H2. "we identify a planar network whose normalized resistance converges to the irrational value √3" (Abstract; Fig. 3a, Eq. S14). Tier 1.
3. H3. "realize a finite approximation with high-precision geometric control" (Abstract; p. 6-7, Table S1). Tier 2.
4. H4. "The measured normalized resistance is 1.735 ± 0.001 h/e² for a fully occupied Landau level in the designed pattern." (Abstract; p. 7, Fig. 4b). Tier 2.
5. H5. "The measured quantized resistance is consistent with the predicted limiting value with experimental accuracy." (p. 2; Intro). Tier 2.
6. H6. "The agreement across multiple integer filling factors provides a quantitative verification of the predicted irrational scaling." (p. 7; Fig. 4b). Tier 2.
7. H7. "Our experimental results extend the concept of quantization beyond rational values and demonstrate that an irrational quantized response can be approached through a finite physical system." (Abstract; p. 1). Tier 3.
8. H8. "A sequence of finite systems may possess rational or otherwise conventional responses at every finite size while converging to an irrational value in the infinite-size limit." (p. 9; conclusion). Tier 1.

## 8. Open questions

- Q-1. The ν = 1 value 1.735 ± 0.001 is 2.9 times its stated uncertainty above √3 (p. 7); is "consistent with … experimental accuracy" (p. 2) meant at that level? How was ±0.001 obtained? (pp. 1, 7)
- Q-2. No ν = 1 network trace is shown; Fig. 4a is ν = 2 with the axis "2R". Where does the 1.735 come from? (pp. 7-8)
- Q-3. The network points at ν = 3 and 4 read +1.8 % and +3.7 % above √3/ν in Fig. 4b, growing with ν, while R_H sits on the line; does that fit "consistently follow this scaling" and a contact-resistance explanation that adds a roughly fixed resistance? (pp. 7-8)
- Q-4. Is the text's "slope smaller by a factor of √3" (p. 7) correct, given Fig. 4b shows the network slope larger by √3?
- Q-5. "Several well-developed IQH plateaus are observed, as shown in Fig. 4b" (p. 7): Fig. 4b has no field sweep; where is the control Hall-bar raw data, and what is its accuracy at the ±0.001 level? (p. 7)
- Q-6. How is the L = 4 lithographic pattern (Fig. 4b inset) related to Eq. S14 and Table S1 (resistor values, which nodes are measured, how many sections)? Fig. 3a is not a copy of Fig. 2a, which has 3R0 links. (pp. 5-7, 13-14)
- Q-7. Is the measurement two-terminal or four-terminal? If four-terminal, why does contact resistance enter (p. 7)? If two-terminal, what is the estimated contact resistance?
- Q-8. The temperature series (Fig. 4a) is at ν = 2 only, and the ν = 1 and 3, 4 values are at one temperature; the FQH data are at 60 mK, a different cooldown condition (pp. 7-8, 14).
- Q-9. The network at ν = 4/3 and 5/3 is 6 % and 10 % above √3/ν (Fig. S1, p. 14), larger than the uncertainty; the text gives two untested explanations (p. 7). Does this limit the "irrational quantization" claim to integer states?
- Q-10. The paper says it is "an open question" whether such responses constitute "a distinct form of quantization" (p. 9) while the title and abstract say "irrational quantized response"; which is the claim?
- Q-11. Every finite network of ideal quantum-Hall resistors has a rational resistance in units of h/(νe²) (the paper says so on p. 9). With ±0.001 resolution, what in the data distinguishes √3 from nearby rationals (for example 26/15 = 1.7333 or the exact ideal L = 4 value)?
- Q-12. No data or code availability statement; no Methods section; no wafer or device parameters.
- Q-13. Reference 21 is cited for "density-mismatch junctions" as artificial contacts (p. 9); does the cited work report that? Also the relevance of existing quantum Hall array resistance work (multi-terminal QHE networks) is not discussed.
- Q-14. Fig. 4b caption lists "IQH states at ν = 1, 2, 3, 4 and FQH states at ν = 4/3, 5/3" but the FQH plateaus and the Hall control are at about 60 mK, other points at 300 mK; are the two sets from the same device and cooldown?

No text addressed to a reviewer or to an AI system was found.
