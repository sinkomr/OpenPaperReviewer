# 05 Methods deep-dive

## Topic 1: Samples, preparation and microstructure

**What the paper does.** Arc melting, RF levitation melting, quench into a cooled Cu crucible (≈2800 K/s, Eq. 3), annealing at 1100 °C (1–2 h on p. 6, 48 h on p. 34). More than 50 samples made, two reported (Table 1). Microstructure is referred to Ref. [16] (SEM) and wrongly to Ref. [18]; no image is in the paper. EDS/EDX deferred.

**What standard practice requires.** Images, counting area and size distribution for grain statistics (T-ELECTRON-MICROSCOPY 5); composition of the grains and matrix (CL-SUPERCONDUCTIVITY 6); several independent samples per composition (T-REPRODUCIBILITY-ACROSS-SAMPLES 1, 2). Prior Cu–Nb work shows that cooling rate and Nb content decide whether Nb percolates [C-006].

**Assessment.** Gap. The grain statistics are internally inconsistent (A-03) and disagree with the source's own histogram on the grain size (C-005); "nano" is contradicted (F-03). The Nb-rich surface shell ("cocoon effect", p. 9), which could carry both screening currents and transport current, is reported but not removed or characterized on the measured strips. Sound: the preparation sequence is described in enough detail to follow, and the micrometre-scale dispersion of Nb in Cu is shown in Ref. [16].

**Claims affected.** A-01, A-03, A-04, A-05, C-02, E-08, F-01, F-03, F-04.

**What would close it.** SEM of the measured strips (surface and interior), size and spacing distributions with counts, EDS of grains and matrix, and data from a second sample of each composition.

## Topic 2: dc magnetization and ac susceptibility

**What the paper does.** MPMS M(T) (ZFC, FC) at 15–150 Oe on Cu10 (Figs. 1–2); M(H) loops at 2–3 K on both samples (Figs. 9–13); PPMS ac susceptibility on Cu20, 75 Hz, hac = 5 Oe, Hdc = 1–5 Oe (Figs. 3–6).

**What standard practice requires.** Moment normalized to volume with demagnetization correction (T-MAGNETOMETRY 5, 6), defined criteria for Tc and characteristic fields (CL-SUPERCONDUCTIVITY 4, 5), known field at the sample (T-SAMPLE-ENVIRONMENT 1), and for granular samples, χ″ loss peaks and their dependence on ac amplitude with hac small compared with the intergranular penetration field (P-31; the benchmark for this ad hoc item was not opened: unverified judgement).

**Assessment.** Gap. χ is in unstated units and not normalized (χ′ reaches −4 to −6); no demagnetization factor for a thin strip; no criteria for Tc, TcJ, Hc1, Hc2, Hc1J, Hc2J, yet values are given to 0.01 Oe (B-05). hac = 5 Oe exceeds Hdc in every ac run, so the "dc-field dependence" of TcJχ is not separated from the ac amplitude; χ″ shows no loss peak (the paper notes this, p. 11). One sample per technique: M(T) only on Cu10, χ only on Cu20, so the two probes are never compared on one sample. Figs. 7–8 disagree with Figs. 1–2 (B-07). Sound: ZFC and FC are both shown in Figs. 1–2, and the two-step ZFC shape is clear.

**Claims affected.** B-01, B-02, B-04, B-05, B-06, B-07, B-08, D-04, D-05, D-06.

**What would close it.** Volume-normalized, demagnetization-corrected χ and M on both samples; χ(T) at several hac values; defined field criteria with uncertainties.

## Topic 3: Transport and critical-current extraction

**What the paper does.** R(T,H) in ac mode at θ = 0°, 45°, 90° (Figs. 14–15); I–V at 2 and 4 K (Figs. 16–18) with a 10⁻⁷ V criterion; Jc values; Ic(H) with oscillations (figure absent).

**What standard practice requires.** Terminal configuration, contact spacing, excitation current and frequency (T-TRANSPORT 1, 2, 6); offsets removed by current reversal; criterion above the noise floor; field step and sweep direction for Ic(H) (P-33).

