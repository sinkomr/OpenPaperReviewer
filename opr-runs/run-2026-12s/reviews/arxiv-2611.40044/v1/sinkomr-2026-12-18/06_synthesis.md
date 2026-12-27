# Review of "Time-resolved X-ray Magnetic Circular Dichroism Ptychography at the HERMES beamline of synchrotron SOLEIL"

| | |
|---|---|
| Paper | arXiv:2611.40044v1 (submitted 29 Nov 2026) |
| Notices on the paper | none found on the arXiv landing page (checked 2026-12-18); no ancillary files |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports the commissioning of stroboscopic (pump–probe) soft X-ray ptychography with XMCD contrast at the HERMES beamline, and illustrates it on FeNi cylindrical nanowires excited by current: domain-wall motion, circulation switching, a periodic contrast read as spin waves, and a driven response at harmonics of the ring frequency up to about 3.9 GHz. What holds: time-resolved XMCD ptychography images were obtained (Figs. 3–6); a domain wall is followed through an oscillation period; a contrast reversal at a chemical modulation is seen in 100 ps steps in 8-bunch mode; the probe pulses (47 and 89 ps FWHM) are below 100 ps; and the arithmetic of the filling-mode discussion checks out. What does not hold as written: the abstract says spin-wave emission and propagation and magnetic resonances were demonstrated, whereas the body shows one frequency and one image series for the waves, whose source the paper itself places in neighbouring walls outside the field of view, and a driven response at two of eleven frequencies for which "we cannot discuss this response in relation to the resonance frequency". Several numbers are given without their basis (a DW speed of 640 m/s whose definition is not given and which lies at or above the top of what Fig. 3a gives, a switching threshold, a simulated mode frequency), and the spatial resolution, time origin, jitter and reproducibility of the repeated process are not measured. The most important single reason is that the abstract's claims for spin waves and resonances run ahead of the data the paper shows.

**In plain language.** The authors have made a synchrotron X-ray microscope take "movies" of tiny magnetic wires, by repeating a current pulse many times and taking a snapshot at a chosen delay after each pulse. The movies of a magnetic boundary moving and of a small region flipping its magnetization are convincing. The paper also says it filmed spin waves and a magnetic resonance. For the waves, there is one wave-like pattern, and the paper itself doubts where it comes from. For the resonance, the data show how the wire shakes at several frequencies but do not show a resonance.

## 2. What the paper establishes

- A-01, B-01, B-02: stroboscopic time-resolved XMCD ptychography was implemented at HERMES, and a DW's periodic excursion (about 320–450 nm, depending on how the DW position is defined) over one RF period (2.84 ns) is imaged in 12 frames (Fig. 3a); two DWs move in opposite directions in 8-bunch mode (Fig. 3b).
- C-01: the XMCD contrast at a chemical modulation reverses sign during a 3 ns pulse (Fig. 4), consistent with circulation switching.
- A-03, A-08: the probe duration is 47 ps (full filling) or 89 ps (8-bunch) FWHM, below 100 ps, with the period of 2.839 ns recomputed from 352.202 MHz.
- F-01, A-07, F-02, E-03, E-05, F-07, G-01: the discussion of partial filling (rest time, heating by large pulsed currents, flux against probe duty) is arithmetically sound where it can be checked: the flux ratio of 5 and S/N of 2.2, the 150/5 = 30 photon-budget ratio under its stated assumptions, the 0.93 mT Œrsted field, the 5 GHz limit from the pulse width, the 67 Gbit/s data rate and the 3–7 nm dipolar exchange length.
- A-04, F-03, F-06, G-02, G-03, G-04: statements imported from the literature that were checked against abstracts are supported (10 nm resolution at 706 eV elsewhere, previous time-resolved ptychography, the low-energy photon-counting detector, pre-edge phase XMCD, fast DWs with the Œrsted field, curvature-induced non-reciprocity).
- Methods done well: pre-edge XMCD ptychography with polarization pairs and drift alignment; a calibrated 50 Ω current-monitoring chain checked against the dc resistance, with circulator for ac; a phase-locked timing reference adjustable in 10 ps steps; open acknowledgement (p. 12, 18) of the limits of reproducibility and of the 5 GHz bandwidth.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Spin-wave emission and propagation is not established (D-01, D-03)

