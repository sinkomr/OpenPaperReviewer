# Review of "Terahertz-driven coherent magnon dynamics in a spin-orbit coupled antiferromagnet Sr2IrO4"

| | |
|---|---|
| Paper | arXiv:2612.23326v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a single-cycle THz pulse launches a coherent magnon near 0.5 THz in antiferromagnetic Sr2IrO4. That observation holds, and the oscillation is large compared with published near- and mid-infrared pump results. The mechanism and the quantitative support are weaker than stated: the E² law breaks above 0.44 MV/cm, the definition of the plotted amplitude is incomplete, and the pump overlaps infrared-active phonons that offer a second route not considered. The most important point is that the data show a second-order THz drive but do not establish which one, or that spin-orbit coupling enhances it.

**In plain language.** A very short, strong terahertz pulse sets the magnetic moments in this crystal wobbling, and the wobble is measured with a laser. That part is convincing and the wobble is large. Why it happens, and how it grows with pulse strength, are less settled than the paper says.

## 2. What the paper establishes

- A coherent oscillation below the Néel temperature that softens and disappears on heating (B-01, D-01), at a frequency matching the known magnon (B-02), with a four-fold dependence on pump polarization (B-03).
- Oscillation amplitude well above published infrared-pumped values, across different samples (C-01, C-02, C-03), at lower incident and, by our estimate, lower absorbed fluence (C-05, C-06), so the THz pulse is an efficient route to excite it (F-05).
- Trends of broadening and softening with field (E-03).
- The GHz precedents it cites are as described (F-07).

Done well: the temperature series is a clear magnetic-order control, and the field and temperature series together give a coherent picture of the same mode.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The quadratic field law holds over a narrower range than stated (E-01)

The E² law holds from 0.16 to 0.44 MV/cm (log-log slope 2.1). At 0.63 MV/cm the Fig. 3b point is 0.68 where E² gives 1.02. The text says 0.6 MV/cm, where there is no data point, and the abstract gives no limit. The break stays with other amplitude measures. Fig. 3b is described as the square root of the Fig. 3a intensity; peak heights give a different high-field curve, while peak area (height times linewidth) reproduces it to within 9% (E-02, a minor point of definition). Stating the definition and showing time-domain fits would settle both.

![Fig. 3b values against two readings of its definition](figures/fig3b_recomputed.png)

*What to look at. Redrawn by the reviewer from the vector coordinates of Figs. 3a and 3b of Kim et al., arXiv:2612.23326v1: plotted amplitude, square roots of the Fig. 3a peak height and of the fitted peak area (each scaled at 0.44 MV/cm), and an E² curve through the 0.44 MV/cm point.*

#### I-2: The drive is second order, but its route and the role of spin-orbit coupling are open (F-01, F-02)

The quadratic low-field law, angle dependence and weak pump weight at 0.52 THz show a difference-frequency drive. The pump also covers in-plane infrared-active phonons at 3.09, 3.45 and 4.14 THz [C-003], where much of its absorbed energy goes and which could drive the magnon through phonon-magnon coupling, also quadratically in E. Electronic (virtual) stimulated Raman scattering is not separated from this. No measurement or calculation shows enhancement by spin-orbit coupling; the cited theory concerns Kitaev materials [C-008]. Pulses filtered to avoid or hit the phonons would discriminate.

#### I-3: Low photocarrier generation is argued, not measured (F-04)

Sub-gap photons exclude one-photon interband absorption, and our estimate from the phonon parameters [C-003] puts THz absorption below that of the infrared pumps [C-001]. No carrier-sensitive measurement is shown, however. A small offset remains in the Kerr trace beyond 6 ps, and the Discussion itself attributes saturation to field-generated carriers.

#### I-4: The tunneling explanation of the saturation is not supported (E-04, E-05)

The threshold uses the 5.5 Å cell edge; the Ir-Ir spacing 3.89 Å gives 1.29 MV/cm, not 0.91. It also compares with the incident field, while the field inside the material is at most about half that (estimate from the phonon parameters and the pump waveform). Saturation starts near 0.5 MV/cm incident. The cited theory sets the length to the doublon-hole correlation length, approximated by a lattice spacing [C-005] [C-006].

