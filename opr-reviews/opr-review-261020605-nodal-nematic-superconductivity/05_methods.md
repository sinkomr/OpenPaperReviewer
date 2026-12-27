# Phase 5: Methods deep-dive

The Methods section and Extended Data Figs. 1–5 are cited in the main text but were not supplied with arXiv v1, so several topics can only be judged on what the main text states.

## Topic 1: Planar tunneling with simultaneous transport

**What the paper does.** A graphite finger probe tunnels into MATTG through trilayer hBN, confined by a hole in an hBN spacer to a circular region at the centre of the Hall bar, while four-probe Rxx is measured on the same flake (Fig. 1a,b; p. 3). The gapped region in tunneling coincides with zero resistance (Fig. 1c,d), and the low-energy gap disappears with SC (Fig. 1e).

**What standard practice requires.** The signal recorded and its reading as sample DOS (T-STM-STS 1), energy resolution (temperature and modulation amplitude, T-STM-STS 5), and excitation levels and noise floor (T-TRANSPORT 6, T-LOW-NOISE-ELECTRONICS 4). The platform is from ref. 36 [C-001].

**Assessment.** Sound in design: measuring tunneling and transport on the same region is a real strength, and the transport–tunneling correspondence is shown directly. Gap in disclosure: lock-in amplitude and frequency, excitation levels, contacts used, and the noise floor of dI/dV are not stated in the main text. These matter because many anisotropies in Fig. 4 are 1–2%.

**Claims affected.** A-01–A-03, D-04, C-08.

**What would close it.** Methods with excitation, modulation amplitude, contact configuration, and a noise floor for G(V=0) from repeated sweeps.

## Topic 2: Vector-field calibration and tilt compensation

**What the paper does.** A calibrated B⊥ compensates sample tilt so that |B⊥| < 1 mT at each (B∥, θB) point (p. 6; Methods and Extended Data Fig. 3, not supplied).

**What standard practice requires.** Field at the sample determined and the residual bounded (T-SAMPLE-ENVIRONMENT 1; C-UNCERTAINTY 3). For a nodal superconductor with √B⊥ sensitivity (ref. 36 [C-001]), a 1 mT residual is not negligible a priori.

**Assessment.** Gap in disclosure, largely closed by the paper's own data. With 30–120 mT of B⊥ deliberately applied (Fig. 3c,d), η stays at 9–12%. A frame-fixed tilt residual would have collapsed there, and the doping dependence of the axis also excludes a frame-fixed artefact (B-01). The paper does not make this argument itself.

**Claims affected.** A-08, B-01.

**What would close it.** Extended Data Fig. 3, and G(V=0) versus small B⊥ at B∥ = 0.7 T to bound the residual's effect.

## Topic 3: Device characterization (twist angle, strain, displacement field)

**What the paper does.** The twist angle is not given in the main text, nor is strain or its homogeneity. Only a bottom gate is used (Fig. 1b). The phenomenological analysis assumes mirror symmetry (p. 13) and an isotropic normal state (p. 12). The paper states that some strain is likely present (p. 12).

**What standard practice requires.** Twist angle measured in the finished device and its homogeneity over the probed region (T-VAN-DER-WAALS 2, 3). The gating environment and displacement field stated (T-VAN-DER-WAALS 8). A test of whether strain, rather than spontaneous order, causes the anisotropy (CL-EXOTIC-GROUND-STATES 8) [C-004].

**Assessment.** Gap, and the one that matters most for the headline. With one-sided gating D cannot vanish at finite density. The reviewer's estimate is D/ε0 ≈ 0.4 V nm⁻¹ at VBG = −3.8 V, enough to break mirror symmetry by ref. 27's account [C-005]. Strain is both admitted and left unmeasured, and strain alone can rotate an anisotropy axis by ~90° with filling [C-004].

**Claims affected.** D-06, D-08, D-09, D-12, E-01, E-03, E-06, F-01, F-02, F-05.

**What would close it.** Twist angle and its spread (e.g. from several contact pairs), an estimate of heterostrain, the displacement field at each gate voltage, and a second device or tunneling region with a different strain axis.

## Topic 4: Data processing: η, normalization and ellipse fits