The abstract says that "spin-wave emission and propagation" was demonstrated. The evidence is one image series at one frequency (1056.61 MHz, six delays; Fig. 5). The difference images isolate a periodic contrast of about ±1% (1.5–1.9% peak to peak, measured against the scale bar of Fig. 5d) with a spatial period of about 171 nm (my measurement on the vector curves of Fig. 5d, 35 spacings, standard error about 5 nm; the paper says 170 nm), i.e. a phase velocity of about 181 m/s, and this is a real finding. But: (i) no noise floor or null (excitation off, off-harmonic, a segment without a DW) is shown, and the guide lines of Fig. 5d are drawn by hand; (ii) the text says that frequencies from 352 MHz to 4.93 GHz were applied and that results are shown for only one, so no λ(f) or dispersion is available, which is what distinguishes a spin wave from a driven standing pattern or a DW-oscillation contrast; (iii) the paper then proposes that the waves seen are "arising from the neighboring DWs … outside the field of view, and that no SW is emitted from one of two DWs", which, if right, means the imaged DW is not the emitter, and "one wavelength 170 nm over one period" (D-02) is the definition of phase velocity and not a test of emission; (iv) the argument that "backward propagation is not possible" because the phase velocity is "always positive" (D-04, Minor) is sound for forward waves, which is what the Damon–Eshbach geometry the paper describes would give, but the forward character of the waves in this wire rests on a dispersion that is not shown, and the wording ("always positive") is loose, since waves on the two sides of a wall have opposite k (my own reasoning from the wave equation; no source opened); (v) the supporting simulation (a one-sided band gap, TetraX) is not shown and is deferred to a paper that is not available (D-05, Cannot Evaluate). What stands: a periodic, travelling-looking contrast next to a DW at 1.06 GHz. To resolve: the same analysis at several harmonics with an excitation-off null, the simulated dispersion for the actual circulation sequence, and a field of view that holds the neighbouring walls.

#### I-2: Magnetic resonances were not monitored (E-01)

The abstract says that "magnetic resonances, up to several GHz" were monitored. Sec. 3.5 images the driven response of a 135 nm wire at harmonics of 352 MHz up to the eleventh harmonic (3.87 GHz; the paper prints 3885.222 MHz, but 11 × 352.202 MHz = 3874.222 MHz) (two of eleven shown, Fig. 6) at 2.2×10^10 A/m², and says that the phase of the excitation could not be tracked, that the response cannot be discussed in relation to the resonance frequency (about 3.7 GHz in a simulation that is not shown, "may however be lower"), and that the current "could not be quantified" above 2 GHz, where it had already dropped by about 30%. No amplitude or phase against frequency is shown, so no resonance is identified or located, and a soft wire responds to an ac Œrsted field at any frequency. What stands: time-resolved imaging of the driven response at several GHz. To resolve: amplitude and phase of the response against frequency at a known drive, resolving a peak, for example using the frequency comb of a low-filling mode.

## 4. Minor and cosmetic points

- A-02: "about 50 ps" holds for full filling only; Figs. 3b and 4 were taken in 8-bunch mode (89 ps, close to the 100 ps in the abstract); the electrical jitter, the time origin and any instrument response are not given (A-03 is Supported on the convention of probe duration).
- B-03: 640 m/s is not checkable from Fig. 3a: it lies at or above the top of what I read (about 250–590 m/s depending on how the DW position is defined and on whether single frame intervals or ~500 ps are used; the excursion is 320–450 nm in 1.42 ns, depending on the definition); give the position against time, its definition and uncertainty.
- B-04, C-03, B-06, A-05, A-06, F-08: hedged mechanisms and forecasts without data (exchange spring; mechanism hints from the contrast at 200 ps, which ensemble averaging also gives; fine DW structure; 25 nm waves; "very valuable"); the paper's wording ("we believe", "may", "should") is appropriate.
- C-02: "a few hundreds of picoseconds" is the width of an ensemble-averaged contrast change; a spread in switching time over repeated pulses would give the same picture, and the time origin against the current edge (rise time just under 1 ns) is not stated. C-04: the 3×10^11 A/m² threshold has no data.
- B-07: the composition in the caption of Fig. 3 (Fe70Ni30) does not match series 1 (Fe20Ni80 with Fe70Ni30 modulations); the number of wires is not stated.
- E-02: only two of eleven frequencies are shown; the 0.7 GHz frames are irregular. E-04: the 3.7 GHz value has no shown simulation. E-01: the eleventh harmonic is printed as 3885.222 MHz; 11 × 352.202 = 3874.222 MHz (a typing error, 0.3%).
- D-04 (lowered from Major to Minor in Phase 7): "backward propagation is not possible" because the phase velocity is "always positive" is sound for forward waves (as expected in the Damon–Eshbach geometry the paper describes) but the paper shows no dispersion to establish that the waves of this wire are forward, and the wording is loose; it is a step in an explanation introduced with "We believe", and its consequence for the headline claim is carried by D-01 and D-03.
- A-09, A-08: Table 1 gives 252.202 MHz for the full-filling frequency (text: 352.202 MHz), and a single-bunch frequency 0.1% off 352.202/416 MHz; bunch FWHM 47 ps and rms 18 ps differ by 11% for a Gaussian; Fig. 5 label "1056,51 MHz" against 1056.61 MHz.
- Presentation: Sec. 1.1 has a heading with no text; "(CC-BY, ????)"; references "2027a" and "2027b" with the same title; two "2026" references by one first author without a/b; Eisebitt (Nature 432, not 332), Bran (Nanoscale 15, not 18) and Gómez-Cruz (PRB volume 114 in the record, 144 in the paper) volumes; "full feeling"; the "10 nm" statement has no citation (a source that supports it exists, C-001).
- No temperature rise is given for the pulsed experiments (J up to 7×10^11 A/m²; adiabatic bound about 100 K for 5 ns), though the paper says it can estimate it from the resistance.
- The arXiv abstract differs from the paper's in the wording of one sentence ("and spin-wave emission and propagation, and magnetic resonances").

