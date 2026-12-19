# Review of "A Fiber-Optic Platform for Cryogenic Laser-Pump Neutron-Probe Magneto-Optical Measurements"

| | |
|---|---|
| Paper | arXiv:2611.29114v1 (2-page conference paper, IPC 2026 IEEE proceedings per the arXiv comment) |
| Notices on the paper | none found (arXiv abstract page opened in this run) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0 to 6, and Phase 7 as a separate fresh-context agent on the same model and effort) |
| Tool | Claude Code 2.1.351 (Claude Code) |
| Citation verification | partial (Phase 7): four sources opened in full text, two at abstract level and confirmed (C-005, C-006), two unverified (C-007 record only; C-008 not opened) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper describes a fibre-delivered pump-laser module for a standard He-4 cryostat insert, synchronised to the SNS neutron pulses, and shows one first example: inelastic neutron spectra of YbFeO3 on HYSPEC at 6 K and 10 K (Fig. 2B, C) and eight frame-resolved, wave-vector-integrated difference spectra after periodic laser pumping (Fig. 2D). The hardware description and the static spectra hold up, and the spectra agree with published YbFeO3 data. The paper's physical reading, that the spectral shift shows the laser cooling the Yb spins, and the abstract's claim to have measured nonequilibrium thermalization dynamics, are not established: the reference spectrum, the laser timing, the sample temperature under light and a laser-off control are not given, the sign of the shift reverses within the cycle, and published work on the same instrument shows that laser-excited states can be non-thermal. The method claim is established in a narrower form: momentum-resolved time dependence, the optical diagnostics, the performance figures and the platform's description (an unpublished reference) are not shown. The single most important reason is the absence of any measurement that separates a cooling of the Yb spins from heating, non-thermal populations or a frame-dependent artefact.

**In plain language.** The authors built a way to shine laser light down a thin optical fibre onto a crystal sitting in a very cold chamber while neutrons are used to watch how the crystal's magnetism responds. They show that the equipment works with the neutron instrument and that the magnetic signal changes in the milliseconds after each laser flash. They read this change as the laser cooling the crystal's magnetic moments, which would be surprising, but the paper does not show the crystal's temperature or a run without the laser, so a more ordinary explanation such as heating has not been ruled out.

## 2. What the paper establishes

- The platform's construction is described and pictured: a seven-fibre bundle on a custom stick with collimation to a 2.5 mm waist, and diode lasers at 940 and 975 nm with TTL triggering in step with the SNS pulses (A-02, A-03, A-04, A-06, B-01). The choice of fibre delivery in a standard Orange cryostat differs from the free-space, windowed setup of earlier HYSPEC laser-pump work (E-05). These are specifications and descriptions, and some are not independently checked (A-03, A-04 at Low confidence).
- Two different static S(Q,E) maps of YbFeO3 along [0,0,L] are shown, at 6 K and 10 K, with gapped bands at about 0.8-1.05 meV and 0.4-0.65 meV; they agree in energy and trend with the published spectra, which place the spin-reorientation transition at 7.6 K, in line with "near 8K" (C-03, C-05).
- Fig. 2D shows a systematic, delay-dependent change of the wave-vector-integrated spectrum over an 8-frame laser cycle, larger than the error bars at 32-80 ms (C-07).
- Inelastic neutron scattering measures the magnetic S(Q,ω), and binning it by delay is shown at the level of Fig. 2D (F-02). The multi-frame laser scheme and event-mode time stamps are standard (B-01, B-02).
- The background statements about rare-earth doublets and the motivation are consistent with the literature read (E-01 to E-04, with E-01 judged from the abstract of [1] only).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The "cooling" reading and the "thermalization dynamics" are not separated from heating or other explanations (D-01, F-04)

The only data are the difference traces of Fig. 2D (C-06, C-07). The following leave the interpretation open.