#### I-5: The universality conclusion does not follow (D-03)

The fitted exponent of the frequency is about 0.3. Reading it as β = 0.15 assumes frequency ∝ M², which is not stated or justified; with frequency ∝ M, β ≈ 0.30. Static X-ray critical scattering gives β = 0.195(4) [C-004].

## 4. Minor and cosmetic points

- A-01: TN = 230 K is asserted; the paper's fit curve ends near 224 K.
- A-02: the waveform gives about 450 µJ/cm² at 1 MV/cm, not 176; this narrows the margin over infrared pumping but does not reverse it.
- E-02: say that Fig. 3b corresponds to the integrated, not peak, intensity, if so.
- B-04: the pump has about 6% of peak spectral amplitude at 0.52 THz, not none.
- B-05: "1 mrad" is the first excursion; the oscillation amplitude is about 0.5 mrad.
- B-06: a 0.09 mrad offset remains beyond 6 ps.
- C-04: the 800 nm comparison could not be checked.
- D-02: state TN, fit range and uncertainty.
- E-06: the mid-IR tunneling premise is not estimated, and 138 meV exceeds the quoted 0.1 eV gap.
- E-07: excludes magnon pairs at (π/2,π/2) only.
- F-03: two-magnon suppression is asserted; that continuum starts near twice the gap.
- F-06: the priority statement cannot be verified.
- Cosmetic: refs. [23] and [40] are the same paper; "Fig. 1(d)" for the 3 THz central frequency should be Fig. 1(e); "Zenner", "Lorentizan".
- Fig. 3d frequencies (0.46-0.59 THz) vary with field; the field used for Figs. 1d, 1e and 2 should be stated.

## 6. References

[24] and [21] support the comparison amplitudes (read as preprints). [37] and [38] support the threshold formula only with a correlation length approximated by the lattice spacing. [43] supports the spin-orbit argument in part (different lattice). [35] reports the optical phonons and does not itself state that THz absorption is weaker; our estimate supports that statement by another route. [33], [9], [16], [36] and [8] (abstract) support their uses. [34] could not be read beyond the abstract. Not cited and relevant: infrared phonon spectroscopy [C-003] and static critical exponents [C-004].

## 7. Methods

Sound: temperature dependence as a control, polarization dependence, vector figures. Gaps: no field calibration or fluence method; no probe-polarization test; no description of FFT or fit processing; no error bars or scan numbers; no data statement.

## 8. What would settle the open questions