## 5. Concerns raised at intake

Not applicable: standard review, no concerns were given (the intake question was not asked because the run was automated).

## 6. References

Opened at abstract level in this run (and again in Phase 7): C-001 (supports 10 nm; not cited by the paper), C-002 (supports "a few with ptychography"), C-003 (stroboscopic soft X-ray imaging is established; the abstract does not give the conventions the review attaches to it), C-004 (hexagonal nanotubes; supports the context), C-005 (supports the pre-edge choice), C-006 (supports the exchange-spring mechanism as a hypothesis, not the present speed), C-007 (supports >600 m/s and the Œrsted-field role; an erratum exists, content not read), C-008 (supports the detector statement), C-011 (mode labelling), C-017 and C-018 (volume numbers of two references that the paper prints wrongly). Corrected in Phase 7: C-013 (Wintz 2016: supports emission by driven vortex cores, not by DWs) and C-014 (Álvaro Gómez 2022: switching by the Œrsted field at about 10^12 A/m² for 100 nm; no static before/after protocol or threshold in the abstract). Dropped: C-016 (Pfeiffer 2018, not a benchmark for the resolution item). Not opened beyond the bibliographic record: C-009 (Otálora 2016), C-010 (Finizio 2018), C-015 (a textbook); not found: C-012 (Gubaidulin 2024). No reference was found to contradict the paper's use of it. The published volume of the Gómez-Cruz PRB entry is 114 (arXiv journal reference and Crossref), the paper prints 144.

## 7. Methods

See `05_methods.md`. Sound: the instrument chain and the pre-edge XMCD acquisition; the checks of the current against dc resistance; a phase-locked timing reference. Gaps: no measured spatial resolution or acquisition parameters; no time origin, jitter or instrument response; current not quantified above 2 GHz and no temperature values; no check of reproducibility for scans built from many separate exposures of a repeated process; no noise floor or null for the 1% difference images; single data sets without stated numbers of wires; the simulation and several supporting papers not available; data on request only.

## 8. What would settle the open questions

Most decisive first. The smallest set that resolves the two Major findings is items 1–3.