**Assessment.** Gap. Terminal configuration, voltage-contact spacing, excitation level and frequency are not stated. Two 4 K I–V sets on "Cu20wt%Nb" give Ic differing by 3–4 times (C-07); one set has a 0.5 µV offset at zero current, five times the criterion. Jc values cannot be reproduced from Ic and the cross-section (C-06). The field step and sweep history of Ic(H) are not given. Sound: the resistive onset is clear and reproducible across three angles (C-01, C-03); dissipation in the I–V runs (≈2 µW) is too small for heating to matter; the self-field of 0.17 A in a 2 mm strip (≈0.5 Oe) is small compared with the 24 Oe scale.

**Claims affected.** C-04, C-05, C-06, C-07, E-01, E-03.

**What would close it.** Raw I–V files for every Ic(H) point; reversed-current runs; stated field step; reconciliation of Figs. 17 and 18.

## Topic 4: Field calibration and field history

**What the paper does.** Residual field at nominal zero measured twice with a Hall sensor (0.19, 0.23 Oe), mean 0.21 Oe subtracted (p. 19); sensor 5.0 × 0.2 × 0.01 mm³ "connected in series" with the sample (p. 25); calibration data "elsewhere or at the supplementary material".

**What standard practice requires.** Remanent field measured at the sample under the same field history as the data, especially for low-field data after excursions to high field (T-SAMPLE-ENVIRONMENT 1, 2).

**Assessment.** Gap. The approach (an in-situ Hall sensor) is sound and better than relying on the magnet current, but the data are not supplied, the sensor's calibration is not described, and the history before the Ic(H) runs is not stated. The M(H) loops went to ±25 kOe and transport to 90 kOe, which can leave trapped fields much larger than 0.2 Oe.

**Claims affected.** A-06, E-01, B-05.

**What would close it.** The Hall data recorded during the Ic(H) sweeps, and a magnet reset (or quench) before low-field runs.

## Topic 5: Derived quantities and arithmetic

**What the paper does.** ξ, λ, κ, E_J, resistivities, Jc, junction area and diameter from formulas (Eqs. 4–62).

**What standard practice requires.** Numbers reproducible from stated inputs, with uncertainties propagated (C-CONSISTENCY 2; C-UNCERTAINTY 2).

**Assessment.** Gap. Recomputed in this run: Eq. 14 (ξ = 187.5 Å, ξJ = 1248 Å) cannot be reproduced (D-04); Eq. 20 gives 5 × 10⁻²³ Ω, not 5 × 10⁻²⁴ Ω, and uses swapped dimensions (C-04); "21 Å" should be 210 Å (D-03); Eq. 48 (ζ ≈ 0.065) is inconsistent with the 24 Oe period, which requires ζ ≈ 0.27 Oe⁻¹ (E-02); Jc does not follow from Ic and Table 1 (C-06); E_J uses χ onset temperatures labelled as M(T) TcJ (D-06); Eq. 61 has a unit slip. Sound: Eqs. 17, 32–35 and 59, 62 are arithmetically right. No derived quantity carries an uncertainty.

**Claims affected.** C-04, C-06, D-01 to D-06, E-02, E-08.

**What would close it.** A worked appendix with inputs, units and uncertainties for each derived number.

## Topic 6: Model fitting of Ic(H)

**What the paper does.** Eq. 45 (Rosenblatt) with H1 = 15 Oe and R/λ ≈ 1.5; exponent changed from 1/2 to 2 to enlarge the oscillations; period read from the model curve; fit shown in an absent figure.

**What standard practice requires.** Free, fixed and derived parameters listed with sources; residuals; the model's own form; the quantity of interest (the period) taken from data (T-MODEL-FITTING 4, 6).

**Assessment.** Gap. The exponent change is a free shape adjustment; the period is set by the chosen parameters; no residuals or uncertainties; the fitted function is printed ambiguously ("Ic(H) = Ic(0) = 0.82(…)"). Then Eqs. 57–62 reinterpret the model's period as a single-junction flux quantum, which is a different physical picture from the one the model uses (E-04).

**Claims affected.** E-02, E-04, E-05, E-06, E-07, E-08, E-09, F-01.

**What would close it.** Fourier analysis of the Ic(H) data for the period; the model fitted in its published form with independently fixed parameters and residuals.

## Topic 7: Consistency between samples, probes and sections

**What the paper does.** Mixes Cu10 and Cu20 data across sections: M(T) on Cu10, χ on Cu20, the same characteristic fields attributed to both samples (Fig. 12 caption vs text), E_J for "Cu20" computed from Cu10 figures.

**What standard practice requires.** One value per quantity, with sample identity, throughout (C-CONSISTENCY 1, 3).

