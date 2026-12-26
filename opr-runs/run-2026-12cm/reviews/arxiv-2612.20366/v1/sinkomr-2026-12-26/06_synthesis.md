# Review of "Observation of terahertz emission due to interband transitions in narrow-gap carbon nanotubes"

| | |
|---|---|
| Paper | arXiv:2612.20366, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports THz emission from a suspended carbon-nanotube film pumped at 800 nm and assigns a significant, polarized part of it to interband recombination in quasimetallic tubes, up to 7 THz. The emission itself is established. The interband assignment is not. The most serious reason: the paper's own polarizer correction, applied to the unpumped film, produces a larger polarization difference than the one read as signal, and in the deposited data the angle labels are the reverse of those in the main figures, so even the sign of the difference relative to the pump is open. The model used to turn the difference into a fraction doubles it for dipoles along the tube axis, and the resulting curve exceeds 100 % at low frequency.

**In plain language.** A laser warms a very thin carbon film, and the film gives off faint far-infrared light. The authors say part of that light comes from a special electronic process and not just from warmth. The evidence is a small difference between measurements through a filter at different angles. The same processing finds a larger difference when the laser is off, so the claim has not been shown.

## 2. What the paper establishes

- Under 800 nm illumination the film emits more THz-band signal than at room temperature (B-01), with a spectrum close to that of the film heated to 80 °C, a temperature chosen to match its size (B-03).
- The deposited spectra reproduce Figs. 1a, 1c and 2a and allow an independent check (A-04). Depositing them is a clear strength.
- Simple energy bounds and the heat balance support that nearly all absorbed power leaves as heat through the support (C-11, D-01, D-02).
- The theoretical statement that curvature strongly enhances band-edge transitions is what ref. 11 reports (E-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The polarization signal is smaller than the calibration mismatch, and its sign relative to the pump is open (B-02, B-04, B-05, B-06, E-07)

The correction for the polarizer and detector divides the pumped spectra by the angle response of the heated film and then subtracts the room-temperature spectrum (S.2). This reproduces Fig. 2a exactly from the deposited data. It assumes the whole raw signal is unpolarized, so the unpumped film should come out with no angle dependence. Instead it shows one 1.4 times larger than the pumped film's, of the opposite sign (−436 against +305 µV/Hz in the cos²φ coefficient, summed over frequency). Equivalently, heating raises the signal by 22.6 % without polarizer and by 22.9 % to 28.6 % with it (panel a below). The cause may be drift between scans or a polarized background not from the film; the data cannot tell. The corrected anisotropy of the pumped film is about 16 % of the pump-induced signal, about 3 % of the raw signal.

The strongest reply is that only background-subtracted spectra should be compared. The pumped-to-heated ratio of these does vary with angle (B/A = 0.16 ± 0.05 in the figures' labelling, from point scatter). But it rests on one scan of each state, with no measure of drift, and the two states heat the film differently.

The labels "0°" and "90°" in Figs. 1a, 1c and 2a correspond to columns 90 and 00 of the deposited file, while Fig. S2 follows the file. If the file is right, the corrected emission is minimum parallel to the pump (B < 0 in 46 of 50 bins), opposite to the interband model. If Figs. 1 and 2a are right, the file and Fig. S2 are wrong. The pump polarization was never rotated, which would settle it. Even a confirmed contrast along tube axes would also arise from thermal emission of preferentially heated tubes or from intraband (plasmonic) emission (Zhang et al. 2013, arXiv copy).

![Heating response against polarizer angle, and interband share against frequency](figures/calibration_and_fraction.png)

*What to look at. (a) Signal rise from room temperature to 80 °C against polarizer angle, computed from Zenodo 10.5281/zenodo.24694690; if the whole raw signal were unpolarized, as the correction assumes, the line would be flat. (b) Interband share: ratio of the curves of Fig. 2b, Eq. S.14 applied to curves digitized from Fig. 2a of Kašalynas et al., arXiv:2612.20366, and the same data with an axial-dipole model; redrawn by the reviewer, frequencies taken from Fig. 2a.*

#### I-2: The interband fraction, its frequency range and the link to theory do not stand (C-05, C-06, E-06)

- The model (S.7–S.8) applies the angular projection twice. For a dipole along the tube, parallel and perpendicular intensities are 3:1, not 5:3, so the fraction is 2B/(2A+B), half of Eq. S.14 (C-02).
- The interband curve of Fig. 2b is 1.25, 1.06 and 1.13 times the total in three low-frequency bins, and lies above what Eq. S.14 gives from Fig. 2a (34 % against 46 % below 6 THz) (C-04).
- The pumped spectrum equals the 80 °C spectrum to within 7 % in each of four bands (from the deposited data; the overall size was matched by choice of temperature, the shape was not), although a second mechanism is said to supply a large, strongly frequency-dependent share.
- Above 6 THz the fitted B is mostly below twice its standard error (C-06).
- No predicted spectrum, gap distribution or band-edge feature is compared with the data (E-06).

A reviewer's order-of-magnitude estimate, not used as a basis for any verdict: the claimed power needs about 5×10⁻³ photons per absorbed pump photon, which with a free-space radiative rate near 3×10⁶ s⁻¹ would need nanosecond non-radiative lifetimes.

Resolution: the measurement on a control film without quasimetallic tubes, with rotated pump and repeats.

### 3.2 Major

#### I-3: The decomposition model and the plotted spectrum (C-02, C-03, C-04)

Details under I-2. In addition, "the only polarization-sensitive term results from the interband transitions" is true only because no other polarized channel was put into Eq. S.11.

#### I-4: Absolute power and efficiency (C-09)

Fig. 2c is reproduced to about 6 % by 0.3 × (4 mm disc) × π sr × [B(353 K) − B(298 K)] × signal ratio: it is a calculation, as Sec. 3 indicates, not a measured power spectrum, and its geometry is not stated (C-08, Minor on its own). Its interband curve integrates to about 8 µW, or 1.7×10⁻⁵ of 0.5 W, about 17 times the quoted 10⁻⁶.

#### I-5: Claims built on the above (E-05, E-08)

Ref. 11 predicts no efficiency that the measurement could agree with, and no interband channel has been demonstrated on which to base emitters.

## 4. Minor and cosmetic points

- Film isotropy is assumed, not measured (A-03).
- Fig. 2c is a calculation whose geometry factor is not stated (C-08).
- Diameter distribution not shown; ref. 23 reachable only as an abstract (A-02).
- The THz absorption spectrum promised in the SI is absent (C-07).
- "~10⁻⁴ re-emitted" holds only in band and into a hemisphere; S.3 gives 6 % over all frequencies (C-10).
- Oxygen doping not verified for this film (E-03); ref. 13 not accessible (E-02).
- Fig. 2b uses a frequency axis 4 % compressed against Fig. 2a.
- "visible range laser" in the abstract against "NIR" in the text for 800 nm; several typographical errors ("nanotume", "bang gap", "Figrue", an unfinished sentence "collimated by the").

## 6. References

Refs. 9, 12, 14 and 16 support their use at the level read (abstracts). Ref. 11 supports the matrix-element statement but offers no efficiency. Refs. 17, 18 and 23 could not be judged from abstracts; refs. 3 and 13 were not readable.

## 7. Methods

The heat-transport model is documented and sound for its conclusion. The data deposit is useful. The weak points are the polarizer calibration (no repeats, mismatch between states), the missing pump-rotation control, the angular model, missing uncertainties, and an absolute scale that comes from a calculation.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1–3.

1. Confirm the polarizer zero and correct the labels or the data file.
2. Rotate the pump polarization by 90° (and use circular polarization) with detection unchanged.
3. Repeat scans, interleaving pump-off, pump-on and heated states; quote B(ω) with errors.
4. Measure a control film with no narrow-gap tubes, or sorted films.
5. Time-resolved and pump-power dependence to separate thermal from non-thermal emission.
6. State g and A(ν); release the analysis script.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: THz emission from the laser-excited film | established |
| B-05: emission is partially polarized | not established |
| B-06: component correlated with pump polarization | not established |
| C-05: significant interband fraction | not established |
| C-06: observed up to 7 THz | not established |
| E-06: consistent with giant band-edge enhancement | not established |
| E-07: contrast supports interband assignment | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film made by FCCVD | 1 | Supported |  | Medium |
| A-02 | Broad diameter distribution | 1 | Cannot Evaluate | Minor | Low |
| A-03 | Isotropic film, unpolarized thermal emission | 1 | Unsupported | Minor | Medium |
| A-04 | Data deposited | 1 | Supported |  | High |
| B-01 | THz emission under laser | 1 | Supported |  | High |
| B-02 | Polarizer angles as labelled | 1 | Contradicted | Major | High |
| B-03 | 80 °C matches pumped intensity | 1 | Supported |  | High |
| B-04 | Polarizer response removed | 2 | Unsupported | Major | High |
| B-05 | Partially polarized emission | 2 | Unsupported | Critical | Medium |
| B-06 | Component correlated with pump | 2 | Unsupported | Critical | Medium |
| C-01 | Interband emission partially polarized | 1 | Supported |  | Medium |
| C-02 | Angular model for interband part | 2 | Unsupported | Major | High |
| C-03 | Only interband is polarization sensitive | 3 | Unsupported | Major | High |
| C-04 | Interband spectrum of Fig. 2b | 2 | Contradicted | Major | High |
| C-05 | Significant interband fraction | 3 | Unsupported | Critical | High |
| C-06 | Observed up to 7 THz | 3 | Unsupported | Critical | High |
| C-07 | Absorptivity 30 % | 1 | Cannot Evaluate | Minor | High |
| C-08 | Fig. 2c power spectrum | 2 | Partially Supported | Minor | High |
| C-09 | Efficiency about 10⁻⁶ | 2 | Contradicted | Major | High |
| C-10 | Re-emitted 10⁻⁴ of absorbed | 1 | Partially Supported | Minor | High |
| C-11 | Upper bound 0.3 % | 1 | Supported |  | High |
| D-01 | Most power becomes heat | 1 | Supported |  | Medium |
| D-02 | Most power conducted to support | 1 | Supported |  | Medium |
| E-01 | Band-edge enhancement (ref. 11) | 1 | Supported |  | High |
| E-02 | Excitonic polarization (ref. 13) | 1 | Cannot Evaluate | Minor | Low |
| E-03 | Oxygen p-doping | 1 | Cannot Evaluate | Minor | Low |
| E-04 | Prior mechanisms (refs. 14–16) | 1 | Supported |  | Medium |
| E-05 | Efficiency agrees with model | 3 | Unsupported | Major | High |
| E-06 | Consistent with giant enhancement | 3 | Unsupported | Critical | High |
| E-07 | Contrast supports interband assignment | 3 | Unsupported | Critical | High |
| E-08 | Basis for THz emitters | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hartmann et al. 2019 (ref. 11), arXiv v1 | full_text | confirmed |
| C-002 | Hartmann et al. 2011 (ref. 12), arXiv v2 | abstract | confirmed |
| C-003 | Bagsican et al. 2020 (ref. 16), arXiv v1 | abstract | confirmed |
| C-004 | Titova et al. 2015 (ref. 14) | abstract | confirmed |
| C-005 | Kibis et al. 2007 (ref. 9) | abstract | confirmed |
| C-006 | Zhang et al. 2013, arXiv:1312.4067 | full_text | confirmed |
| C-007 | Zenodo 10.5281/zenodo.24694690 | full_text | confirmed |
| C-008 | Gorbun et al. 2026 (ref. 23) | abstract | confirmed |
| C-009 | Burdanova et al. 2019 (ref. 17) | abstract | confirmed |
| C-010 | Tsapenko et al. 2019 (ref. 18) | abstract | confirmed |
| C-011 | Gao et al. 2018 (ref. 13) | metadata | unverified |
| C-012 | Avouris et al. 2008 (ref. 3) | metadata | unverified |

## Appendix C: Limits of this review

- Values from Figs. 1a, 1c, 2a, 2b were taken from the vector paths of the PDF; Fig. 2c was digitized from a raster image (about ±15 %).
- The deposited file holds processed spectra, not interferograms. How Fig. 2b was computed could not be reproduced exactly. Fig. 2a was reproduced exactly (0.008 µV/Hz rms, with reversed labels) by the recipe of S.2.
- Refs. 17, 18, 23 read as abstracts only; refs. 3, 13 not read. erepo.uef.fi and researchsquare.com were refused by the network policy.
- The radiative-rate estimate and several statements on standard practice are reviewer judgement, not verified against a source.
