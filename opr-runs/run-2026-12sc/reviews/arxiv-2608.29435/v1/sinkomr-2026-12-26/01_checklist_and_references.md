# Checklist and reference triage

## Part A: Checklist

Techniques: two-tone VNA spectroscopy, Kerr-factor extraction from pumped frequency shift, four-wave-mixing gain measurement, Kerr-oscillator modelling, Ne FIB nanobridge fabrication. Ad hoc items written for the first four.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind Figs. 2–4 available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to redo (fit loop, L, C, Z0)? | C-AVAILABILITY | Sec. 3 |
| P-3 | One value per quantity (pump frequency, κint, f0, Δp, field) throughout? | C-CONSISTENCY | whole paper |
| P-4 | Do derived numbers (K estimate, nc, gain, bandwidth) recompute? | C-CONSISTENCY | Sec. 3 |
| P-5 | Do figures show what the text says, with readable axes? | C-CONSISTENCY | Figs. 2–4 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2–4 |
| P-7 | Is there a control where the effect should be absent (bare resonator, pump off)? | C-CONTROLS | gain, Kerr shift |
| P-8 | Are ordinary alternatives (heating, film kinetic inductance, quasiparticles) tested? | C-CONTROLS | Kerr and gain attribution |
| P-9 | Is the evidence proportionate to the claim? | C-EVIDENCE | headline claims |
| P-10 | Is each conclusion no stronger than a result? | C-EVIDENCE | abstract, Sec. 4 |
| P-11 | Any value beyond an established limit (current above Ic)? | C-EVIDENCE | gain point |
| P-12 | Is processing (circle fit, offsets, baseline) described? | C-PROCESSING | Figs. 2, 4 |
| P-13 | Number of devices, traces and repeats stated? | C-STATISTICS | all results |
| P-14 | Uncertainties on K, Q, gain, bandwidth? | C-UNCERTAINTY | Secs. 2–3 |
| P-15 | Is on-chip power calibrated and propagated? | C-UNCERTAINTY | K, nc, thresholds |
| P-16 | Is gain referenced to a pump-off trace at stated probe power, with drift and compression excluded? | ad hoc; benchmark Castellanos-Beltran & Lehnert, APL 91, 083509 (2007) | Fig. 4 |
| P-17 | Is noise or 1 dB compression measured where amplifier performance is claimed? | ad hoc; benchmark White et al., APL 122, 014001 (2023) | Sec. 4 |
| P-18 | Is the Kerr extraction tied to a measured or stated line attenuation? | ad hoc; benchmark Fani Sani et al. [17] | Sec. 3.1 |
| P-19 | Is SQUID participation shown by flux tuning of f0? | ad hoc; benchmark Uhl et al. [30] | Secs. 3.1, 3.3 |

No core card dropped. There are no user concerns.

## Part B: Reference triage

Records were looked up by DOI or arXiv id (the paper prints none; identifiers were found by title search). All looked-up records match; [2] differs only in the form of the first author's name ("Y." against "Yuan"). No correction or retraction notice was returned.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [9] Yurke & Buks 2006 | theoretical basis (Eqs. 1–4) | Secs. 1, 3.1 | matches | high |
| [17] Fani Sani et al. 2021 | basis of method, Eq. 3, K formula, gain procedure | Secs. 1, 3 | matches | high |
| [29] Potter et al. 2025 | Josephson-like CPR | Sec. 1 | matches | high |
| [30] Uhl et al. 2024 | two-tone Kerr method, flux-tunable Kerr | Secs. 1, 3.1 | matches | high |
| [31] Bhandari et al. 2026 | source of Ic = 330 µA; fabrication | Secs. 1, 2, 3.1 | matches | high |
| [33] Geaney et al. 2019 | nc formula | Sec. 3.1 | matches | medium |
| [27] Janssen et al. 2024 | in-plane field tolerance | Sec. 1 | matches | medium |
| [18] Murray 2021 | Al critical field | Sec. 1 | matches | medium |
| [19], [20] | millitesla fringe fields | Sec. 1 | match | medium |
| [21], [22] | Al resonators below 100 µT | Sec. 1 | match | medium |
| [34], [35] | high saturation power | Sec. 4 | match | medium |

Background, low priority, records match: [1]–[8], [10]–[16], [23]–[26], [28], [32], [36]–[40].

- Duplicate entry: [36] is the same work as [3].
- Incomplete citations in the text: none.
- Uncited relevant work: none named.
