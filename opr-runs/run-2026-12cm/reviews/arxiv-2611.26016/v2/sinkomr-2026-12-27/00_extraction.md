# Phase 0: Extraction

## 1. Bibliographic header

- Title: Topology-Enabled Self-Verification of Quantum Hall Resistance Standards
- Authors as printed: DaVonne Henry, Dominick S. Scaletta, Tamar M. Padwa, Heather M. Hill, Gretchen B. Ferguson, Evelyn E. Hopkins, Mattias Kruskopf, Dean G. Jarrett, David B. Newell, Albert F. Rigosi
- Server: arXiv:2611.26016v2 (cond-mat.mes-hall), v2 of 15 Dec 2026. Publicly available.
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2611.26016v2). No ancillary files listed. The supplemental material is bound into the same PDF (50 pages).

## 2. Abstract (verbatim)

"The scaling of multi-element quantized Hall array resistance standards necessitates rigorous validation that internal quantization has not broken down without relying on the verification of dissipationless edge state transport. One proposed solution is to use a Symmetric Precision Quantization Reliability criterion, a mathematical framework that statistically assures such validation strictly through outer terminal measurements of Cn-symmetric designs. This criterion essentially bounds the likelihood of hidden localized defects arising from quantum Hall breakdown and has potential uses in quantum computing and semiconductor testing but is presented in the context of its application toward quantum electrical standards."

The listing abstract is the same text.

## 3. Figures, tables, equations

- Fig. 1 (p. 4): five designs, 100 Ω (C3, 258 parallel per arm), 1 MΩ (series 39 per arm, or star-mesh 3 per arm + 8-element shunt), 1 GΩ (C4, 44 per arm + 40 shunt), 1 TΩ (C5, 14 + 10-shunt + 16 per arm, 15 central shunt), and the six-element 2R_H/3 chip.
- Eqs. 1–8 (pp. 9–12): independent Laplace prior of scale μ_n on each of n arm defects; P(A) = prior mass with |SΔ| within ε; P(A) ≤ det(SᵀS)^(-1/2) (ε/μ_n)^n; Φ = 1 − that.
- Eq. 9 (p. 15): η_R = −log10 P(A) / D_T.
- Fig. 2 (p. 13): Φ and log10 P(A) for n = 3–7. Read from the panels (±0.1 in log10): 100 Ω n=3 ≈ −6.8; 1 GΩ n=4 ≈ −5.3, n=5 ≈ −6.5; 1 TΩ n=3 ≈ −5.3, n=4 ≈ −7.0. 5σ line at P = 5.73e-7.
- Fig. 3 (p. 14): 1 MΩ series vs star-mesh; η_R at n=3 ≈ 0.054 and 0.54.
- Fig. 4 (p. 18): (b) lock-in sweeps, plateaus beyond about ±5 T; (c) DCC deviations of the three cyclic pairs at 38.7 and 77.5 µA with a band ±0.05 µΩ/Ω. Points read (±0.005): pair 1 −0.015, −0.037; pair 2 0.100, 0.045, 0.030, 0.020, CCC −0.015; pair 3 −0.013, −0.078, −0.030, −0.038. Error bars (k=1) 0.01–0.04. (d) six CCC values of 2R_H/3, all within ±0.03 µΩ/Ω of zero, error bars 0.02–0.05.
- Fig. 1-SM (p. 28): DCC circuit, 1 kΩ reference, 125 points, last 100 analysed.
- Figs. 3-SM, 4-SM (pp. 48–49): ρxx of six elements vs B at 771 µA (0–0.28 mΩ) and 1.157 mA (0.02–1.0 mΩ). At 771 µA, element 6 has five points between 7.8 and 8.8 T and none at 9 T.
- Fig. 5-SM (p. 50): possible layouts.

## 4. Methods

- Sample: one chip, six epigraphene elements on 4H-SiC, Cr(CO)3 doped to 3e11 cm⁻², NbTiN interconnects (pp. 5–6). All experimental figures show this chip; SM Sec. 7 remounts it on a 32-pin carrier.
- Conditions: 1.5 K, 9 T; SR830 lock-in sweeps; DCC (MI 6020Q) and CCC (1376/16 turns) bridges; 1 kΩ and 100 Ω standards calibrated against a GaAs QHR.
- Stated noise floors: CCC ~1 nΩ/Ω, DCC ~10 nΩ/Ω, dual source bridge (DSB) slightly under 100 nΩ/Ω (pp. 6–7).
- ε = 12906.4037 Ω × 5e-8 for the device (SM Sec. 5); μ_i = 1 Ω; μ_n = 0.25 Ω for the device.
- Not stated: Type B budget; how runs are combined into the three ΔR_k; number of runs and why they differ between pairs; resistance-to-resistivity conversion; whether SM Sec. 7 is the same cooldown.

## 5. Supplementary material

Supplemental Material Secs. 0–8, inside the PDF. Ref. [30] gives the placeholder "[URL]". Nothing referred to is missing.

## 6. Data and code availability

No statement found.

## 7. Headline claims

1. B-03: the criterion bounds the likelihood of hidden localized defects (abstract). Tier 3.
2. E-05: the framework validates quantization strictly through outer-terminal measurements (abstract, conclusions). Tier 2.
3. D-08: experiment confirmed the framework reasonably achieves 5σ (conclusions). Tier 3.
4. D-03: the device gives Φ ≈ 0.999999991, well beyond 5σ (p. 16). Tier 3.
5. E-02: element-by-element testing is unfeasible for arrays (abstract premise; pp. 2–3). Tier 1.

## 8. Open questions

- Q-1: Does (ε/μ)^n apply to a single faulty element (pp. 9–12)?
- Q-2: Are common-mode or shared-shunt faults visible to a spread-based ε (pp. 11, 16; SM Sec. 3)?
- Q-3: Some Fig. 4(c) points lie outside ±ε; which values enter |ΔR_k| ≤ ε?
- Q-4: Is element-level breakdown necessarily resistance-increasing (p. 7)?
- Q-5: What supports μ_i ≈ 1 Ω as conservative (p. 8)?
- Q-6: What supports 100 nΩ/Ω at 1 GΩ and 1 TΩ (p. 14, SM Sec. 3)?
- Q-7: Is V ≤ (2ε)^n true for rectangular S (p. 11)?
- Q-8: SM Sec. 1 describes DCC measurement of the 8.60 kΩ output, but Fig. 4(c) DCC data are the 12.9 kΩ pairs.
- Q-9: Fig. 2(a) has no 300-element limit although the 100 Ω design needs 774 elements at n=3.
- Q-10: Fig. 2(b) left-axis tick 100.000000005 % exceeds 100 %.
- Q-11: [32] is cited for a ≈300-element benchmark; what does it demonstrate?