1. Damped-oscillator fits of the time traces at every field, with background and errors, and a stated amplitude (I-1).
2. THz pulses filtered above and below the 3-4 THz phonons (I-2).
3. Transient reflectivity or THz conductivity against field (I-3, I-4).
4. Absorbed fluence and internal field from ε(ω) and the film-substrate stack (I-4).
5. A same-sample comparison with infrared pumping.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: coherent magnon after THz excitation | established |
| E-01: amplitude quadratic in field | established in part |
| F-01: excitation by impulsive stimulated Raman scattering | established in part |
| F-02: enhanced by spin-orbit coupling | established in part |
| C-01: larger amplitude than infrared pumping | established |
| C-06: THz generates magnons more efficiently | established |
| F-04: minimal photocarrier generation | established in part |
| F-05: efficient route to excite spin dynamics | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Néel temperature | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | THz fluence | 1 | Contradicted | Minor | Medium |
| B-01 | Coherent magnon after THz excitation | 2 | Supported | none | High |
| B-02 | Frequency agrees with the known magnon | 1 | Supported | none | High |
| B-03 | Four-fold pump-polarization dependence | 2 | Supported | none | Medium |
| B-04 | No pump weight at the magnon frequency | 1 | Partially Supported | Minor | Medium |
| B-05 | Signal of 1 mrad | 2 | Partially Supported | Minor | High |
| B-06 | No long-lived component beyond 6 ps | 2 | Partially Supported | Minor | Medium |
| C-01 | Larger amplitude than near- or mid-infrared pumping | 2 | Supported | none | Medium |
| C-02 | Mid-infrared reference value | 1 | Supported | none | Medium |
| C-03 | Near-infrared reference values | 1 | Supported | none | Medium |
| C-04 | 800 nm pump shows no oscillation | 1 | Cannot Evaluate | Minor | Low |
| C-05 | Lower THz absorption | 2 | Supported | none | Medium |
| C-06 | THz generates magnons more efficiently | 2 | Supported | none | Medium |
| D-01 | Temperature dependence | 1 | Supported | none | High |
| D-02 | Power-law fit | 2 | Partially Supported | Minor | Medium |
| D-03 | Two-dimensional universality | 2 | Unsupported | Major | Medium |
| E-01 | Quadratic field scaling | 2 | Partially Supported | Major | High |
| E-02 | Definition of the plotted amplitude | 1 | Partially Supported | Minor | Medium |
| E-03 | Broadening and redshift with field | 2 | Supported | none | Medium |
| E-04 | Saturation matches the tunneling threshold | 2 | Unsupported | Major | Medium |
| E-05 | Carriers cause the saturation | 2 | Unsupported | Major | Medium |
| E-06 | Tunneling in the mid-infrared case | 2 | Unsupported | Minor | Low |
| E-07 | Parametric magnon-pair process excluded | 2 | Partially Supported | Minor | Medium |
| F-01 | Excitation by impulsive stimulated Raman scattering | 2 | Partially Supported | Major | Medium |
| F-02 | Enhanced by spin-orbit coupling | 3 | Partially Supported | Major | Medium |
| F-03 | Virtual processes and two-magnon suppression | 2 | Unsupported | Minor | Low |
| F-04 | Photocarrier generation minimized | 2 | Partially Supported | Major | Medium |
| F-05 | Efficient route (conclusion) | 2 | Supported | none | Medium |
| F-06 | Highest-frequency Raman-driven magnon | 2 | Cannot Evaluate | Minor | Low |
| F-07 | ICM precedents limited to GHz | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al., arXiv:2411.10579 | full_text | confirmed |
| C-002 | de la Torre et al., arXiv:2112.08397 | full_text | confirmed |
| C-003 | Pröpper et al., arXiv:1602.06090 | full_text | confirmed |
| C-004 | Vale et al., arXiv:1506.07720 | full_text | confirmed |
| C-005 | Oka, arXiv:1105.3145 | full_text | confirmed |
| C-006 | Andrei et al., arXiv:2505.15343 | full_text | confirmed |
| C-007 | J. Kim et al., arXiv:1110.0759 | full_text | confirmed |
| C-008 | Yang et al., arXiv:2106.02645 | full_text | confirmed |
| C-009 | Blank et al., arXiv:2305.02971 | full_text | confirmed |
| C-010 | Mashkovich et al., PRL 123, 157202 | abstract | confirmed |
| C-011 | Afanasiev et al., PRX 9, 021020 | abstract | confirmed |
| C-012 | Binder and Landau, PRB 13, 1140 | abstract | confirmed |
| C-013 | Moon et al., arXiv:0910.4377 | full_text | confirmed |
| C-014 | Gim et al., arXiv:1509.06409 | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material or data were supplied. Numbers were taken from the vector drawing coordinates of the figures.
- [21], [24], [33], [35], [16], [9], [43], [38] were read as preprints, several only in the passages relevant here.
- [8], [34], [36] were read as abstracts; publisher and repository hosts were refused by the network. [34]'s specific statement (C-04) was not judged.
- Other references were checked at most by record; references [1]-[7], [10]-[15] and others listed as background were not read.
- [22] was not read. The absorption comparison (C-05) is the reviewer's estimate and ignores film-substrate interference.
- The internal-field bound ignores film and substrate interference. The phonon-mediated route is a hypothesis, not a demonstration; its absence of a test is the finding.