- The paper hedges the mechanism ("could be a sign") but states the cooling as an indication ("indicates"), and defers details to a presentation that was not supplied; neither answers the missing control. The reference is the last frame of the cycle, which is zero by construction in the plot, not a laser-off spectrum; its temperature is not stated. The shift is therefore the frame-to-frame difference only.
- At 32-64 ms the positive lobe (about 0.75-0.85 meV) lies above the negative lobe (about 0.55-0.65 meV), which reads as a move to higher energy and, by the 6 K and 10 K maps, as colder; at 80 ms the order reverses (±0.05 meV readings). The text does not discuss the reversal.
- The laser pulse length and where it falls among the frames are not stated, so "by each laser pulse" cannot be linked to the delay labels. No sample thermometry, delivered power or absorbed power is given; 3 W in a 2.5 mm beam is about 15-61 W/cm² mean irradiance depending on whether 2.5 mm is a radius or a diameter.
- The Yb mode energy depends on the Fe sublattice state across the 7.6 K reorientation [C-003], and in published laser-pump work on HYSPEC the laser-excited state violated detailed balance, "the definition of a thermodynamic temperature becomes ill-defined", and creation and annihilation sides were compared to tell this from heating [C-001, C-004]. Nothing equivalent is done here.
- No laser-off run with the same 8-frame cycle is shown. The abstract's "thermalization dynamics" (F-04) has no extracted relaxation time, no model and one material, and the text defers "the first measurements" to a presentation that was not supplied (Sec. I).

What would resolve it: a laser-off cycled control, thermometry on the sample during the cycle, the laser timing diagram, the raw frame spectra, a calibrated temperature series of the mode energy, and the creation versus annihilation intensity comparison. The related speculation D-02 (spinon-assisted cooling or Yb-Fe entropy transfer) depends on this and is Minor (see 4).

#### I-2: The method claim outruns what is shown (F-01)

The abstract and title present a method for momentum- and frequency-resolved measurements. Shown: energy-resolved, wave-vector-integrated time slices (Fig. 2D) and static momentum-resolved maps (Fig. 2B, C); not shown: a momentum-resolved map at a time delay (B-05), any optical backscatter signal (A-05), the delivered power, sample temperature or timing performance, results at HFIR or a third beamline (B-04, C-01), or the platform's own description, which is in the unpublished ref. [6] while ref. [2] is cited in its place (C-02). A narrower statement stands: a fibre-delivered pump module was built and used with HYSPEC for an energy-resolved frame-resolved run on YbFeO3.

What would resolve it: one time-sliced E-versus-L map, the sample temperature and power under illumination, and the platform description made available.

## 4. Minor and cosmetic points

- A-05: no optical signal is shown although six return fibres are described.
- B-03: "20~50 microseconds" has no source and differs from about 60 microseconds reported for HYSPEC [C-004, C-001]; only 16 ms steps are shown.
- B-04, B-05, C-01: HFIR resampling, time-sliced maps and the third beamline are asserted, not shown.
- C-02: ref. [2] (a YbAlO3 spinon paper) is cited for the platform and for laser-excited measurements and contains neither [C-002]; ref. [6] is "Unpublished" and never cited; ref. [4] (Hua et al.) is listed and never cited, and the earlier laser-pump HYSPEC work is neither cited nor compared with.
- C-04: "quantum spinon excitations" fits the 10 K map in the literature; the 6 K map is the magnon-like regime, and no analysis is given [C-003].
- C-06: the text cites Figs. 2 D-G, the figure has A to D; the delay labels are multiples of 16 ms, the 60 Hz frame spacing is 16.67 ms (4 percent at 112 ms); the subtraction, integration range, error-bar definition and normalisation are not given.
- D-02: a hedged speculation without a model.
- F-03: resonance is shown for the Yb-Al-O materials by wording only; for YbFeO3 (which also holds Fe3+) the wavelength used and the absorption are not given.
- Cosmetic: the reference list prints "[1] [1]" in its first entry; ref. [4] has no title; ref. [5]'s venue string is garbled; Fig. 2D is "Intensity (cts)" with values near 0.001 while 2B, C are "a.u."; a label rectangle covers part of the data in Fig. 2C; the schematic says "QCW" while the text says diode lasers with square pulses; "magneto-optical" in the title describes a magnetic response after optical excitation, not a magneto-optical effect.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [1] Awschalom et al. (E-01): record matches; only the abstract, figure titles and references were read; the abstract names rare-earth ions in solids, quantum memory and quantum networks, so the sentence is supported at abstract level, and the passage itself was not read [C-005].
- [2] Kish et al. (C-02): record matches; full text opened; does not contain the platform or any laser excitation; it supports only the background statement about Kramers doublets (E-02) [C-002].
- [3] Zaliznyak et al. (B-05): record matches; abstract level; supports HYSPEC as an inelastic instrument [C-006].
- [4] Hua et al.: record matches; full text opened; not cited in the paper's text; used here as the nearest prior work [C-001].
- [5] Peterson et al. (B-02): record matches; text not reached [C-007].
- [6] unpublished: cannot be read.

