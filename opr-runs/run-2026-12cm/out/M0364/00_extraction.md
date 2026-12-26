# Phase 0: Extraction map

## 1. Bibliographic header

- **Title:** Partition-Resolved Self-Diagnosing Quantum Hall Arrays using Star-Mesh Topologies
- **Authors (as printed):** DaVonne Henry, Dominick S. Scaletta, Tamar M. Padwa, Gretchen B. Ferguson, Evelyn E. Hopkins, Heather M. Hill, Dean G. Jarrett, David B. Newell, Albert F. Rigosi
- **Venue:** arXiv preprint (cond-mat.mes-hall), 43 pages including Supplemental Material
- **Identifier and version:** arXiv:2611.41352v1, submitted 30 Nov 2026
- **Public:** yes
- **Notices:** none found on https://arxiv.org/abs/2611.41352v1 (no withdrawal or comment; one version listed); no ancillary files listed.

## 2. Abstract (verbatim)

"The use of quantized Hall array resistance standards requires verifying that element quantization has not broken down without exhaustive per-element testing. Here, a Sequential Precision Quantization Reliability criterion is extended to arbitrarily partitioned, subarray-resolved topologies. By mapping resistance deviations to non-uniform observation windows, two-terminal boundary verification is enabled. Epitaxial graphene devices are measured to provide practical knowledge for intuiting acceptable levels of confidence derived from the SPQR criterion. Furthermore, these analyses demonstrate that star-mesh configurations suppress the probability of undetected breakdown by several orders of magnitude, comfortably approaching or surpassing a proposed 5σ metrological threshold."

The arXiv listing shows the same abstract.

## 3. Figures, tables and equations

- **Fig. 1, p. 7:** (a) 79-element device (39 + 39 series arms, 1-element shunt); (b) proposed n = 4 star (7, 78, 96, shunt 1), terminals T1, T2, T3, G; (c) proposed n = 5 ladder (78, 9, 88, shunts 1, 1), terminal dots at T1, T3, G1, G2, internal nodes A, B; (d) proposed n = 5 star (3, 3, 31, 31, shunt of 8 in parallel).
- **Fig. 2, p. 11:** 101-element device (50 + 50 + 1); optical image, layout, magnetoresistance of 100-element (≈1.29 MΩ) and 51-element (≈658 kΩ) paths.
- **Fig. 3, p. 12:** source-measure unit (SMU) data, 5 to 20 µA, four currents. (a) 100-element path, stated std 3564.122 µΩ/Ω. (b) two 51-element paths, pooled std 8290.45817 µΩ/Ω; point values ≈ +1600 to +2300 µΩ/Ω (black) and −4100 to −4700 µΩ/Ω (red), ± 200 µΩ/Ω reading uncertainty.
- **Fig. 4, p. 14:** dual source bridge (DSB) time series. (a) 40-element path, 9 points, std 30.5 µΩ/Ω; (b) 78-element path, 13 points, std 1.257 µΩ/Ω, plotted mean line 0.86 ± 0.05 µΩ/Ω; (c) Y-Δ output (≈20.6 MΩ), 23 points, std 10.7 µΩ/Ω, mean line 6.5 ± 0.5 µΩ/Ω. Only one of the two arm-plus-shunt paths is plotted.
- **Eq. 1-2, p. 6:** Laplace prior and probability of artificiality P(A).
- **Eq. 3, p. 8:** Φ ≈ 1 − ε1ε2ε3/(√det(SᵀS) µn³) = 1 − ε1ε2ε3/(2µn³).
- **Eq. 4, p. 9:** Φ ≈ 1 − εΔε78ε40/(1521 µa²µs).
- **Eq. 5-6, p. 10:** exact integral; equal-window closed form.
- **Table S1, p. 40:** P(A) for the proposed designs. Design 1 series 7.677e-8, Y-Δ I-III 2.036e-9, 3.110e-9, 1.691e-9; 2A series 1.469e-11, star-mesh 3.411e-12, DSB-opt 5.157e-12; 2B series 1.416e-18, Y-Δ 10 MΩ 6.442e-17, Y-Δ 3-decade 2.705e-14.
- **Values in text (pp. 13-15):** ε100 ≈ 4600 Ω, ε51 ≈ 5457 Ω; ε40 = 15.75 Ω, ε78 = 1.27 Ω, εΔ = 220.82 Ω; µn = 1 Ω; P(A)sub = 0.5408 (Φ = 45.92 %); ΦY-Δ = 0.927; ideal P(A)Y-Δ = 7.05e-8.
- **SM p. 31:** determinant-scaled P(A) = 7.11e-4 (Φ = 99.929 %); direct integration 0.0730 (two-sided) and 0.0551 (nonnegative prior); ideal floors 1 nΩ/Ω CCC (40-element), 100 nΩ/Ω DSB.
- **SM pp. 33-39:** in-text P(A) values 7.6765e-11, 2.0364e-12, 3.1100e-12, 1.6913e-12 (n = 4); 1.4688e-14, 3.4112e-15, 5.1572e-16, "28.5-fold" (2A); 1.4155e-18, 2.7052e-16, 6.442e-17 (2B).
- **SM p. 42, Fig. 1-SM:** lithographic layouts of the three proposed designs.

