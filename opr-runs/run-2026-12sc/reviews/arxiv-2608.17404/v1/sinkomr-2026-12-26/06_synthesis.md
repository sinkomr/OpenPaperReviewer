# Review of "Flux-tunable global and local superconductivity in a topological insulator nano-SQUID"

| | |
|---|---|
| Paper | arXiv:2608.17404v1 |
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

The paper measures critical currents and tunnel spectra in three topological-insulator nanowire junctions threaded by an axial field. The global observations hold: Ic oscillates with a period consistent with h/2e, the diode polarity reverses at half-integer flux, and bound-state spectra jump at the first such fields. Zero-bias features appear in regimes that should be trivial as well as topological, and the two ends show no correlation; the paper's cautious conclusion that local peaks cannot identify Majorana states is sound. What does not hold is the stronger statement on pp.5-6 that a topological state is realised: the same global signatures are expected of an ordinary two-path SQUID (E-01). Several supporting statements also need correction, including the tunnel-contact resistance (A-05), the end-localisation argument (A-06) and what the correlation counts mean (D-04).

**In plain language.** The authors looked for special "Majorana" states at the ends of a tiny superconducting wire. A magnetic field changes the current through the device in a regular way, as expected. But the end signals that might indicate Majoranas show up even when theory says none should exist. The paper rightly says this is inconclusive, though in places it speaks as if the special superconducting state had been shown.

## 2. What the paper establishes

- Both probes work on the same devices, with two end probes in two of them (A-02), and the figure data and code are public (A-07).
- Periodic critical current, consistent with h/2e through a slightly reduced cross-section (B-01); diode efficiency about 0.2 (B-02) with reversal at half-integer flux (B-03).
- These are consistent with the predicted flux-driven transition (B-05, B-06).
- Spectral jumps, local and nonlocal, at the first transitions (C-01, C-02, C-03, C-04).
- Zero-bias features in trivial as well as topological regimes (D-01), alike in gate dependence and, in the higher lobes, in end-to-end counts (D-02, D-05); some must be non-topological (D-07). They do not mark out the topological windows (D-06).
- Methods done well: field alignment by Fraunhofer maximisation, sweeping current from zero, nonlocal circuit correction, a gate sweep used as a statistical test, and a data deposit that let this review recompute the main statistic.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The global signatures do not show that a topological state is realised (E-01)

Flux-periodic Ic, a diode effect odd in flux that reverses at half-integer flux, and abrupt changes of bound states there are expected from two surface junctions in parallel with skewed current-phase relations, topological or not. Time-reversal symmetry pins the reversal to half flux in either case. The authors' own earlier paper on the diode effect [C-005] states that the predicted topological transition is pinned to the same point by the same symmetry and that its persistence under current bias, which is how Ic and η are measured, is not guaranteed. A trivial interferometer with higher harmonics gives a flux-tunable diode effect [C-001]. The data therefore fit the model but do not select it over the trivial case. The abstract's hedged wording ("appear to show", "consistent with") is supported (B-05); pp.5-6 go further. A measurement whose result differs between the two cases, such as a gap closing and reopening resolved without current bias, would settle it.

## 4. Minor and cosmetic points

