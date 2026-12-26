# Review of "Anomalous Frequency Shift in Low-Loss Superconducting Granular Aluminum Resonators"

| | |
|---|---|
| Paper | arXiv:2608.29282v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that low-loss granular-aluminum resonators rise in frequency with temperature and drive power at millikelvin temperatures, and respond with a positive shift after high-energy events. The temperature anomaly is well established on seven devices, and the case that a standard two-level-system bath cannot produce it is sound. The explanation is weaker than parts of the text say: the gap-disordered junction-array fit reproduces the sign and rough size of the shift on one device but overpredicts the loss about 100-fold with the same parameters, and its fitted expression is not available. The heating account of the power dependence is a consistency check with a fitted exponent on one device that assumes a power-independent quasiparticle loss, which is not shown. The most important reason for caution is the joint failure of shift and loss: the data remain unexplained.

**In plain language.** Tiny superconducting circuits change their resonant pitch in an unexpected direction when warmed slightly or driven harder. The measurement of that effect is convincing. The proposed cause reproduces one half of what is seen and gets the other half, the energy loss, wrong by about a factor of 100.

## 2. What the paper establishes

- A non-monotonic f0(T) with a low-temperature rise in seven devices (A-01), with loss changing only by tens of percent (A-02) and a turn-over temperature ordered by film resistivity (A-03). On the 7.53 GHz device about 3 kHz of internal linewidth sits beside a 51 kHz shift (A-06).
- A positive frequency shift with drive power on the 7.53 GHz device (C-01), with the Kerr effect and a standard TLS bath unable to give it (C-10).
- A standard TLS bath cannot produce the temperature anomaly (B-01). The review's bound from the measured loss (about 0.24 kHz at most) makes this stronger than the paper's own argument.
- Residual quasiparticles in uniform Mattis-Bardeen theory give the wrong sign (B-03, recomputed), and Mattis-Bardeen describes the high-temperature side (A-05, B-04).
- After apparent high-energy events both devices shown have positive, multi-timescale excursions that fade on warming (D-01, D-03).
- Methods done well: seven devices over three cooldowns and two substrates; the paper shows the loss misfit openly in Fig. 5b.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The proposed mechanism does not account for shift and loss together (B-05, B-06)

With Δ/h = 87 GHz, δΔ0/h = 10.5 GHz and x = 2×10⁻⁵ the model gives 1/Qi of about 4–5×10⁻⁵ against 4–5×10⁻⁷ measured (Fig. 5b). Loss contributions add, so these parameters cannot describe the sample. The frequency fit itself misses the turn-over: the model is near +25 kHz at 320 mK where the data are near +3 kHz (Fig. 5a). The paper states the loss problem, and its abstract claims only part of the data, but Sec. VI says the anomalies are explained. The text says other devices gave similar results, but no fit to them is shown that would test whether one film-level δΔ0 works for f0 from 5.31 to 7.53 GHz. What stands: a candidate mechanism that gives the right sign and order of magnitude [C-006]. What would resolve it: one parameter set reproducing both Δf and 1/Qi across devices, or an independent measurement of the gap spread.

#### I-2: The fitted expression cannot be checked (B-08)

The fit uses a finite-D expression cited to work "to be published" (Ref. [62]); only the D ≪ 1 limit is printed, and the fit has D = 0.4. Printing the expression would resolve it.

#### I-3: The heating account is a limited consistency check (C-04, C-05)

The collapse in Fig. 8b holds for n below about 4.5×10³ and T < 100 mK on one device with a fitted exponent. Eq. 14 takes C as independent of n. C contains Qi/β, and total 1/Qi falls by a factor of about 1.7 over that range (Fig. 3c). This is harmless only if the fall is non-quasiparticle loss, which the paper does not state. Non-thermal quasiparticle distributions under microwave drive, observed in aluminium [C-013], are not excluded. Justifying a constant β/Qi, and a test that separates heating from drive at f0, would resolve it.

#### I-4: Power data for six devices are not shown (C-02)

The paper says all samples behave alike but plots only 7.53 GHz. A related study finds the effect in only some grAl resonators [C-003]. A figure of Δf(n) for each device would resolve it.

## 4. Minor and cosmetic points