## 4. Methods

- Monolayer epitaxial graphene on 4H-SiC, Ar, 1900 °C; Pd/Au etch mask; NbTiN interconnects; Cr(CO)3 doping (p. 4).
- SMU Keithley 2612A, cryogenic system at 1.6 K (p. 4); DSB at and above MΩ, Fluke 742A 1 MΩ and 10 MΩ standards "whose exact values were determined at around the time" of the measurements (p. 4).
- LTspice to verify expected resistances (p. 3). Bridge "operated in a 1:1 range (or 2.06:1 for the Wye-Delta) configuration" (SM p. 23).
- ε = standard deviation of repeated measurements × nominal resistance; µ = 1 Ω; Laplace prior.
- **Sample lists:** abstract "Epitaxial graphene devices"; Sec. IV (p. 10) "two EG-based QHARS devices were fabricated and measured (Fig. 1 (a) and Fig. 2)"; Sec. IV.A 101-element (SMU); Sec. IV.B 79-element (DSB); SM p. 23 "Measurements were performed for two arrays in the main text using a dual source bridge (DSB)"; conclusions "nanofabricated epitaxial graphene QHARS devices". Fig. 2-3 show the 101-element device, Fig. 4 the 79-element one.
- **Unstated:** uncertainty of the standard resistors; uncertainty budget for offsets; DSB excitation voltage or current, reversal and settling scheme; why the three time series differ in length; magnetic field and temperature during the DSB runs; longitudinal resistance of any element; how the SMU point error bars enter the pooled standard deviation; whether the second 40-element path was measured.

## 5. Supplementary material

Supplied within the PDF (pp. 21-43). All supplementary items the main text refers to are present.

## 6. Data and code availability

No statement; neither data nor code is offered.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | SPQR criterion extended to arbitrarily partitioned topologies | Abstract; Concl. | 2 |
| H2 | Φ is a confidence that the array has not broken down | Sec. III | 3 |
| H3 | Two-terminal boundary verification is enabled | Abstract | 3 |
| H4 | SMU characterization saturates at Φ → 0 | Sec. IV.A; Concl. | 1 |
| H5 | Measured Y-Δ result ΦY-Δ = 0.927 | Sec. IV.B | 2 |
| H6 | Star-mesh configurations suppress the probability of undetected breakdown | Abstract | 2 |
| H7 | The suppression is by several orders of magnitude | Abstract; Concl. | 3 |
| H8 | Approaching or surpassing 5σ | Abstract | 3 |
| H9 | Four- and five-partition single chips give decadic outputs over up to six orders while exceeding 5σ | Concl. | 2 |

## 8. Open questions

- Q-1: Does the measured ratio P(A)sub/P(A)Y-Δ support "several orders of magnitude"? (pp. 14-16)
- Q-2: Which single-element faults would pass all three measured windows? (p. 13)
- Q-3: Was the second 40-element path measured? "Applying ε40 = 15.75 Ω twice". (p. 14, Fig. 4)
- Q-4: Are offsets (0.86 and 6.5 µΩ/Ω mean) inside a stated uncertainty budget? (Fig. 4)
- Q-5: Do the SM in-text P(A) values agree with Table S1? (pp. 33-40)
- Q-6: Is the determinant scaling to 7.11e-4 consistent with the direct integration 0.0730? (p. 31)
- Q-7: Do the cited works support µ ≈ 1 Ω? (p. 5)
- Q-8: Do the cited works support a DSB noise floor slightly under 100 nΩ/Ω? (p. 4)
- Q-9: Which contacts reach the internal nodes used by the ladder design paths? (Fig. 1c; p. 35; Fig. 1-SM)
- Q-10: How does the result move with µ and with the prior? (throughout)
- Q-11: Is P(A), a prior probability, the probability of undetected breakdown? (p. 6)
- Q-12: Does star-mesh beat series paths at equal noise floors? (pp. 14, 39)
- Q-13: Reference [13] title and [23] year differ from the records. (pp. 19-20)

No text addressed to a reviewer or an AI system was found.
