# Phase 0: Extraction

Page numbers are those printed on the arXiv PDF (13 pages): main text pp. 1-4, Supporting Information (SI) pp. 5-12, reference list pp. 11-13. Values read off plots were read from panels cropped at 400 dpi.

## 1. Bibliographic header

- **Title:** A Transport Framework for Evaluating Nanoscale Interconnect Materials
- **Authors (as printed):** Md. Rafiqul Islam; Patrick E. Hopkins (Dept. of Mechanical and Aerospace Engineering, Dept. of Materials Science and Engineering, Dept. of Physics, University of Virginia)
- **Venue / identifier:** arXiv preprint, arXiv:2609.06170 [cond-mat.mtrl-sci], v1, submitted 5 Sep 2026. DOI 10.48550/arXiv.2609.06170.
- **Version reviewed:** v1 (the only version), PDF of 13 pages containing the main text and the SI.
- **Publicly available:** yes.
- **Notices on the landing page** (https://arxiv.org/abs/2609.06170v1, opened 2026-12-18): no correction, expression of concern, withdrawal or retraction notice; no ancillary files listed (only PDF, HTML and TeX source links).

## 2. Abstract (verbatim)

"As CMOS technology continues to scale, metallic interconnects increasingly limit circuit performance through rising resistivity, self-heating, and reliability degradation. Although several alternative metals have been proposed, a quantitative framework for evaluating their transport performance under nanoscale confinement remains unavailable. Here, we establish a transport framework by combining independently measured thermal and electrical conductivities with normalized and unnormalized transport figures of merit. We apply this framework to Cu, Ru, W, Co, Ir, and Mo thin films using new steady-state thermoreflectance measurements of Mo, Co, and Ir together with previously reported Cu, Ru, and W data. While Cu exhibits the highest intrinsic transport performance, its effective performance is substantially reduced by thickness scaling and Ta liner resistance. In contrast, Ru and Mo maintain favorable transport properties while enabling barrierless integration, identifying them as promising candidates for next-generation CMOS interconnects."

The arXiv listing abstract is identical apart from a missing final full stop.

## 3. Figures, tables and equations

**Fig. 1 (p. 1).** Schematic of scattering processes in laser-excited metallic thin films. No data.

**Eq. 1 (p. 2).** FOM = lambda_bulk^-2 (1/lambda_bulk + 1/d)^-2, i.e. (lambda(d)/lambda_bulk)^2 = 1/(1 + lambda_bulk/d)^2. **Eq. 2 (p. 2):** lambda(d) = (1/lambda_bulk + 1/d)^-1. Derivation in SI Eqs. S1-S9 (p. 5-6): assumes (i) Wiedemann-Franz for the electronic part of kappa, (ii) Matthiessen's rule, (iii) kappa(d) ∝ lambda(d) and sigma(d) ∝ lambda(d) (S5), kappa_bulk sigma_bulk ∝ lambda_bulk^2 (S8); interface and adhesion-layer effects neglected.

**Fig. 2a (p. 2).** Model curves of Eq. 1 against thickness (0-100 nm) for Co, Ru, Ir, Mo, W, Cu. Text values: lambda_bulk(Cu) ≈ 39.9 nm, Ru ≈ 6 nm, Co ≈ 11.8 nm, Ir ≈ 7.1 nm, taken from Ref. [12]; Mo and W values are not stated. Values read from the plot (±0.01):

| Metal | d = 20 nm | d = 40 nm | d = 100 nm |
|---|---|---|---|
| Co | 0.62 | 0.775 | 0.90 |
| Ru | 0.575 | 0.745 | 0.885 |
| Ir | 0.545 | 0.72 | 0.875 |
| Mo | 0.41 | 0.61 | 0.81 |
| W | 0.315 | 0.52 | 0.75 |
| Cu | 0.115 | 0.25 | 0.51 |

**Fig. 2b (p. 2).** "[kappa(d)·sigma(d)]/[kappa_bulk·sigma_bulk]" against film thickness for Cu as-deposited and annealed, Ru as-deposited and annealed, W, Ir, Co, Mo. No error bars. Caption: "The plotted data correspond to the nominal thermal and electrical conductivities used in the analysis." Values read from the plot (±0.02, thickness ±2 nm):
- Mo: 1.00 (25 nm), 1.20 (50 nm), 1.00 (100 nm). Ir: 0.94 (25), 1.10 (50), 1.00 (100). Co: 0.74 (25), 0.96 (50), 1.00 (100).
- Ru as-deposited and annealed: ≈0.71 (30), ≈0.84 (50), 1.00 (100). W: 0.88 (20), 0.88 (25), 1.00 (30).
- Cu as-deposited: 0.38 (27), 0.43 (43), 0.82 (57), 1.00 (110). Cu annealed: 0.12 (27), 0.48 (43), 0.65 (57), 0.92 (110), 1.00 (118).
- Every dataset that has a thickest film (Cu 110/118 nm; Ru, Ir, Co, Mo 100 nm) takes the value 1.00 there; Mo at 50 nm (1.20) and Ir at 50 nm (1.10) exceed 1.

**Fig. 3 (p. 4).** kappa·sigma in W S m^-2 K^-1, log axis 1e7-1e11 for (a) and (b), linear axis 2e8-9e8 for (c). No error bars. Caption: "The data in the figure represent the nominal thermal and electrical conductivities used in the transport analysis." Values read (factor ≈1.1 reading uncertainty on the log panels, ±0.1e8 on the linear panel):
- (a) Cu as-deposited ≈5.7e9 (27 nm), 6.5e9 (43), 1.2e10 (57), 1.5e10 (110); Cu annealed ≈2.0e9 (27), 7.7e9 (43), 1.05e10 (57), 1.5e10 (110), 1.6e10 (118). Co ≈4.4e8 (25), 5.7e8 (50), 5.9e8 (100). Ru annealed ≈3.8e8 (30), 4.5e8 (50), 5.3e8 (100); Ru as-deposited ≈2.6e8 (30), 3.0e8 (50), 3.5e8 (100). Mo ≈2.9e8 (25), 3.5e8 (50), 2.9e8 (100). Ir ≈2.2e8 (25), 2.6e8 (50), 2.3e8 (100). W ≈4.5e8 (20) and 5.2e8 (30).
- (b) 3 nm Ta included for Cu: as-deposited ≈1.1e9 (27 nm), 1.6e9 (43), 3.1e9 (57), 5.5e9 (110); annealed ≈3.6e8 (27), 1.9e9 (43), 2.7e9 (57), 5.5e9 (110), 6.0e9 (118). Other metals as in (a). Caption: "leading to a reduction in its effective κσ and eliminating its performance advantage at lower thicknesses".
- (c) κeffσeff for Ru, W, Co, Mo, Ir ("barrierless"), linear axis: Co 4.3e8 (25), 5.7e8 (50), 5.9e8 (100); Ru annealed 3.8e8 (30), 4.5e8 (50), 5.4e8 (100); Mo 3.0e8 (25), 3.6e8 (50), 3.0e8 (100); Ru as-deposited 2.7e8 (30), 3.1e8 (50), 3.6e8 (100); Ir 2.3e8 (25), 2.7e8 (50), 2.5e8 (100); W 2.2e8 (20), 2.7e8 (25), 3.0e8 (30). Cu is not in panel (c), although the text (p. 4) cites Fig. 3c in support of "Ru, Mo and Cu".

**Eqs. S10-S14 (pp. 6-7).** Cu/Ta stack as two layers in series: R_i = ρ_i L / A_i, R_elec = R_Cu + R_Ta, R_th,i = L/(κ_i A_i), R_th = R_th,Cu + R_th,Ta. Ta: ρ = 2.69e-6 Ω·m "corresponding to" σ = 3.69e5 S/m; κ_Ta = L0σT with T = 298 K, "yielding κ_Ta ≈ 2.66 W m^-1 K^-1" (p. 6-7). L, A_i and the way the effective conductivities are formed are not given.

**Fig. S1 (p. 7).** TDTR sensitivity for 100 nm Ir, Mo, Co at two frequencies; highest at 1.2 MHz; "insufficient for films thinner than approximately 50 nm" (p. 7).

**Table S1 (p. 8).** Model parameters. TDTR-fitted 100 nm in-plane κ∥: Ir 16.35 ± 12.4, Mo 28.18 ± 15.6, Co 31.77 ± 15.8 W/m·K; TDTR-fitted TBR: Ti/Ir 1.33, Ti/Mo 1.33, Ti/Co 3.11 m²K/GW (footnote: 50% uncertainty propagated on TBR); metal/SiO2 5.00, SiO2/Si 4.35 m²K/GW; Al 110-120 and Ti 16-19 W/m·K; SiO2 1.45 W/m·K. Cross-plane κ of the metal films assumed equal to the WF electronic value, 50% uncertainty. The text (p. 8) says the SSTR uncertainties "are reported in Table S1"; the table contains none for SSTR.

**Eq. S15 (p. 8).** ε_i = sqrt(σ_i² + Σ Δ_i²).

**Fig. S2 (p. 9).** (a) TDTR fits for 100 nm Ir, Mo, Co at 1.2 MHz. (b) Residual against κ∥: minima at ≈17 (Ir), ≈30 (Mo), ≈37 (Co) W/m·K, minimum residuals ≈0.011-0.012; two dashed horizontal lines drawn at ≈0.020 and ≈0.024; caption and text say a 1.5% criterion.

**Eq. S16 (p. 9).** Sensitivity S_x = (ΔT_1.1x − ΔT_0.9x)/ΔT_x.

**Fig. S3 (p. 10).** SSTR sensitivities against film thickness (1-1000 nm), computed with κ∥ = 145 (Ir), 124 (Mo), 99 (Co) W/m·K (panel titles). At 25 nm S(κ∥) ≈ 0.015 against S(κ_SiO2) ≈ 0.10-0.11; at 100 nm S(κ∥) ≈ 0.065-0.07 against S(κ_SiO2) ≈ 0.055-0.065. Panel (c) is labelled "Ir film thickness" for Co.

**Fig. S4 (p. 11).** SSTR ΔV/V against ΔP for ~25, 50, 100 nm Ir, Mo, Co and a sapphire reference; residual against κ∥ with a 2.0% threshold. Residual minima near 55-60 (25 and 50 nm Ir), ≈50-55 (100 nm Ir), ≈45 (100 nm Mo), ≈60-65 (Co) W/m·K; the 2% window at 25 nm spans roughly 35-75 W/m·K.

**Fig. S5 (p. 12).** In-plane κ: SSTR (triangles, with error bars) and WF electronic κ from four-point-probe resistivity (squares, no error bars). Read (±3 W/m·K):

| Film | Thickness | SSTR κ (W/m·K) | Error bar | WF κ_e (W/m·K) |
|---|---|---|---|---|
| Ir | 25 nm | 60 | ≈32 to 86 | 27 |
| Ir | 50 nm | 61 | ≈46 to 75 | 31 |
| Ir | 100 nm | 49 | ≈40 to 58 | 35 |
| Mo | 25 nm | 57 | ≈30 to 83 | 38 |
| Mo | 50 nm | 62 | ≈48 to 77 | 42 |
| Mo | 100 nm | 51 | ≈46 to 59 | 43 |
| Co | 25 nm | 57 | ≈28 to 86 | 55 |
| Co | 50 nm | 72 | ≈56 to 88 | 58 |
| Co | 100 nm | 67 | ≈56 to 78 | 63 |

Four-point-probe values also exist at 5 and 10 nm (Ir ≈16, 21; Mo ≈13, 28; Co ≈6, 34 W/m·K); no SSTR value exists below 25 nm. Caption: "The measured thermal conductivity is consistently higher than the electronic contribution".

## 4. Methods (as stated)

- **Samples (SI p. 5).** Cu, Ru, W, Mo, Co, Ir "with thicknesses ranging from 5 to 100 nm" by PVD. Cu and W on 3 nm Ta / 100 nm SiO2 / Si; Ru, Mo, Co, Ir directly on 100 nm SiO2 / Si. Ir, Mo, Co "deposited by Intel". Cu, Ru, W data from earlier studies [4, 15]. The main text (p. 2) says the PVD films have "thicknesses ranging from 25 to 100 nm".
- **Sample lists in the paper.** Abstract: Cu, Ru, W, Co, Ir, Mo (new: Mo, Co, Ir). p. 2: same six, 25-100 nm. SI p. 5: same six, 5-100 nm. Figs 2b/3: Cu 27-118 nm (as-deposited and annealed), Ru 30-100 nm (as-deposited and annealed), W 20-30 nm (no thick W), Ir/Co/Mo 25, 50, 100 nm. Number of independent samples per thickness: not stated.
- **SSTR (p. 3; SI pp. 9-10).** In-plane κ; 20 nm Al / 60 nm Ti transducer; five-layer model (Al/Ti, metal, SiO2, Si); only fit parameter κ∥; γ calibration from a sapphire reference; SiO2 κ = 1.45 W/m·K and other values fixed from literature; TBRs from TDTR or literature; effective beam radius ≈2.15 µm; uncertainty from fit residual window (2.0%), spot-to-spot standard deviation and parameter uncertainties via Eq. S15.
- **TDTR (SI pp. 7-9).** Ti:sapphire laser, 80 MHz, 1.2 MHz modulation; 100 nm films only; fits κ∥ and TBR simultaneously; residual window 1.5%.
- **Electrical (p. 3).** "standard four-point probe technique"; no probe spacing, thickness measurement method or correction factors are given. WF with L0 = 2.44e-8 W Ω K^-2.
- **Ta liner modelling (SI pp. 6-7).** See Eqs. S10-S14 above.
- **Statistics.** No sample counts, repeat counts or exclusion rules; no uncertainty on σ; no uncertainty shown on Figs 2b and 3.

**Left unstated:** film thickness measurement method and uncertainty; film composition, phase, grain size, roughness, crystallinity or oxidation for Ir, Mo, Co; deposition conditions; annealing conditions for Cu and Ru (in main text only "annealed"); the numerical resistivity values of any film; the bulk reference values used in Fig. 2b; the lengths and areas in Eqs. S10-S14; λ_bulk for Mo and W; the geometry (blanket film vs line) the κσ metric is meant to represent; any numerical table of the SSTR data; how the Ta layer was excluded from the measured Cu and W data.

## 5. Supplementary material

The SI is bound into the arXiv PDF (pp. 5-12), so supplementary_provided is true. The main text refers to the SI for the derivation, sample preparation, measurement techniques, data analysis, uncertainty calculation and the transport model: all of these are present. No additional files (data, code) were supplied or found. "as discussed below" (p. 3, microstructural modification in annealed Ru) refers to a discussion that does not appear anywhere below.

## 6. Data and code availability

No data or code availability statement in the paper.

## 7. Headline claims

1. "we establish a transport framework by combining independently measured thermal and electrical conductivities with normalized and unnormalized transport figures of merit" (Abstract; p. 3-4). Tier 2.
2. "While Cu exhibits the highest intrinsic transport performance, its effective performance is substantially reduced by thickness scaling" (Abstract; Figs 2b, 3a). Tier 2.
3. "... and Ta liner resistance" (Abstract; Fig. 3b, SI Eqs. S10-S14). Tier 2.
4. "Ru and Mo maintain favorable transport properties" (Abstract; Fig. 3c). Tier 2.
5. "... while enabling barrierless integration" (Abstract; p. 3, refs [5, 13, 17, 18]). Tier 2.
6. "identifying them as promising candidates for next-generation CMOS interconnects" / "Ru and Mo emerge as the most promising candidates" (Abstract; p. 4). Tier 2.
7. "this work establishes a comprehensive framework for evaluating nanoscale interconnect materials and provides a critical experimental dataset" (p. 2). Tier 2.

## 8. Open questions

- Q-1 (p. 2, Fig. 2b): Is Fig. 2b normalized to bulk values as the axis label says, or to the thickest film? Every thickest film is exactly 1.00 and Mo (50 nm) is 1.20.
- Q-2 (p. 2, Fig. 2a): Why does the Co model curve (0.90 at 100 nm; 0.62 at 20 nm) not match Eq. 1 with the stated λ_bulk(Co) = 11.8 nm (0.80; 0.40)?
- Q-3 (p. 2): Which λ_bulk were used for Mo and W (not stated)?
- Q-4 (pp. 3-4, Fig. 3, Fig. 2b): What are the uncertainties on the plotted κσ values? The SI says they are larger below 50 nm and up to about ±45% at 25 nm (Fig. S5).
- Q-5 (SI pp. 6-7): What are L, A_i and the averaging in Eqs. S10-S14, and why a series rather than a parallel (in-plane) combination for a thermal/electrical conductivity measured in-plane?
- Q-6 (Fig. 3b): The caption says the Ta layer eliminates Cu's advantage at low thickness; the as-deposited 27 nm Cu stays at ≈1.1e9 against ≈4.3e8 for Co.
- Q-7 (p. 3): "Ru, Mo and Cu provide a favorable balance ... as shown in Fig. 3c": Cu is not in Fig. 3c.
- Q-8 (SI p. 5): W is deposited on 3 nm Ta but placed among "barrierless" metals in Fig. 3c.
- Q-9 (SI p. 8, Table S1, Fig. S5): TDTR κ∥ of the 100 nm films (16, 28, 32 W/m·K) is 1.8-3 times below the SSTR values (49, 51, 67) and below the WF values (35, 43, 63); is the discrepancy discussed anywhere?
- Q-10 (SI p. 9, Fig. S2b): Residual criterion 1.5% in text and caption, two dashed lines at ≈2.0% and ≈2.4% in the plot; Fig. S4 uses 2.0%.
- Q-11 (SI p. 10, Fig. S3): The sensitivity calculation uses κ∥ = 99-145 W/m·K, 1.5-3 times the 100 nm measured values; what is the sensitivity at the measured values?
- Q-12 (p. 3): What do refs [17] and [18], whose titles concern Ru, say about Mo adhesion?
- Q-13 (pp. 3-4): What does ref. [19] say about Co adhesion and delamination?
- Q-14 (p. 3): The "microstructural modifications" that improve annealed Ru are "discussed below"; where?
- Q-15 (pp. 2, 5): 25-100 nm (text) against 5-100 nm (SI).
- Q-16 (SI p. 7): Ta: 1/2.69e-6 = 3.72e5 S/m, not 3.69e5; κ_Ta from 3.69e5 is 2.68, not 2.66 W/m·K.
- Q-17: How is the κσ product tied to an interconnect performance metric (RC delay, power, temperature rise, EM lifetime)?
- Q-18: No data-availability statement; no numeric table of the SSTR, resistivity or κσ values.
