# Review of "Time-resolved X-ray Magnetic Circular Dichroism Ptychography at the HERMES beamline of synchrotron SOLEIL"

| | |
|---|---|
| Paper | arXiv:2611.40044 v1 (29 Nov 2026) |
| Notices on the paper | none found on the arXiv listing, checked 2026-12-18 |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.2 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.352 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: 19 of the 31 outside sources were opened (11 in full text, 8 as abstracts); 16 are confirmed (13) or corrected (3) for the statement they are used for and 15 stay unverified (12 were not opened beyond their records, because the publishers' pages were not reachable from this environment or hold no abstract; 3 were opened as abstracts that do not settle the statement). Statements that rest on an unverified source are marked as such below.

## 1. Summary

The paper reports the implementation of stroboscopic, frequency-locked time-resolved XMCD ptychography at the HERMES beamline of SOLEIL and demonstrates it on single FeNi nanowires: a domain wall following an ac current (Fig. 3), switching of the circulation at a chemical modulation (Fig. 4), spin-wave emission from a domain wall (Fig. 5), and the driven response of a wire at GHz frequencies (Fig. 6). The implementation works: delay-ordered, excitation-locked XMCD images are shown in full and 8-bunch filling modes, the probe-limited time resolution is below 100 ps in the modes used (47 and 89 ps), and the main observations match what the images show when read independently (for instance, the wall in Fig. 3a oscillates by 300–450 nm and its largest two-frame average speed reads about 560 m/s ± 100 m/s, of the order of the paper's 640 m/s). Two headline statements are only partly supported: the abstract's "magnetic resonances" (Sec. 3.5 itself says the response could not be related to a resonance), and the 10 nm length scale presented as the opportunity (no resolution is estimated for the dynamic images, whose finest measured feature is about 50 nm). Several secondary physical statements are asserted or deferred to forthcoming papers, and there are a handful of numerical slips. The most important reason for caution is that the paper's headline performance numbers (time and space resolution of the time-resolved images) are stated from facility parameters and from the method's general capability, not measured on these data.

**In plain language.** The authors added the ability to film fast magnetic motion in tiny wires at a synchrotron, using a technique that can in principle see details around 10 nanometres. Their films show a magnetic boundary moving, a magnetic switch flipping in a few hundred picoseconds, and a wave spreading away from a boundary. What they did not do is show that the films are sharp to 10 nanometres or that they caught a resonance; those two statements go further than the pictures.

## 2. What the paper establishes

- Time-resolved XMCD ptychography with excitation locked to the ring frequency or its harmonics was implemented, and produced delay-resolved images in full and 8-bunch filling (A-01, A-13, A-12; Figs. 3–6).
- The X-ray probe pulse is 47 ps FWHM (full filling) and 89 ps (8-bunch), below 100 ps; this is how the cited sources define resolution (A-05, A-03).
- The 8-bunch mode gives about a 30-fold gain in useful photons for processes much shorter than the pulse period at a fivefold cost in total flux (recomputed 147.64/5 = 29.5), and a S/N cost of √5 (D-05, G-02).
- A domain wall oscillated by 300–450 nm in one period in Fig. 3a, with a largest two-frame average speed of about 560 m/s ± 100 m/s on the return stroke (the paper quotes 640 m/s; C-02 in part), and two neighbouring walls move in opposite directions under opposite Oersted-field senses (C-01, C-03, C-05).
- The circulation contrast of a chemical modulation reverses between the 200 ps and 500 ps frames of Fig. 4 (D-02).
- A periodic dynamic contrast of period about 170 nm moves away from a domain wall at 1056.61 MHz (E-01, E-03); the cited prior experiments on curvature-induced asymmetry were on hexagonal nanotubes (E-06).
- The wire responds to an ac Oersted field of about 0.9 mT with a black-white contrast reversing with delay at GHz harmonics (F-02, F-03).
- Method capability: soft X-ray ptychography routinely reaches below 10 nm (B-01, B-02, B-03), and the dipolar exchange length is 3–6 nm (recomputed).
- Sound practice in the methods: the transmitted pulse is monitored on a 10 GHz oscilloscope and checked against the wire resistance (Eq. 1); the ring reference signal is delayed in 10 ps steps; the numbers that can be recomputed mostly agree (Topic 8 of the methods).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: The 10 nm length scale is not shown for the time-resolved images (B-04)

The synopsis presents time-resolved ptychography at HERMES as opening dynamics at "the 10 nm length scale" and the abstract rests its outlook on the capability of ptychography to reach 10 nm (B-03, established in the literature, C-002). The paper gives the zone plate (50 nm outermost zones), the camera and the scan size, but no sample-to-detector distance, scan step, exposure or reconstruction pixel size, and none of Figs. 1–6 carries a resolution estimate. The finest feature I could measure in the dynamic images is about 45–55 nm FWHM across the wire (Fig. 4, reading uncertainty about ±10 nm), which bounds the resolution from above only. Sec. 4.2 says nanometre-scale resolution "becomes practically viable" with fourth-generation sources. Narrower statement that stands: time-resolved XMCD ptychography at HERMES resolves magnetic structure at the 50 nm scale; the method's 10 nm capability has not been shown in the time-resolved mode. What would resolve it: a Fourier ring correlation or edge-profile resolution estimate for the delay-resolved images, with the camera distance and pixel size.

#### I-2: "Magnetic resonances, up to several GHz" is not what Sec. 3.5 reports (F-01)

The abstract says the authors "demonstrated the monitoring of ... magnetic resonances, up to several GHz". Sec. 3.5 shows two frames series (704.404 and 2817.616 MHz, Fig. 6) of a driven response with black-white contrast reversing with delay, and says that the current "could not be quantified at higher frequencies" than 2 GHz, that "we could not track the phase of the excitations in this experiment, so that we cannot discuss this response in relation to the resonance frequency, expected to be around 3.7 GHz", and that the actual mode "may however be lower". No amplitude or phase versus frequency, no resonance curve and no mode profile is shown, and Fig. 6 has no scale bar or contrast scale. The driven response at GHz harmonics stands (F-02, F-03); the identification as a resonance does not. What would resolve it: the dynamic contrast amplitude and phase versus frequency across the expected mode with the current at the wire calibrated, or rewording the abstract to "driven response".

## 4. Minor and cosmetic points

- A-04: the "on the order of 50 ps" is the probe pulse in full filling; electrical timing (jitter, edge at the sample, time zero) is not measured, and the 8-bunch mode is 89 ps. Locked excitation can add bunch-to-bunch phase spread (C-002, shown for the SLS; the sources opened do not show whether it applies at SOLEIL).
- A-07: Fig. 2c shows a 5 Ω sample, but 15 µΩ·cm and 20–25 µm give about 64–80 Ω (245 nm wires) or 210–260 Ω (135 nm wires); the current above about 2 GHz could not be quantified.
- C-02: 640 m/s is called a maximum, but the paper gives no rule for the DW position and no uncertainty; my reading of the frames is about 560 m/s ± 100 m/s as a two-frame average, and the authors' own guide curve implies only about 340 m/s. The companion paper (C-007) warns that coherent reversal can be misread as fast DW motion at larger current, and Fig. 3a (4×10^10 A/m²) lies in the range of the companion's Fig. 6 (3 and 4.9×10^10 A/m²).
- C-04, E-04, E-05, F-05, D-01: physical interpretations (exchange-spring speed, one-way spin-wave emission, TetraX band gap, 3.7 GHz mode, 3×10^11 A/m² threshold) rest on analyses or data shown in other papers; the paper states that physics is not analysed here (p. 11), which limits their severity.
- D-03: the low-contrast interval at 300–400 ps in Fig. 4 could be switching-time jitter averaged over pulses; D-04: real-time circulation reversal in a wire is shown in the companion paper.
- E-02: "clearly show" the 170 nm wavelength rests on hand-drawn guide lines with no uncertainty or noise level; E-07: detecting 25 nm waves is not backed by a resolution measurement; C-06 likewise for fine DW structure.
- F-06: the 50 ps limit holds for full filling; Table 1 gives 89–98 ps for partial filling modes that the same paragraph recommends.
- G-05: the SOLEIL II 9 ps RMS could not be checked, and the work the paper cites is not identified: its entry (no title; Gubaidulin, Gamelin, Loulergue, Nagaoka, Schreiber; 2024; IPAC2024) differs in authors, year and venue from the record I matched (C-012). The MBA brightness gain (G-04) is in the abstract of Borland et al. 2014 (C-024). G-08: Mokso et al. report 7.7 GB/s (about 62 Gbit/s), not 7.7 Gbit/s; the correction supports the paper's point. G-10: the forecast is a belief, not a result.
- Cosmetic: the eleventh harmonic is 3874.222 MHz, not 3885.222 MHz (F-04); Table 1 gives 252.202 MHz for full filling (text: 352.202 MHz), and its single-bunch row (0.8476 MHz, 1179.8 ns) is 0.1 % off the revolution frequency implied by its 8-bunch row (0.8466 MHz, 1181.1 ns); 18 ps RMS against 47 ps FWHM differs by 10 % for a Gaussian (A-03); the Fig. 5 label prints "1056,51 MHz" and its caption calls one sixth of the excitation period "one sixth of the RF period"; the Fig. 3 caption gives Fe70Ni30 for the whole 245 nm wire; Sec. 1.1 has no text; "CC-BY, (????)" appears in the references and acknowledgements; two entries are titled "Characterization of azimuthal anisotropy in FeNi nanowires" (2027a, 2027b) and two Gómez-Cruz et al. 2026 entries are not distinguished; Nature 332 should be 432 (Eisebitt), Nanoscale 18 should be 15 (Bran), Nature 547, 238 should be 328 (Donnelly), and Phys. Rev. B 144 should be 114 (Gómez-Cruz et al. 2026); the "10 nm" sentence on p. 5 has no citation.

## 5. Concerns raised at intake

Not applicable: standard review, with no concerns from a user (the intake question was not asked because the run is automated).

## 6. References

Opened in full text (arXiv versions): Butcher et al. 2025b (supports A-13), Finizio et al. 2026 (supports B-01, A-12, G-03), Körber et al. 2021b and Giordano et al. 2023 (support E-06), Baumgartner et al. 2017 and Schöbitz et al. 2019 (benchmarks and context), Gómez-Cruz et al. 2026 (supports C-04 in part, D-04 in part), Baruffaldi et al. 2025 (supports G-06), Martin et al. 2026, Schöbitz et al. 2021 and Körber et al. 2021a (the TetraX method paper). Opened as abstracts: Mokso et al. (contradicts the unit in G-08), Correa et al. (supports G-09), Neethirajan et al. (supports A-10 in part), Borland et al. 2014 (supports G-04), Hettel 2014 (context for G-04), Yan et al. 2011 and Stöhr et al. (neither settles the statement it is cited for), and the record matched to Gubaidulin et al. (not shown to be the work the paper cites; G-05 stays open). Not opened beyond the record: Shapiro 2014, Hitchcock 2015, Pfeiffer 2018, Otálora 2016, Wintz 2016, Mayr 2021, Bunk 2008, Finizio 2018, Álvaro Gómez et al. 2022, Eshbach & Damon 1960, Damon & Eshbach 1961 and Banterle 2013 (the publishers' pages were not reachable or hold no abstract). Of the 91 reference records checked by identifier in Phase 1, 89 matched; two differed (an accent in a name; and the Gubaidulin et al. entry, whose authors, year and venue differ from the record found, which is probably not the cited work), apart from the volume or page slips listed in section 4. Phase 7 re-checked the four slips and 12 further records by Crossref; all agreed. No notice, correction or retraction was found in Phase 1 for any of them, and the Crossref records of 21 of the sources in Appendix B, read in Phase 7, carry no update relation.

## 7. Methods

Sound: the frequency-locked pump-probe scheme, the ring-referenced delay chain, the monitoring of ns pulses with a pick-off and a 10 GHz scope, and the arithmetic of Sec. 3.3 and 4. Gaps: no reconstruction or acquisition parameters (Topic 1), no resolution estimate and no incidence angle (Topic 2), no time zero, electrical edge or jitter measurement (Topic 3), no current at GHz frequencies and no temperature values (Topic 4), no count of wires or runs (Topic 5), hand-drawn guides in place of extraction (Topic 6), simulations not shown (Topic 7), data on request only (Topic 9).

## 8. What would settle the open questions

1. (Resolves I-1.) A resolution estimate (Fourier ring correlation or edge profile) for the dynamic images, with the detector distance, step, exposure and reconstruction pixel size.
2. (Resolves I-2.) Amplitude and phase of the dynamic contrast versus frequency across the expected 3.7 GHz mode, with the current at the wire measured at each frequency; or rewording the abstract.
3. The current waveform at the sample beside a time-resolved series, with a definition of time zero, and a measurement of the timing jitter between the pulse source and the ring clock (A-04, D-02).
4. DW position with a stated rule and uncertainty, and finer delay steps around the central position of Fig. 3a, and a check that the circulation reversal is not coherent (C-02).
5. Single-polarization and raw data for one delay series; the number of wires and runs (P-6, P-10, P-20).
6. A noise estimate and a pump-off or off-resonance control for the difference images of Fig. 5c; an objective extraction of the 170 nm wavelength (E-02).
7. Images of a neighbouring DW with the opposite circulation sequence, and the TetraX dispersion (E-04, E-05).

Items 1 and 2 are the smallest set that resolves the Major findings. There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: implementation of time resolution in soft-X-ray ptychography at HERMES | established |
| A-05: DW dynamics and switching monitored with sub-100 ps resolution | established (probe-limited; electrical timing unmeasured) |
| B-03: capability of ptychography to reach or exceed 10 nm | established (literature; not shown here) |
| B-04: opportunities at the 10 nm length scale | established in part |
| D-02: switching of circulation in a few hundred picoseconds | established |
| E-01: spin-wave emission and propagation | established |
| F-01: magnetic resonances up to several GHz | established in part |
| G-01: relevance of partial filling modes for spintronics time scales | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Time resolution implemented at HERMES | 2 | Supported | none | High |
| A-02 | Wire resistivity | 1 | Supported | none | Medium |
| A-03 | Bunch length in full filling | 1 | Supported | none | Medium |
| A-04 | Effective time resolution of about 50 ps | 2 | Partially Supported | Minor | Medium |
| A-05 | Sub-100 ps resolution for DW dynamics and switching | 2 | Supported | none | Medium |
| A-06 | Electrical losses | 1 | Supported | none | Medium |
| A-07 | Current monitoring through the transmitted signal | 1 | Partially Supported | Minor | Medium |
| A-08 | Temperature estimate from resistance | 1 | Supported | none | Medium |
| A-09 | Vortex state in the 245 nm wires | 1 | Supported | none | Medium |
| A-10 | Photon energy below the Fe L3 edge | 1 | Supported | none | Medium |
| A-11 | Probe overlap of 30–50 % | 1 | Supported | none | Low |
| A-12 | 2D detector excludes register-based fast counting | 1 | Supported | none | Medium |
| A-13 | Prior time-resolved ptychography | 1 | Supported | none | High |
| B-01 | The 10 nm statement | 1 | Supported | none | Medium |
| B-02 | Resolution set by the maximum scattering angle | 1 | Supported | none | Medium |
| B-03 | Capability of ptychography: 10 nm and the dipolar exchange length | 1 | Supported | none | Medium |
| B-04 | 10 nm length scale in the time-resolved implementation | 2 | Partially Supported | Major | Medium |
| C-01 | DW follows the ac excitation | 1 | Supported | none | High |
| C-02 | DW speed of 640 m/s | 2 | Partially Supported | Minor | Medium |
| C-03 | Two consecutive DWs move in opposite directions | 1 | Supported | none | Medium |
| C-04 | Exchange-spring origin of the high speed | 2 | Partially Supported | Minor | Medium |
| C-05 | Time-resolved tracking gives a more reliable speed | 1 | Supported | none | Medium |
| C-06 | Fine DW structure may be resolved | 1 | Unsupported | Minor | Medium |
| D-01 | Switching threshold of 3×10^11 A/m² | 1 | Cannot Evaluate | Minor | Medium |
| D-02 | Switching of the modulation circulation within a few hundred picoseconds | 2 | Supported | none | Medium |
| D-03 | Hints about the switching mechanism from the contrast change | 2 | Partially Supported | Minor | Medium |
| D-04 | Real-time dynamics of circulation switching not previously reported | 1 | Partially Supported | Minor | Medium |
| D-05 | 30 : 1 advantage of the 8-bunch mode | 1 | Supported | none | High |
| E-01 | Spin-wave emission and propagation imaged | 2 | Supported | none | Medium |
| E-02 | Wavelength of 170 nm and one wavelength per period | 2 | Partially Supported | Minor | Medium |
| E-03 | Waves on both sides of the DW | 2 | Supported | none | Medium |
| E-04 | No SW emission from one of two DWs; waves from neighbours | 2 | Unsupported | Minor | Medium |
| E-05 | TetraX confirmation of a band gap for one direction | 2 | Cannot Evaluate | Minor | Medium |
| E-06 | Prior experiments only on hexagonal nanotubes | 1 | Supported | none | Medium |
| E-07 | Detecting spin waves down to 25 nm wavelength | 1 | Unsupported | Minor | Medium |
| F-01 | Monitoring of magnetic resonances up to several GHz | 2 | Partially Supported | Major | High |
| F-02 | Oersted field of 1 mT | 1 | Supported | none | High |
| F-03 | Black-white contrast reversing every half period | 1 | Supported | none | Medium |
| F-04 | Frequency range written out | 1 | Contradicted | Cosmetic | High |
| F-05 | Expected resonance near 3.7 GHz | 2 | Cannot Evaluate | Minor | Medium |
| F-06 | Time resolution limit of 50 ps for ferromagnetic resonance | 1 | Partially Supported | Minor | High |
| G-01 | Relevance of partial filling modes for spintronics time scales | 1 | Supported | none | Medium |
| G-02 | S/N reduction slightly above 2 | 1 | Supported | none | High |
| G-03 | Hybrid filling unsuitable for ptychography | 1 | Supported | none | Medium |
| G-04 | Brightness gain of multi-bend-achromat sources | 1 | Supported | none | Medium |
| G-05 | SOLEIL II bunch length | 1 | Cannot Evaluate | Minor | Low |
| G-06 | EIGER-iLGAD down to 550 eV and Fe L3 ptychography | 1 | Supported | none | High |
| G-07 | Data rate of 67 Gbit/s | 1 | Supported | none | High |
| G-08 | GigaFRoST streaming rate | 1 | Contradicted | Minor | Medium |
| G-09 | TEMPUS frame rate and time-stamping | 1 | Supported | none | Medium |
| G-10 | Forecast of value | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Butcher et al., Nanoscale domain-wall dynamics in micromagnetic structures with weak perpendicular anisotropy, Phys. Rev. B 111, L220409 (2025); arXiv:2408.14172 | full_text | corrected |
| C-002 | Finizio et al., Scanning through space and time: past, present, and future of time-resolved scanning transmission soft X-ray microscopy, J. Phys. D 59, 383002 (2026); arXiv:2605.17210 | full_text | confirmed |
| C-003 | Körber et al., Symmetry and curvature effects on spin waves in vortex-state hexagonal nanotubes, Phys. Rev. B 104, 184429 (2021); arXiv:2108.07103 | full_text | confirmed |
| C-004 | Giordano et al., Confined spin waves in magnetochiral nanotubes with axial and circumferential magnetization, Phys. Rev. Mater. 7, 024405 (2023); read as arXiv:2204.12995 (preprint) | full_text | corrected |
| C-005 | Baumgartner et al., Spatially and time-resolved magnetization dynamics driven by spin-orbit torques, Nat. Nanotechnol. 12, 980 (2017); read as arXiv:1704.06402 | full_text | confirmed |
| C-006 | Schöbitz et al., Fast domain wall motion governed by topology and Œrsted fields in cylindrical magnetic nanowires, Phys. Rev. Lett. 123, 217201 (2019); read as arXiv:1903.08377 | full_text | confirmed |
| C-007 | Gómez-Cruz et al., Nonreciprocity and exchange-spring delay of domain-wall Walker breakdown in magnetic nanowires with azimuthal magnetization, Phys. Rev. B 114, 134425 (2026); arXiv:2603.03715 v2 | full_text | corrected |
| C-008 | Baruffaldi et al., Single-photon counting pixel detector for soft X-rays, Commun. Phys. 8, 321 (2025); arXiv:2503.04437 | full_text | confirmed |
| C-009 | Mokso et al., GigaFRoST: the gigabit fast readout system for tomography, J. Synchrotron Rad. 24, 1250 (2017) | abstract | confirmed |
| C-010 | Correa et al., TEMPUS, a Timepix4-based system for the event-based detection of X-rays, J. Synchrotron Rad. 31, 1209 (2024) | abstract | confirmed |
| C-011 | Neethirajan et al., Soft X-ray phase nanomicroscopy of micrometer-thick magnets, Phys. Rev. X 14, 031028 (2024) | abstract | confirmed |
| C-012 | Gubaidulin, Gamelin, Loulergue, Nagaoka, Schreiber, Proceedings of IPAC2024 (2024), as listed in the paper; candidate record, not shown to be the cited work (authors, year and venue differ): Gubaidulin et al., Interaction of intrabeam scattering, longitudinal wakefield and a passive harmonic rf cavity in SOLEIL II, J. Phys.: Conf. Ser. 3094, 012030 (2025) | abstract | unverified |
| C-013 | Martin et al., Experimental determination and micromagnetic analysis of spin wave modes in cylindrical nanowires, Phys. Rev. B 113, 134423 (2026); arXiv:2508.15591 v1 | full_text | confirmed |
| C-014 | Schöbitz et al., Time-resolved imaging of Œrsted field induced magnetization dynamics in cylindrical magnetic nanowires, Appl. Phys. Lett. 118, 172411 (2021); arXiv:2102.03067 | full_text | confirmed |
| C-015 | Stöhr et al., Principles of X-ray magnetic dichroism spectromicroscopy, Surf. Rev. Lett. 5, 1297 (1998) | abstract | unverified |
| C-016 | Shapiro et al., Chemical composition mapping with nanometre resolution by soft X-ray microscopy, Nat. Photonics 8, 765 (2014) | metadata | unverified |
| C-017 | Pfeiffer, X-ray ptychography, Nat. Photonics 12, 9 (2018) | metadata | unverified |
| C-018 | Otálora et al., Curvature-induced asymmetric spin-wave dispersion, Phys. Rev. Lett. 117, 227203 (2016) | metadata | unverified |
| C-019 | Wintz et al., Magnetic vortex cores as tunable spin-wave emitters, Nat. Nanotechnol. 11, 948 (2016) | metadata | unverified |
| C-020 | Bunk et al., Influence of the overlap parameter on the convergence of the ptychographical iterative engine, Ultramicroscopy 108, 481 (2008) | metadata | unverified |
| C-021 | Finizio et al., Sub-100ps magnetic imaging at the PolLux endstation of the Swiss Light Source, Microsc. Microanal. 24 (S2), 452 (2018) | metadata | unverified |
| C-022 | Banterle et al., Fourier ring correlation as a resolution criterion for super-resolution microscopy, J. Struct. Biol. 183, 363 (2013) | metadata | unverified |
| C-023 | Körber et al., Finite-element dynamic-matrix approach for spin-wave dispersions in magnonic waveguides with arbitrary cross section, AIP Adv. 11, 095006 (2021); read as arXiv:2104.06943 v1 | full_text | confirmed |
| C-024 | Borland et al., Lattice design challenges for fourth-generation storage-ring light sources, J. Synchrotron Rad. 21, 912 (2014) | abstract | confirmed |
| C-025 | Hettel, DLSR design and plans: an international overview, J. Synchrotron Rad. 21, 843 (2014) | abstract | confirmed |
| C-026 | Álvaro Gómez et al., Micromagnetics of magnetic chemical modulations in soft-magnetic cylindrical nanowires, Phys. Rev. B 106, 054433 (2022) | metadata | unverified |
| C-027 | Yan et al., Fast domain wall dynamics in magnetic nanotubes: Suppression of Walker breakdown and Cherenkov-like spin wave emission, Appl. Phys. Lett. 99, 122505 (2011) | abstract | unverified |
| C-028 | Eshbach and Damon, Surface magnetostatic modes and surface spin waves, Phys. Rev. 118, 1208 (1960) | metadata | unverified |
| C-029 | Damon and Eshbach, Magnetostatic modes of a ferromagnet slab, J. Phys. Chem. Solids 19, 308 (1961) | metadata | unverified |
| C-030 | Hitchcock, Soft X-ray spectromicroscopy and ptychography, J. Electron Spectrosc. Relat. Phenom. 200, 49 (2015) | metadata | unverified |
| C-031 | Mayr et al., Spin-wave emission from vortex cores under static magnetic bias fields, Nano Lett. 21, 1584 (2021) | metadata | unverified |

## Appendix C: Limits of this review

- The publishers' pages (APS, IOP, IUCr, Nature) were not reachable from this environment. C-016 to C-022, C-026 and C-028 to C-031 were not opened beyond their records, and C-012, C-015 and C-027 only as abstracts; so the SOLEIL II bunch length (G-05) is unchecked and the work the paper cites for it is not identified.
- Sources read as arXiv versions (C-001 to C-007, C-013, C-014, C-023) may differ from the published versions in wording; C-002 was read as v1 of May 2026 and published in September 2026.
- No supplementary material exists or is referred to. The simulations (E-05, F-05), the static switching threshold (D-01) and the exchange-spring analysis (C-04) are in other papers that were not supplied (Curci et al. 2027 and Gómez-Cruz et al. 2027a, b are not yet available).
- Values read from figures (the DW speed of Fig. 3a, 170 nm, feature widths, Fig. 3b speeds) come from enlarged crops, the embedded images and the vector guide lines of the PDF, with reading uncertainties of 3–30 %, stated where used; the paper gives no uncertainty for them. Fig. 3 has one scale bar, under panel (b), which I applied to panel (a).
- I did not search the wider literature for other time-resolved ptychography or spin-wave non-reciprocity reports beyond the sources named; statements of absence (D-04, E-06 "only a few") are limited to those sources.
- Estimates of heating and of the effect of bunch length on the amplitude at GHz use stated assumptions (C_v about 3.9 MJ/m³K, Gaussian bunch) and are order-of-magnitude checks only.