## 7. Methods

Sound in approach: fibre delivery into a standard cryostat, TTL synchronisation with event-mode neutron data, and a multi-frame time-slicing scheme; the static spectra agree with published YbFeO3 data. Gaps: no delivered power, temperature under illumination, laser timing, raw frame spectra, uncertainties, laser-off control or data statement. The full topic-by-topic assessment and the 28-item checklist close-out are in `05_methods.md`.

## 8. What would settle the open questions

In order of decisiveness; the first four are the smallest set that would resolve I-1.

1. A laser-off run with the same 8-frame cycle.
2. Sample thermometry through the pumped cycle, with the laser power at the sample and pulse timing relative to the frames.
3. The raw per-frame spectra and the exact subtraction, integration range and error definition for Fig. 2D.
4. A creation versus annihilation (detailed balance) analysis of the pumped frames, and a calibrated temperature series of the Yb mode energy across 7.6 K.
5. A time-sliced momentum-resolved map after laser excitation (I-2).
6. One backscatter optical trace, and the absorption spectrum of the YbFeO3 sample near the pump wavelength.
7. The platform description (ref. [6]) and a data location; the missing Fig. 2E-G or a corrected citation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: "We report a fiber-optic laser-pump neutron-probe method for momentum- and frequency-resolved magneto-optical measurements." | established in part |
| F-02: "The technique uses inelastic neutron scattering to measure time-dependent two-point magnetization correlations, S(Q,𝝎)" | established |
| F-04: "We demonstrate it by measuring nonequilibrium thermalization dynamics in Yb-based quantum magnets." | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Orange cryostat, base about 1.6 K without laser | 1 | Supported | none | Medium |
| A-02 | Seven-fibre (1+6) bundle in the sample stick | 1 | Supported | none | Medium |
| A-03 | Collimated beam, 2.5 mm waist | 1 | Supported | none | Low |
| A-04 | 940/975 nm diodes resonant with Yb3+ (Yb-Al-O) | 1 | Supported | none | Low |
| A-05 | Six pickup fibres for backscatter diagnostics | 2 | Unsupported | Minor | High |
| A-06 | Diodes modulated up to 100 kHz | 1 | Supported | none | Medium |
| B-01 | TTL trigger synchronised with SNS pulses | 1 | Supported | none | Medium |
| B-02 | Event-mode time stamps referenced to laser [5] | 1 | Supported | none | Medium |
| B-03 | Time resolution 20~50 microseconds | 1 | Partially Supported | Minor | Medium |
| B-04 | HFIR data resampled arbitrarily | 2 | Partially Supported | Minor | Medium |
| B-05 | HYSPEC data time-sliced into spectral maps | 2 | Partially Supported | Minor | Medium |
| C-01 | Deployed at SNS and HFIR on three beamlines | 2 | Partially Supported | Minor | High |
| C-02 | New fibre platform cited to [2] | 1 | Unsupported | Minor | High |
| C-03 | Fig. 2B, C are HYSPEC measurements | 1 | Supported | none | Medium |
| C-04 | Quantum spinon excitations in YbFeO3 | 2 | Partially Supported | Minor | Medium |
| C-05 | Magnetic transition near 8 K | 1 | Supported | none | High |
| C-06 | Fig. 2D-G show time evolution under pumping | 2 | Partially Supported | Minor | High |
| C-07 | Spectrum evolves between pulses (Fig. 2D) | 2 | Supported | none | Medium |
| D-01 | Spectral shift indicates cooling of Yb spins | 3 | Unsupported | Major | Medium |
| D-02 | Spinon-assisted cooling or Yb-Fe entropy transfer | 3 | Unsupported | Minor | High |
| E-01 | Rare-earth quantum memories [1] | 1 | Supported | none | Medium |
| E-02 | Kramers doublet as effective spin-1/2 | 1 | Supported | none | High |
| E-03 | Resonant excitation can perturb collective states | 1 | Supported | none | Medium |
| E-04 | Few probes resolve momentum and frequency | 1 | Supported | none | Medium |
| E-05 | A new fibre-optic platform | 2 | Supported | none | Medium |
| F-01 | Fibre-optic laser-pump neutron-probe method | 2 | Partially Supported | Major | Medium |
| F-02 | INS measures time-dependent S(Q,omega) | 2 | Supported | none | Medium |
| F-03 | Resonant photoexcitation at cryogenic temperatures | 2 | Partially Supported | Minor | Medium |
| F-04 | Demonstrated on nonequilibrium thermalization dynamics | 2 | Partially Supported | Major | Medium |
## Appendix B: Sources