- A-05: the Methods say tunnel contacts typically exceed 100 kΩ. The figures and deposited data [C-003] give about 18-37 kΩ (device A), 65 and 150-250 kΩ (device B), 16-17 and 35-38 kΩ (device C), with conductance up to 2 e²/h. Only one of five junctions is in the stated range. The reported jumps and zero-bias features do not rest on the number, but reading the spectra as a density of states needs a transparency estimate.
- A-06: the estimate "a few 100 nm" gives no values. With vF = 5.5×10⁵ m/s from [C-002], ξ = ħvF/Δ is 0.4 µm for Δ = 0.9 meV (the induced gap in [C-002]), 1.2 µm for 0.3 meV and 3.6 µm for 0.1 meV, against device lengths of 1.3-2.5 µm. It holds only if the gap protecting the end mode is near the full induced gap.
- D-04: the "correlated peaks" are gate voltages where both ends have negative zero-bias curvature, and no chance level is given. At the six fields with deposited maps [C-003], that fraction is within 0.03 of what two independent ends would give (figure below). This supports the paper's reading of no positive end-to-end correlation; the large counts reflect each end separately.
- D-08: the count rises on entering device C's first topological window (12 % to 39 %), but falls to 25 % at 2 T inside the same window, so the rise is uneven.
- D-03: correlated peaks are not a majority in the zeroth lobe (13 % at 0 T, 3 % at 0.25 T), and never in device C. Read as "on at least one end", the sentence would be closer to the data.
- A-01: no comparison supports "optimises the proximity effect".
- A-03: "negligible bulk contribution" rests on [21]; revival and period alone do not show it.
- B-04: in device B the diode pattern is clear only at positive gate voltage (Fig. S4a).
- B-07: the sweep-direction evidence for vortices is not shown.
- B-08: device C "RN ≈ 4.8 kΩ" with Ic ≈ 4 µA implies IcRN ≈ 20 mV, far above what Nb allows.
- C-05: "all key features are reproduced" although zero-bias peaks were mostly absent in device C.
- D-09 (cosmetic): curvature axis units are off by many orders; Fig. S5 bias axes say µV where mV appears meant (C-06).
- E-03: "essential step forward" is a judgement; the global probe does not itself diagnose topology.
- VG is not stated for Fig. 3; effective flux areas are not stated.

![Observed and chance coincidence fractions](figures/end_to_end_vs_chance.png)

*Red and grey bars agree to within 0.03 at each of the three fields per device for which gate maps are deposited. Plot redrawn by this review from the gate maps of Figs. 4 and S3 in the authors' data deposit (Nikodem et al., arXiv:2608.17404, Zenodo 10.5281/zenodo.21988906), using a quadratic fit within ±20 µV of zero bias; this is the review's analysis choice, not the paper's.*

## 6. References

[21] and [28] support the platform, the diode observations and the theory; they predict topology and do not measure it, and [28] states a current-bias caveat the paper omits. [2] and [11] support their use; [12] supports it in a model system. [3] could be read only as an abstract, which gives neither number attributed to it. [9] carries an expression of concern, which the paper's entry notes (registry record only) [C-009]. A directly relevant work not cited: Souto, Leijnse and Schrade on the diode effect in trivial supercurrent interferometers.

## 7. Methods

Alignment, bias-sweep protocol, circuit correction and data sharing are sound. The gaps are the misstated junction resistances, the missing chance level and peak criterion in the correlation analysis, unstated uncertainties and effective areas, and a simulation much smaller than the devices and free of disorder.

## 8. What would settle the open questions