1. Spin waves: the difference analysis of Fig. 5 at several harmonics (λ against f), with the excitation off and a DW-free segment as nulls, plus the TetraX dispersion for the wire (I-1).
2. Resonances: amplitude and phase of the response against frequency at a known drive current, resolving a peak (I-2); the current at the sample above 2 GHz.
3. A wider field of view or paired images of adjacent DWs to locate the sources of the waves (I-1).
4. Time origin, jitter and a measured instrument response in 8-bunch mode (A-02, A-03, C-02).
5. DW position against time with its definition and uncertainty (B-03); the sample table with the number of wires (B-07).
6. An FRC/PRTF resolution and the acquisition parameters of the time-resolved data (A-05, B-06).
7. Repeated scans at a fixed delay as a reproducibility test, and the pulse heating estimate (C-02, C-03, F-01).
8. The static before/after images behind the 3×10^11 A/m² threshold (C-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: time resolution implemented in ptychographic magnetic imaging at HERMES | established |
| A-03: DW dynamics and switching monitored with sub-100 ps resolution | established |
| B-01: the DW moves with the oscillatory excitation (Fig. 3a) | established |
| C-01: switching of circulation seen in a time-resolved series (Fig. 4) | established |
| D-01: spin-wave emission and propagation demonstrated | established in part |
| E-01: magnetic resonances monitored up to several GHz | established in part |
| F-01: partial filling modes relevant for the time scales of spintronics | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Time resolution implemented in ptychographic XMCD imaging at HERMES | 2 | Supported | none | High |
| A-02 | Effective time resolution about 50 ps | 1 | Partially Supported | Minor | Medium |
| A-03 | Sub-100 ps resolution for DW dynamics and switching | 2 | Supported | none | Medium |
| A-04 | Ptychographic resolution of 10 nm "proven" | 1 | Supported | none | Medium |
| A-05 | Spin waves down to 25 nm detectable | 1 | Unsupported | Minor | Medium |
| A-06 | Forecast that the method will be very valuable | 1 | Unsupported | Minor | High |
| A-07 | 30:1 advantage of 8-bunch mode | 1 | Supported | none | Medium |
| A-08 | RF period of 2.839 ns | 1 | Supported | none | High |
| A-09 | Bunch FWHM and rms | 1 | Partially Supported | Cosmetic | Medium |
| B-01 | The DW moves with the oscillatory excitation | 2 | Supported | none | High |
| B-02 | Two DWs move in opposite directions | 1 | Supported | none | Medium |
| B-03 | Maximum DW velocity of 640 m/s | 2 | Partially Supported | Minor | Medium |
| B-04 | Exchange-spring origin of the high DW speed | 2 | Unsupported | Minor | Medium |
| B-05 | Time-resolved imaging tracks DW motion directly | 1 | Supported | none | Medium |
| B-06 | Fine DW structure resolved during motion | 1 | Unsupported | Minor | Medium |
| B-07 | Composition label of the wire in Fig. 3 | 1 | Partially Supported | Minor | Medium |
| C-01 | Switching of circulation seen in a time-resolved series | 2 | Supported | none | Medium |
| C-02 | Switching in a few hundred picoseconds | 2 | Partially Supported | Minor | Medium |
| C-03 | Smaller width and contrast during 200 ps as a hint to the mechanism | 2 | Unsupported | Minor | Medium |
| C-04 | Switching threshold of 3×10^11 A/m² | 1 | Unsupported | Minor | Medium |
| D-01 | Spin-wave emission and propagation demonstrated | 2 | Partially Supported | Major | Medium |
| D-02 | Wave moves away from the DW by one wavelength per period | 2 | Partially Supported | Minor | Medium |
| D-03 | Waves seen come from neighbouring DWs; none is emitted by one of two DWs | 2 | Unsupported | Major | Medium |
| D-04 | "Backward propagation is not possible" because phase velocity is positive | 1 | Unsupported | Minor | Medium |
| D-05 | Simulated band gap for one propagation direction | 2 | Cannot Evaluate | Minor | Medium |
| E-01 | Magnetic resonances monitored up to several GHz | 2 | Partially Supported | Major | High |
| E-02 | Black–white contrast reverting every half period at each frequency | 1 | Partially Supported | Minor | Medium |
| E-03 | Œrsted field of 1 mT at 2.2×10^10 A/m² | 1 | Supported | none | High |
| E-04 | Mode frequency of about 3.7 GHz from simulation | 1 | Cannot Evaluate | Minor | Medium |
| E-05 | Frequencies above about 5 GHz are difficult | 1 | Supported | none | Medium |
| F-01 | Partial filling modes are relevant for the time scales of spintronics | 2 | Supported | none | Medium |
| F-02 | S/N reduction in 8-bunch mode | 1 | Supported | none | Medium |
| F-03 | Time-resolved ptychography precedent | 1 | Supported | none | High |
| F-04 | Camera cannot be used with register-based fast counting | 1 | Supported | none | Medium |
| F-05 | SOLEIL II bunch length | 1 | Supported | none | Low |
| F-06 | EIGER-iLGAD detector | 1 | Supported | none | High |
| F-07 | Data rate of 67 Gbit/s | 1 | Supported | none | High |
| F-08 | Forecast that low-filling modes will bring new insights | 1 | Unsupported | Minor | High |
| G-01 | Dipolar exchange length of 3 to 7 nm | 1 | Supported | none | High |
| G-02 | Energy slightly below the edge decreases absorption and keeps magnetic scattering | 1 | Supported | none | Medium |
| G-03 | DW speed of several hundred m/s and the role of the Œrsted field | 1 | Supported | none | Medium |
| G-04 | Curvature-induced non-reciprocity predicted | 1 | Supported | none | Medium |
## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Butcher et al., Soft x-ray ptychography with SOPHIE, Rev. Sci. Instrum. 96 (2025) | abstract | confirmed |
| C-002 | Butcher et al., Nanoscale domain-wall dynamics … weak perpendicular anisotropy, Phys. Rev. B 111 (2025) | abstract | confirmed |
| C-003 | Finizio et al., Scanning through space and time … time-resolved STXM, J. Phys. D 59, 383002 (2026) | abstract | confirmed |
| C-004 | Körber et al., Symmetry and curvature effects on spin waves in vortex-state hexagonal nanotubes, Phys. Rev. B 104, 184429 (2021) | abstract | confirmed |
| C-005 | Neethirajan et al., Soft X-ray phase nano-microscopy of micrometre-thick magnets, Phys. Rev. X 14, 031028 (2024) | abstract | confirmed |
| C-006 | Gómez-Cruz et al., Non-reciprocity and exchange-spring delay of domain-wall Walker breakdown …, Phys. Rev. B (2026) | abstract | confirmed |
| C-007 | Schöbitz et al., Fast domain wall motion governed by topology and Œrsted fields …, Phys. Rev. Lett. 123, 217201 (2019) | abstract | confirmed |
| C-008 | Baruffaldi et al., Single-photon counting pixel detector for soft X-rays, Commun. Phys. 8 (2025) | abstract | confirmed |
| C-009 | Otálora et al., Curvature-induced asymmetric spin-wave dispersion, Phys. Rev. Lett. 117, 227203 (2016) | metadata | unverified |
| C-010 | Finizio et al., Sub-100ps magnetic imaging at the PolLux endstation of the Swiss Light Source, Microsc. Microanal. 24(S2), 452 (2018) | metadata | unverified |
| C-011 | Martin et al., Experimental determination and micromagnetic analysis of spin wave modes in cylindrical nanowires, Phys. Rev. B 113 (2026) | abstract | confirmed |
| C-012 | Gubaidulin et al., SOLEIL II harmonic cavity study, IPAC 2024 | none | unverified |
| C-013 | Wintz et al., Magnetic vortex cores as tunable spin-wave emitters, Nat. Nanotechnol. 11, 948 (2016) | abstract | corrected |
| C-014 | Álvaro Gómez et al., Micromagnetics of magnetic chemical modulations in soft-magnetic cylindrical nanowires, Phys. Rev. B 106, 054433 (2022) | abstract | corrected |
| C-015 | Stancil and Prabhakar, Spin waves: theory and applications (Springer 2009) | metadata | unverified |
| C-016 | Pfeiffer, X-ray ptychography, Nat. Photon. 12, 9 (2018) | abstract | removed |
| C-017 | Eisebitt et al., Lensless imaging of magnetic nanostructures by X-ray spectro-holography, Nature 432, 885 (2004) | abstract | confirmed |
| C-018 | Bran et al., Domain wall propagation and pinning induced by current pulses in cylindrical modulated nanowires, Nanoscale 15, 8387 (2023) | abstract | confirmed |

## Appendix C: Limits of this review

- Only the paper's PDF and the arXiv listing were available; no supplementary material exists. Papers the text defers to (Gómez-Cruz 2026 PRB in full, 2027a, 2027b, Curci 2027) were not available. Claims that rest on them (C-04, D-05, E-04) are Unsupported or Cannot Evaluate.
- References were read at abstract level only, never in full text. Of the 18 sources in Appendix B, 11 are confirmed on abstracts, two were corrected (C-013, C-014), one was removed (C-016) and four are unverified (records only, not found or not opened: C-009, C-010, C-012, C-015). The record check used Crossref and arXiv lookups for about two dozen references; the older references without identifiers were not checked. A Crossref erratum for Schöbitz et al. was noted and not read.
- Values read from figures (DW positions in Fig. 3a, peak spacing in Fig. 5d, contrast reversal in Fig. 4) come from the embedded images or the vector curves at 400 dpi with the uncertainties stated; the guide lines in the paper are not data, and a half-contrast DW position is one of several possible definitions (two such readings of Fig. 3a differ by up to 25%, see B-03).
- Order-of-magnitude estimates of heating and spin-transfer velocity use textbook values for permalloy (heat capacity, polarization 0.7, Ms 8×10^5 A/m) that I did not take from an opened source.
- The statement about phase and group velocity (D-04) is a calculation from the wave equation; no textbook was opened.
- Phase 7 was run by a separate agent that did not see the reasoning behind the review; its log is `07_verification.md`.