Final status as set in Phase 7.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Hua, B. L. Winn, C. Sarkis, et al., Violation of detailed balance in non-equilibrium magnons observed by inelastic neutron scattering, Nat. Commun. 17, 3535 (2026), doi:10.1038/s41467-026-71068-w (paper's ref. [4]) | full_text | confirmed |
| C-002 | L. L. Kish et al., High-temperature quantum coherence of spinons in a rare-earth spin chain, Nat. Commun. 16, 6594 (2025), doi:10.1038/s41467-025-61715-z (paper's ref. [2]) | full_text | confirmed |
| C-003 | S. E. Nikitin et al., Decoupled spin dynamics in the rare-earth orthoferrite YbFeO3, Phys. Rev. B 98, 064424 (2018), arXiv:1808.01269v2 | full_text | confirmed |
| C-004 | C. Hua, D. A. Tennant, A. T. Savici, V. Sedov, G. Sala, B. Winn, Implementation of a laser-neutron pump-probe capability for inelastic neutron scattering, Rev. Sci. Instrum. 95, 033902 (2024), read as arXiv:2310.10540v1 (title there "...at HYSPEC") | full_text | confirmed |
| C-005 | D. D. Awschalom et al., Quantum technologies with optically interfaced solid-state spins, Nat. Photon. 12, 516 (2018), doi:10.1038/s41566-018-0232-2 (paper's ref. [1]) | abstract | confirmed |
| C-006 | I. A. Zaliznyak et al., Polarized neutron scattering on HYSPEC, J. Phys.: Conf. Ser. 862, 012030 (2017), doi:10.1088/1742-6596/862/1/012030 (paper's ref. [3]) | abstract | confirmed |
| C-007 | P. F. Peterson et al., Event-based processing of neutron scattering data, Nucl. Instrum. Methods A 803, 24 (2015), doi:10.1016/j.nima.2015.09.016 (paper's ref. [5]) | metadata | unverified |
| C-008 | ORNL DEMAND instrument page listing the Orange cryostat base temperature of 1.5 K, https://neutrons.ornl.gov/node/149241 (seen only as a search-result summary; the page could not be opened) | none | unverified |

## Appendix C: Limits of this review

- The accompanying presentation and ref. [6] (unpublished) were not available; the platform's detailed description and the "first measurements" may be there.
- No data, code or supplement exist for the paper; the figure was read from the embedded image (1772 x 373 px), so values carry a reading uncertainty of about ±0.05 meV in energy and about ±0.0001 in plotted intensity.
- Ref. [1] was read at abstract level, ref. [3] at abstract level, ref. [5] at record level; the ORNL page for the Orange cryostat (C-008) and the Yb3+ absorption wavelengths in A-04 (recollection and search summaries, no source opened) were not verified. Claims A-01, A-03 (specifications) and A-04 rest on these at Medium or Low confidence; E-01 is judged from the abstract of [1] at Medium confidence.
- No absorption data, sample thermometry or laser parameters for the Fig. 2D run are available, so the cooling reading could not be tested beyond the paper's own figure.
- The Nikitin et al. study (C-003) and the Hua et al. RSI paper (C-004) were read as arXiv preprints, not as the published versions.
- Phase 7 (verification) was run by a separate agent that had not seen the reasoning behind the review; see `07_verification.md`. Sources C-007 and C-008 stay unverified: the statements that rest on them (B-02 in part, A-01 in part) are marked as such above.
