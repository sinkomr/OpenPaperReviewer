# Review of "Modified Low-Temperature Scanning Tunneling Microscope for Ultrafast Pump-Probe Spectroscopy"

| | |
|---|---|
| Paper | arXiv:2609.24916v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper describes optical access added to a Besocke-type low-temperature STM through its radiation shields, and shows that THz and green pulses reach the junction. The core demonstration holds: temperatures near 5.2 K (closed) and 6 K (open), single-cycle pulses near 0.6 THz in far field and junction, a 0.41 ps cross-correlation width, and a THz-driven current map that resolves the atomic lattice over a point defect (the lattice needs simple processing to see and the paper should show it). What is not shown to the extent stated: that stability is unaffected (no noise, drift or optical-illumination data) and that coupling is efficient (no figure is given).

**In plain language.** The team fitted windows and a lens to an ultracold microscope so that very short light pulses can reach the tiny gap where it measures. It works: they see signals and atom-scale images driven by the pulses. Two statements about how well it works go further than the data shown. Several smaller numbers and literature comparisons need correcting.

## 2. What the paper establishes

- A compact modification that leaves the microscope mechanics unchanged admits THz and 515 nm pulses (A-01 in this narrower form; Figs. 1, 4, 5).
- Base-plate temperatures of about 5.2 K closed and 6 K open, with under 0.1 K added by THz (B-01, B-04).
- A single-cycle far-field pulse with water-vapour features (A-06, A-07) and a near-field waveform near 0.6 THz (C-03).
- A cross-correlation FWHM of 0.41 ps at the stated settings, reproduced by refitting the plotted points (C-05); sub-electron-per-pulse signals are detectable (C-07).
- A pit on MoS2/Au(111) with a sharp in-gap resonance (D-01 to D-03); the diffraction-limited spot estimate (A-03).
- A THz current map with atomic-scale contrast at that defect (D-04), containing the MoS2 lattice periodicity (D-05). This review recovered it as three components at 3.2–3.7 nm^-1, about 60° apart, present across the whole frame; the paper does not display it.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Stability is asserted more broadly than tested (B-05)

The data are base-plate temperature under THz and images; the lattice in Fig. 7e supports junction stability under THz. There are no noise or drift measurements, no comparison with the unmodified instrument, and no stability or temperature data with optical beams on (44 mW of green light was used, tip retracted). Noise spectra and drift under each illumination would resolve it.

#### I-2: "Efficient" coupling is not quantified (A-01)

No transmission, junction voltage or conversion factor is given, and a beam of about 76 mm meets 40 mm apertures and a 25.4 mm lens. A far-to-near-field conversion factor would resolve it.

## 4. Minor and cosmetic points

- C-06: 0.55 pA at 5 MHz is 0.69 electrons per pulse, not 0.45.
- D-07: ref. [66] reports three Mo-vacancy resonances, not the single one measured [C-004].
- D-06: the drawn unit cell is about 0.26 nm on a side, against 0.316 nm.
- D-04, D-05 (presentation; verdict Supported): show the Fourier transform or a filtered image, since the lattice is hard to see as printed; one map is shown, without repeat or pristine control.
- E-01: sub-meV and sub-ps resolution cannot hold simultaneously (ΔE Δt ≥ 1.8 meV ps) [C-007].
- A-08: fields of 367 V/m exceed the Emax of 278 V/m implied on p. 7 and lack calibration.
- B-02: with THz on, temperatures of 6.01–6.08 K exceed "below 6 K".
- A-04: a parallel beam shift does not move a lens focus; a tilt does.
- C-02: a 350 fs probe is not much shorter than a 0.5 ps half-cycle.
- C-04, C-01: PES lobe ratio varies with bias; two-photon order lacks a power law.
- B-03, B-06, B-07, A-02, A-05, E-02: statements on cryogenic baseline, heating mechanism, rate range and transferability lack the data.
- C-05 note: the correlation trace lacks the negative lobe seen by PES; worth explaining.
- No data-availability statement; refs 30 and 32 lack volume and pages.

## 6. References

[66] does not support its use (D-07): it reports three resonances where one is measured. [19] supports the two-pulse method. [62] supports the pit interpretation (abstract). [25] supports near-field evaluation in part (abstract only; publisher refused full-text access). [59] supports the moiré period and lattice constant.

## 7. Methods

Sound: minimal, clearly drawn modification; long thermal traces; three views of the THz pulse with the bias dependence disclosed; feedback off for the map; spectroscopy to locate the defect. Gaps: no field calibration, no noise or drift data, single traces and a single map without uncertainties, and no data statement.

## 8. What would settle the open questions