**What the paper does.** η = 2(Gmax − Gmin)/(Gmax + Gmin) from raw maxima and minima (p. 6). Normalized polar plots divide by the maximum per curve (Fig. 2d, presumably Figs. 3a,c, 4b–q). θN comes from an ellipse fit whose function is in Methods (p. 11). Fig. 4 data were taken at 300 mK "to suppress disorder-induced sharp features around zero-bias".

**What standard practice requires.** Each step described with parameters (C-PROCESSING 1), robustness to choices (C-PROCESSING 3), and fit uncertainties and residuals (T-MODEL-FITTING 4, 7).

**Assessment.** Gap. η taken from the extreme points uses the single-angle spikes at 30°/210° (Fig. 2b,d) as Gmax, so it overstates the broad two-fold modulation somewhat. A fitted cos 2θ amplitude would be more robust. No uncertainties on η or θN are given, so the low-η θN values in Fig. 4 cannot be weighed. Raising the temperature to 300 mK to suppress sharp zero-bias features is a reasonable choice, and it is disclosed. Raw G(V=0) is shown for Fig. 2 (Fig. 2b,c,f,g), which helps (C-PROCESSING 2).

**Claims affected.** B-01, B-03, D-02, D-03, D-04, C-08.

**What would close it.** The ellipse function, θN and η with fit uncertainties, η from a harmonic fit alongside the max–min definition, and the nature of the 30°/210° spikes.

## Topic 5: Replication and statistics

**What the paper does.** One device is presented. Two contact pairs share one tunneling region (Fig. 4r). Each angular curve appears to be a single sweep. No error bars appear anywhere.

**What standard practice requires.** The number of devices measured and showing the effect, and independent replicates (T-REPRODUCIBILITY 1, 2; C-STATISTICS 1, 4).

**Assessment.** Gap. Agreement between contact pairs excludes circuit artefacts but not sample-specific causes such as strain (D-08). A second device would be the most informative control for the strain question. The ±1% scatter of the B∥ = 0 trace (Fig. 2d) is the only noise reference.

**Claims affected.** D-07, D-08, D-09, F-01, F-06.

**What would close it.** Number of devices fabricated and measured, the anisotropy in at least one more device, and repeat sweeps giving uncertainties.

## Topic 6: Consistency between transport and tunneling

**What the paper does.** Tc and Tonset from transport are compared with the vanishing of the gap and of η (Figs. 1e, 3b). Bc,∥ is compared with the η peak (Fig. 2e). Rxx(B⊥) is compared with η(B⊥) (Fig. 3d).

**What standard practice requires.** Stated criteria for Tc and critical fields (CL-SUPERCONDUCTIVITY 4, 5).

**Assessment.** Mostly sound. Tc = 0.53 K and Tonset = 0.84 K at −3.8 V and 0.7 T, and Tc = 1.1 K at −3 V and zero field, are mutually consistent with Fig. 4a. η ≈ 7–7.7% at 0.3 K agrees between Figs. 3b and 4d. Gaps: Bc,∥ is not defined (B-06), and the B⊥ sweep leaves η at ~3% where Rxx is near its high-field value (C-07), at odds with the temperature sweep.

**Claims affected.** B-06, C-04, C-07, D-01.

**What would close it.** Definitions of Bc,∥ and of the normal-state reference for Tonset; Rxx(B⊥) extended to full saturation.

## Topic 7: Phenomenological model

**What the paper does.** A Dynes model with uniform pair breaking, an isotropic or featureless six-fold Fermi surface, spin-Zeeman coupling to an in-plane d-vector and finite SOC; Δ = 0.15 meV. Fig. 5 shows the nodal triplet case; Extended Data Figs. 4–5 (fully gapped comparison; field-suppressed gap) and all other parameters are in Methods (not supplied).

**What standard practice requires.** Assumptions stated and tested against device conditions; parameters given; the alternatives evaluated with the same model (ad hoc P-39, P-40; benchmark Sigrist & Ueda 1991, unverified, C-009).

**Assessment.** Gap. The symmetry logic is standard under its premises. Two premises (isotropic normal state; mirror symmetry) are doubtful for this device (Topic 3). The nodal-versus-gapped comparison central to F-04 cannot be checked. The model reproduces the two-fold symmetry and the low-field rise of η but not the spiked angular shape.