- A-04: Tmax changes twofold while Tc changes about 10 %.
- A-07: two of seven devices have Qi = 0.35×10⁶.
- B-02 (cosmetic): the plotted TLS curve reaches about −24 kHz, not 15 kHz.
- B-09: the printed F(x) gives −0.74 at x = 1 and −10.9 at x = 5; Fig. 7 shows about −0.37 and −0.05.
- B-10: Kramers-Kronig alone does not require loss comparable to the shift; that holds for the smooth-spectrum models treated, not in general.
- C-03: the visible power-induced rise is gone by about 110 mK, not only at 200 mK.
- C-07: "below −90 dBm" should be about −118 dBm (n ≈ 4.5×10³).
- C-08: the stated inputs give 0.18–1.6 Hz/photon, not 0.5–5; with 3 nm grains, about 0.06 Hz.
- C-09: the Kerr estimate uses a uniform junction chain, so it supports a junction network, not gap disorder.
- D-02: impact data shown for two devices only.
- E-01: α = 1 is used where Table I gives 0.90.
- E-02: |K−| = 1.06 Hz is an extrapolation beyond the data and is twice |K0|.
- E-03: the thesis cited for the earlier anomaly was not read.
- E-04: neither preprint of [69, 70] states 3.5; [69] implies down to about 3.7 (reviewer's conversion).
- E-05: [68] gives relaxation rates, not the exponent 5.5.
- No data or code availability statement.

## 6. References

Support their use: [39], [47], [54], [20]. In part: [22], [55], [61], [63], [68], [69]. Does not support, as read in preprint: [70] for a ≈ 3.5. Could not access: [46]. Ref. [62] is unpublished. Other references were record-checked or not checked, not read.

## 7. Methods

Temperature sweeps are sound for sign and size but lack uncertainties. The Duffing-fit algebra is consistent; the power calibration is not described. Model fitting covers one device and an unavailable expression. The heating test assumes a power-independent quasiparticle loss without showing it. Impact data are converted through a steady-state look-up table at n ≈ 10⁴ with no low-drive control. No data or code are offered.

## 8. What would settle the open questions

1. A global fit of Δf(T) and 1/Qi(T) for all seven devices with the printed finite-D expression (smallest set for I-1 and I-2).
2. Δf(n) for all devices, and a justification of constant β/Qi or Fig. 8b redone against βn/Qi.
3. A two-tone measurement separating quasiparticle heating from drive at f0.
4. An independent measurement of the gap spread.
5. Impact data at low readout power with a stated event threshold.
6. Uncertainties, Pin calibration, and deposited data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Non-monotonic f0(T) in seven devices | established |
| A-02: Loss nearly flat below 250 mK | established |
| A-06: 3 kHz loss against 50 kHz shift | established |
| B-01: TLS exclusion | established |
| B-05: Quality of the JJ-array fit | established in part |
| B-06: Gap disorder as the explanation | established in part |
| C-01: Positive power shift | established |
| C-04: Quasiparticle heating as explanation | established in part |
| D-01: Positive response after impacts | established |


## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Non-monotonic f0(T) in seven devices | 2 | Supported | — | High |
| A-02 | Loss nearly flat below 250 mK | 2 | Supported | — | High |
| A-03 | Tmax anticorrelates with ρn | 2 | Supported | — | High |
| A-04 | Comparison of Tmax with Tc | 1 | Partially Supported | Minor | High |
| A-05 | High-temperature Mattis-Bardeen behaviour | 1 | Supported | — | High |
| A-06 | 3 kHz loss against 50 kHz shift | 2 | Supported | — | High |
| A-07 | Visibility owed to low loss | 1 | Partially Supported | Minor | Medium |
| B-01 | TLS exclusion | 2 | Supported | — | High |
| B-02 | Size of the plotted TLS shift | 1 | Partially Supported | Cosmetic | High |
| B-03 | Residual quasiparticles in uniform MB | 1 | Supported | — | High |
| B-04 | Mattis-Bardeen fit at high T | 1 | Supported | — | High |
| B-05 | Quality of the JJ-array fit | 3 | Partially Supported | Major | High |
| B-06 | Gap disorder as the explanation | 3 | Partially Supported | Major | High |
| B-07 | Loss overestimate as stated | 1 | Supported | — | High |
| B-08 | Fitted expression not given | 2 | Cannot Evaluate | Major | High |
| B-09 | Printed F(x) against its own plot | 1 | Contradicted | Minor | High |
| B-10 | Kramers-Kronig constraint as stated | 2 | Partially Supported | Minor | Medium |
| C-01 | Positive power shift | 2 | Supported | — | High |
| C-02 | Power anomaly in all samples | 2 | Cannot Evaluate | Major | High |
| C-03 | Where the power shift vanishes | 2 | Partially Supported | Minor | High |
| C-04 | Quasiparticle heating as explanation | 3 | Partially Supported | Major | Medium |
| C-05 | Constant C against measured Qi(n) | 2 | Unsupported | Major | Medium |
| C-06 | Collapse in Fig. 8b | 2 | Supported | — | Medium |
| C-07 | Stated power range | 1 | Contradicted | Minor | High |
| C-08 | Recomputed Kerr estimate | 2 | Partially Supported | Minor | High |
| C-09 | Kerr shift as corroboration | 2 | Partially Supported | Minor | High |
| C-10 | Conventional theory and power shift | 2 | Supported | — | Medium |
| D-01 | Positive response after impacts | 2 | Supported | — | Medium |
| D-02 | Positive response in all resonators | 2 | Cannot Evaluate | Minor | High |
| D-03 | Disappearance on warming | 1 | Supported | — | High |
| D-04 | Phonon heating reading | 1 | Supported | — | Medium |
| D-05 | Faster relaxation at 7.53 GHz | 1 | Supported | — | Medium |
| E-01 | α = 1 against Table I | 1 | Partially Supported | Minor | High |
| E-02 | Phenomenological Kerr fit | 2 | Partially Supported | Minor | Medium |
| E-03 | Prior temperature anomaly | 1 | Cannot Evaluate | Minor | Low |
| E-04 | Exponent near 3.5 in cited work | 1 | Partially Supported | Minor | Medium |
| E-05 | Exponent 5.5 and Ref. 68 | 1 | Partially Supported | Minor | Medium |
| E-06 | Prior power anomaly | 1 | Supported | — | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | V. Gupta et al., Low-loss lumped-element inductors made from granular aluminum, Phys. Rev. Applied 23, 054067 (2025) | full_text | confirmed |
| C-002 | J. Gao et al., Experimental evidence for a surface distribution of two-level systems in superconducting lithographed microwave resonators, Appl. Phys. Lett. 92 (2008) | full_text | confirmed |
| C-003 | M. Khorramshahi et al., High-impedance granular-aluminum ring resonators, Phys. Rev. Applied 24, 024066 (2025) | full_text | confirmed |
| C-004 | M. Kristen, Noise and dissipation in superconducting granular aluminum circuits, PhD thesis (2023) | none | unverified |
| C-005 | N. Maleeva et al., Circuit quantum electrodynamics of granular aluminum resonators, Nature Communications 9, 3889 (2018) | full_text | confirmed |
| C-006 | D. S. Antonenko et al., Effect of quasiparticles on the parameters of a gap-engineered transmon, arXiv:2507.23169 (2025) | full_text | corrected |
| C-007 | F. Yang et al., Microscopic charging and in-gap states in superconducting granular aluminum, Phys. Rev. B 102, 104502 (2020) | full_text | confirmed |
| C-008 | F. Levy-Bertrand et al., Electrodynamics of granular aluminum from superconductor to insulator, Phys. Rev. B 99, 094506 (2019) | full_text | confirmed |
| C-009 | A. Deshpande et al., Tuning the superconducting dome in granular aluminum thin films, J. Appl. Phys. 137 (2025) | full_text | confirmed |
| C-010 | Y. Savich, L. Glazman, A. Kamenev, Quasiparticle relaxation in superconducting nanostructures, Phys. Rev. B 96, 104510 (2017) | full_text | confirmed |
| C-011 | A. I. Lomakin et al., Evidence of the disorder-independent electron-phonon scattering time in thin NbN films, Phys. Rev. B 107, 054205 (2023) | full_text | confirmed |
| C-012 | N. A. Stepanov and M. A. Skvortsov, Electron-phonon relaxation in a model of a granular film, Phys. Rev. B 108, 205415 (2023) | full_text | confirmed |
| C-013 | P. J. de Visser et al., Evidence of a nonequilibrium distribution of quasiparticles in the microwave response of a superconducting aluminum resonator, Phys. Rev. Lett. 112, 047004 (2014) | full_text | confirmed |
| C-014 | C. R. H. McRae et al., Materials loss measurements using superconducting microwave resonators, Rev. Sci. Instrum. 91, 091101 (2020) | full_text | confirmed |

## Appendix C: Limits of this review

Sources were read as arXiv preprints; published versions were not opened, and the findings on [69, 70] rest on preprints. The journal record for [61] was not found, so it is cited as its preprint. The thesis [46] could not be downloaded. Ref. [62] is unpublished, so the fitted model was not reproduced. Most background references were not checked. No raw data exist to reanalyse; plot values are read from rendered figures with the stated reading uncertainty.