1. A measurement that differs between a trivial and a topological SQUID, for example gap closing and reopening at half flux without current bias, or a phase-sensitive probe of the junction (resolves I-1; there are no Critical findings).
2. A topological gap measured at the gate voltages used, giving ξ (A-06).
3. Resistance and transparency of all five tunnel junctions (A-05).
4. The correlation analysis with a peak criterion, chance level and resampled uncertainty (D-04).
5. Up and down field sweeps; labelled units; device C RN.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: global and local probing together | established |
| B-01: h/2e oscillations | established |
| B-03: diode reversal at half-integer flux | established |
| B-05: global features consistent with the transition | established |
| C-04: local and nonlocal jumps align | established |
| D-01: zero-bias peaks in both regimes | established |
| D-05: no correlation difference in higher lobes | established |
| D-06: lack of correlation with global signatures | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Geometry optimises proximity effect | 1 | Unsupported | Minor | Medium |
| A-02 | Global and local probing in one device | 1 | Supported | — | High |
| A-03 | Surface-dominated supercurrent | 2 | Partially Supported | Minor | Medium |
| A-04 | Device B cross-section | 1 | Supported | — | High |
| A-05 | Tunnel-contact resistance | 1 | Contradicted | Minor | High |
| A-06 | MBS localisation length | 2 | Partially Supported | Minor | Medium |
| A-07 | Data deposit | 1 | Supported | — | High |
| B-01 | h/2e critical-current oscillations | 1 | Supported | — | High |
| B-02 | Diode efficiency near 20 % | 1 | Supported | — | High |
| B-03 | Diode reversal at half-integer flux | 2 | Supported | — | High |
| B-04 | Global signatures in all devices, robust to gate | 2 | Partially Supported | Minor | Medium |
| B-05 | Global features consistent with the predicted transition | 2 | Supported | — | Medium |
| B-06 | Consistency across devices | 2 | Supported | — | Medium |
| B-07 | Vortex origin of irregular jumps | 1 | Unsupported | Minor | High |
| B-08 | Device C normal-state resistance | 1 | Contradicted | Minor | High |
| C-01 | Device A: jump and zero-bias peak at first transition | 2 | Supported | — | High |
| C-02 | Device A behaviour stable against gate | 1 | Supported | — | High |
| C-03 | Spectral jumps at both ends | 2 | Supported | — | Medium |
| C-04 | Local and nonlocal jumps align with global features | 2 | Supported | — | Medium |
| C-05 | All key features reproduced in device C | 1 | Partially Supported | Minor | High |
| C-06 | Gate-driven sign changes of nonlocal signal | 1 | Supported | — | High |
| D-01 | Zero-bias peaks in both regimes | 2 | Supported | — | High |
| D-02 | Gate dependence does not differ between regimes | 2 | Supported | — | Medium |
| D-03 | Both ends have zero-bias peaks most of the time | 2 | Contradicted | Minor | Medium |
| D-04 | Third-derivative test quantifies end-to-end ZBP correlation | 2 | Partially Supported | Minor | High |
| D-05 | No difference in correlations between higher lobes | 2 | Supported | — | High |
| D-06 | Lack of correlation between local and global signatures | 2 | Supported | — | Medium |
| D-07 | Disorder origin of some zero-bias peaks | 2 | Supported | — | High |
| D-08 | Strong increase of correlated peaks on entering topological regime (device C) | 2 | Partially Supported | Minor | High |
| D-09 | Units of the zero-bias curvature | 1 | Partially Supported | Cosmetic | Medium |
| E-01 | A topological state is realised | 3 | Unsupported | Major | Medium |
| E-02 | Theory: topological window and end modes | 2 | Supported | — | Medium |
| E-03 | Combined global and local probing is a step forward | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Souto, Leijnse, Schrade, arXiv:2205.04469 | full_text | confirmed |
| C-002 | Nikodem et al., arXiv:2412.07993 | full_text | confirmed |
| C-003 | Data deposit, 10.5281/zenodo.21988906 | full_text | confirmed |
| C-004 | Arakane et al., Nat. Commun. 3, 636 | abstract | confirmed |
| C-005 | Nikodem et al., Sci. Adv. 11, eadw4898 (read as preprint) | full_text | confirmed |
| C-006 | Valentini et al., Science 373, 82 | abstract | confirmed |
| C-007 | Hess et al., PRL 130, 207001 | abstract | confirmed |
| C-008 | Fu and Kane, PRL 100, 096407 | abstract | confirmed |
| C-009 | Vaitiekėnas et al., Science 367, eaav3392 (the paper's [9]; notices only) | metadata | unverified |

## Appendix C: Limits of this review

- Published versions of [28], [2], [11] and [12] were not opened; preprints were read, [2], [11] and [12] only at abstract level. [3] was read only as an abstract.
- Background references without identifiers in the run ([16]-[20], [30]-[33]) were not checked.
- The deposited CSV files were analysed; raw instrument files are not deposited, and the simulation code was not run.
- Values read from plots carry reading uncertainty of a few percent; the correlation recomputation uses the review's own fit window.
- No supplementary material was missing. No person has checked this review.