**Claims affected.** E-01, E-03, E-05, E-06, E-07, E-08, F-04, F-05.

**What would close it.** The Methods and Extended Data Figs. 4–5; the model run with a strained Fermi surface and non-nematic gap, and with orbital-Zeeman coupling at finite D.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** No data or code availability statement. Methods and Extended Data are absent from the arXiv PDF and there are no ancillary files.

**What standard practice requires.** Data for the main results and analysis code or a full description (C-AVAILABILITY 1, 2).

**Assessment.** Gap. It prevents checking A-07, A-08, E-07 and several definitions.

**Claims affected.** A-04, A-07, A-08, B-06, D-02, E-04, E-07.

**What would close it.** Post the Methods and Extended Data with the arXiv version; deposit the data behind Figs. 2–4.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis/code availability | departs | Topics 4, 7, 8 |
| P-3 | Uncertainty on η, θN | departs | Topic 4; B-01, D-02, C-08 |
| P-4 | Uncertainty carried to fits | departs | Topic 4; B-08 |
| P-5 | Field calibration described | not enough detail to tell | Topic 2; A-08 |
| P-6 | Null where effect absent | complies | B-01 (B∥ = 0 trace), C-04 |
| P-7 | Blinding / pre-fixed analysis | not enough detail to tell | not stated; not expected in this field |
| P-8 | Alternatives tested by measurement | departs | C-05, D-06, D-09; Topic 3 |
| P-9 | Normalization and η consistent | complies | Topic 4 |
| P-10 | Unprocessed values shown | complies | Topic 4 (Fig. 2b,c,f,g) |
| P-11 | θN robust to fit choices | not enough detail to tell | Topic 4; D-02, D-03 |
| P-12 | Tier-3 evidence strength | departs | F-01, F-02, C-05, D-09 |
| P-13 | Independent lines of evidence | departs | F-01; Topic 5 |
| P-14 | Conclusions match results | departs | F-03, F-06, F-07 |
| P-15 | Values beyond limits | not applicable | none found |
| P-16 | Same value across sections | complies | D-01; Topic 6 |
| P-17 | Recomputable numbers | complies | B-03, D-01 |
| P-18 | Figures show what text says | departs | B-02, B-06, C-08 |
| P-19 | Separate panels, separate data | complies | B-01 (different scatter across Figs. 2d, 3a, 3c) |
| P-20 | Number of devices | departs | Topic 5 |
| P-21 | Effect vs noise | departs | D-04, C-08 |
| P-22 | Choice of data shown | not enough detail to tell | D-02, Topic 4 |
| P-23 | Scatter vs noise | not enough detail to tell | C-08 |
| P-24 | Zero resistance, Tc criteria | complies | A-01, C-04; Bc,∥ undefined (B-06) |
| P-25 | Critical-field criteria | departs | B-06 |
| P-26 | Anisotropy spontaneous, not strain | departs | D-09, C-05; Topic 3 |
| P-27 | Bulk vs puddles | not enough detail to tell | C-07, D-10 |
| P-28 | Junction signal as DOS | complies | A-02, Topic 1 |
| P-29 | Junction/configuration independence | complies | D-07 |
| P-30 | Energy resolution | not enough detail to tell | A-03, Topic 1 |
| P-31 | Contacts and excitation | not enough detail to tell | Topic 1 |
| P-32 | Twist angle, strain homogeneity | departs | Topic 3 |
| P-33 | Gating environment, D field | departs | E-03, Topic 3 |
| P-34 | Field at sample and history | not enough detail to tell | Topic 2 |
| P-35 | Ellipse-fit model and uncertainties | departs | Topic 4 |
| P-36 | Second device | departs | Topic 5 |
| P-37 | Electron temperature | not enough detail to tell | C-02 |
| P-38 | Noise floor of dI/dV | departs | Topic 1 |
| P-39 | Model assumptions tested | departs | E-01, E-03, E-06; Topic 7 |
| P-40 | Model reproduces data with stated parameters | not enough detail to tell | E-07, E-08; Topic 7 |

## Effect on verdicts

No verdict changed.