1. (Smallest set for the Major issues) Noise and drift with illumination off, THz on and optical on; a junction-voltage calibration.
2. A Fourier transform of Fig. 7e, a repeat scan and a pristine MoS2 map.
3. Cross-correlation and PES on one tip and sample at several gate amplitudes.
4. Correct the electrons-per-pulse figure, the unit cell and the field values; revisit the Mo-vacancy comparison.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: efficient coupling of THz and optical pulses | established in part |
| A-06: single-cycle far-field pulse | established |
| B-01: 5.2 K closed, 6 K open | established |
| B-05: stability not compromised | established in part |
| C-03: single-cycle near field near 0.6 THz | established |
| C-05: 410 fs cross-correlation width | established |
| D-04: atomic-scale contrast revealing a point defect | established |
| D-05: atomic lattice resolved | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | efficient coupling | 2 | Partially Supported | Major | Medium |
| A-02 | 1–40 MHz, 1030 and 515 nm | 2 | Partially Supported | Minor | High |
| A-03 | 1 mm spot | 1 | Supported | none | High |
| A-04 | focus moved by beam shift | 1 | Unsupported | Minor | Medium |
| A-05 | applicable to most STMs | 1 | Unsupported | Minor | High |
| A-06 | single-cycle pulse | 1 | Supported | none | High |
| A-07 | water dip | 1 | Supported | none | Medium |
| A-08 | field values | 2 | Unsupported | Minor | Medium |
| B-01 | 5.2 and 6 K | 1 | Supported | none | High |
| B-02 | below 6 K | 1 | Partially Supported | Minor | High |
| B-03 | cryogenics not compromised | 2 | Partially Supported | Minor | High |
| B-04 | stable under THz | 1 | Supported | none | High |
| B-05 | stability not compromised | 2 | Partially Supported | Major | High |
| B-06 | noise and baseline unaffected | 2 | Unsupported | Minor | High |
| B-07 | little heating, photon energy | 1 | Partially Supported | Minor | Medium |
| C-01 | two-photon current | 1 | Partially Supported | Minor | Medium |
| C-02 | probe much shorter | 2 | Partially Supported | Minor | High |
| C-03 | junction waveform | 2 | Supported | none | Medium |
| C-04 | linear sampling | 2 | Partially Supported | Minor | High |
| C-05 | 410 fs | 2 | Supported | none | High |
| C-06 | 0.45 electrons per pulse | 1 | Contradicted | Minor | High |
| C-07 | sub-electron detection | 1 | Supported | none | High |
| D-01 | moiré period | 1 | Supported | none | High |
| D-02 | quasi-freestanding pits | 1 | Supported | none | Medium |
| D-03 | defect resonance | 1 | Supported | none | High |
| D-04 | atomic-scale contrast | 2 | Supported | none | Medium |
| D-05 | lattice resolved | 2 | Supported | none | Medium |
| D-06 | lattice distortion | 2 | Unsupported | Minor | High |
| D-07 | Mo-vacancy comparison | 2 | Contradicted | Minor | Medium |
| E-01 | simultaneous meV and ps | 3 | Contradicted | Minor | High |
| E-02 | compatible with other sources | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Müller et al. 2020 | abstract | confirmed |
| C-002 | Li et al. 2024 | full_text | confirmed |
| C-003 | Abdo et al. 2021 | abstract | confirmed |
| C-004 | Trainer et al. 2022 | full_text | confirmed |
| C-005 | Grønborg et al. 2015 | full_text | confirmed |
| C-006 | Krane et al. 2016 | abstract | confirmed |
| C-007 | Hippke (arXiv:1804.01251) | full_text | confirmed |
| C-008 | Yoshida et al. 2019 | abstract | confirmed |

The checklist cards' own benchmark sources were not opened and are not relied on for any finding.

## Appendix C: Limits of this review

- No raw data; values were read from figures, and the map analysis works from the rendered colour raster (colour quantization, unknown interpolation). The Supported verdicts on D-04 and D-05 rest partly on that processing, and one map cannot show that the periodicity repeats.
- Publisher full texts of refs [16], [14] and [25] (C-003, C-001, C-008) were not accessible; only abstracts were read. [58] was not read. [19] was read as its preprint.
- Recalled values (silver work function, water line position, TPX and quartz indices beyond the paper's) were not verified.
- The focusing argument (A-04) assumes an ideal thin lens.
- Most references were checked only for bibliographic match or not at all.

## Citation verification

All: every outside source the review relies on (Appendix B) was opened, some as abstracts, its record matches, and it supports the statement attached to it. Recalled physical constants (silver work function, water line) are not sources and were not verified; the checklist benchmarks were not opened and are not relied on.