**Assessment.** Gap. Sample identity is unclear for the characteristic fields; Tc onsets differ by probe (7.3–8.2 K) without comment; Figs. 7–8 disagree with Figs. 1–2; grain size has three different values (< 1 µm, > 2.2 µm, 1.0475 µm). Placeholders ("Ref. [XX]", "figure 26", "graph 25", "figure 19") and a note to a co-author in Portuguese under "Supplementary material" show the manuscript is in draft form; Portuguese labels remain in figures ("Linha Crítica", "Campo Crítico", "Não muda").

**Claims affected.** B-01, B-05, B-07, D-06, F-03, F-04.

**What would close it.** A consistent assignment of every figure and value to a sample, and removal of placeholders.

## Topic 8: Availability of data and supplementary material

**What the paper does.** No data or code statement; the Ic(H) figure, the Cu20 phase diagram, the Hall calibration, SEM images and EDS are not in the paper; arXiv lists no ancillary files.

**What standard practice requires.** Data behind the main results available (C-AVAILABILITY 1).

**Assessment.** Gap. The central tier-3 claim (E-01) cannot be evaluated at all from the paper.

**Claims affected.** A-06, E-01, E-03, E-05, E-07.

**What would close it.** Include the Ic(H) figure and its data, the Hall calibration and the SEM images, or deposit them.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Raw data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 5, 6 |
| P-3 | Uncertainties on headline quantities | departs | B-05, C-01; Topic 5 |
| P-4 | Uncertainty propagation | departs | D-02 to D-05; Topic 5 |
| P-5 | Field calibration described | not enough detail to tell | A-06; Topic 4 |
| P-6 | Control where effect absent | departs | B-02, F-01 (no Nb reference or sub-threshold sample shown) |
| P-7 | Alternatives tested by measurement | departs | B-02, E-01, E-04, E-07 |
| P-8 | Processing steps stated | departs | B-04, C-07; Topic 3 |
| P-9 | Unprocessed Ic(H) shown | departs | E-01, E-05 |
| P-10 | Robustness to criterion | not enough detail to tell | C-07, E-02 |
| P-11 | Tier-3 evidence strength | departs | E-01, E-04, F-05 |
| P-12 | Independent lines of evidence | departs | B-01, F-01 (magnetic and transport on different samples; oscillation from one technique) |
| P-13 | Conclusions match results | departs | C-04, E-07, E-09, F-04 |
| P-14 | Values beyond limits | departs | C-04 (10⁻²⁴ Ω cm presented as found) |
| P-15 | One value per quantity | departs | A-03, B-05, B-07, D-06, F-04; Topic 7 |
| P-16 | Numbers recomputable | departs | C-04, C-06, D-04, E-02; Topic 5 |
| P-17 | Figures show what text says | departs | B-04, B-05 (Fig. 9 axis, Fig. 12 caption) |
| P-18 | Number of independent samples | departs | A-01 |
| P-19 | How shown samples were chosen | departs | A-01 |
| P-20 | Zero resistance with resolution | not enough detail to tell | C-04 (terminal configuration not stated) |
| P-21 | Shielding fraction, demagnetization | departs | B-01, B-04; Topic 2 |
| P-22 | Criteria for Tc and fields | departs | B-01, B-05, C-01 |
| P-23 | Which phase superconducts | not enough detail to tell | B-02, C-02, F-01 |
| P-24 | SEM grain statistics shown | departs | A-03, F-03 |
| P-25 | Geometry for resistivity and Jc | departs | C-04, C-06 |
| P-26 | Homogeneous current distribution | not enough detail to tell | Topic 1 (cocoon shell) |
| P-27 | Excitation and heating | not enough detail to tell | C-07; Topic 3 (heating estimated negligible) |
| P-28 | Period vs enclosed area | departs | E-04, E-08 |
| P-29 | Field at sample and history | departs | A-06; Topic 4 |
| P-30 | Fit parameters and residuals | departs | E-02, E-05; Topic 6 |
| P-31 | ac signatures of intergranular coupling | departs | B-04; Topic 2 |
| P-32 | Ic(H) envelope for random 3D arrays | departs | E-04, E-08 |
| P-33 | Field step and sweep direction | not enough detail to tell | C-07, E-01 |
| P-34 | Prior Cu–Nb work discussed | departs | B-02, F-01, F-05 |

## Effect on verdicts

No verdict changed.
