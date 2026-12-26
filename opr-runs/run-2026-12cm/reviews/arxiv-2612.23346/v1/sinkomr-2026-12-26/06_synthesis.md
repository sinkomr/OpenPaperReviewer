# Review of "Mitigating the propagation of radiolytic damage via perdeuteration"

| | |
|---|---|
| Paper | arXiv:2612.23346v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares radiation damage in crystalline p-terphenyl and p-terphenyl-d14 by 4D-STEM diffraction and crater imaging, vibrational EELS and X-ray diffraction, and attributes the slower damage of the deuterated compound to downstream radiation chemistry. The central observation holds for the specimens shown: diffraction fades more slowly in the deuterated material with both electrons and X-rays, and its impact crater grows more slowly. Equal scattering cross-sections then support an origin after the primary event, though no measurement says which later step, and one compound is a proof of principle. The numbers are less secure than stated. The electron-diffraction factor (2.6 ± 0.02) includes a lag seen only in the protiated crystal, and the EELS result rests on one area of each compound. The most important gap is that no number of independent crystals or areas is given for any ratio.

**In plain language.** Swapping hydrogen for heavier deuterium made this crystal last longer under electron and X-ray beams. How much longer is less certain than the paper's precise numbers suggest. Only one compound was tested.

## 2. What the paper establishes

- **Slower damage in the deuterated specimens** (B-02, B-04, D-03): visible in raw diffraction patterns and images, with agreement in direction between two facilities and two sample preparations.
- **Origin after the primary event** (A-01, A-02, E-01, E-03): isotopic substitution leaves scattering cross-sections unchanged; Table IV reproduces at 12–14 ppb. Which chemical step matters is left as a proposal, as the paper says.
- **A proof of principle for isotopic substitution** (F-02), with the paper's own caveat that efficacy will vary between molecules.
- **Measured quantities that stand as descriptions** (B-01, B-06, B-07, C-01, C-03, D-01, D-04, D-05): fluence and dose are internally consistent; the C–H and C–D stretches are resolved near the FTIR energies; the fitted C–D signal decays more slowly than C–H.
- **Literature framing** (A-04, A-05): earlier H/D comparisons show effects of the stated size; the 2.4× for coronene-d12 is given in a corrigendum to that work [C-010].

Methods done well: the isotopologue comparison removes cross-section differences by design; the X-ray doses reuse one angular wedge; raw EEL spectra are shown next to the fits; the X-ray experiment is a useful test with a different primary interaction.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The electron-diffraction factor and its uncertainty (B-03)

The paper defines critical fluence as the point where intensity reaches 1/e of its original value (p. 2, Table II). By that definition the fitted curves give about 2.6 and the deuterated data points about 2.9 (crossing near 265 rather than 240 e⁻/Å²), so ±0.02 is not supported. The protiated intensity also holds near its starting level to about 54 e⁻/Å², where its fit begins, while the deuterated fit begins at 6 e⁻/Å². The fitted decay constants therefore differ by about 7 (about 34 and 234 e⁻/Å², read from Fig. 3e). The paper does not discuss the lag, so the factor cannot be read as a ratio of damage rates. The direction is unaffected. Resolution: several crystals, stated fit windows and an account of the lag.

#### I-2: How far the EELS result reaches (C-05)

The C–D signal outlasts C–H at fluences about a thousand times those of diffraction, but in one area of each compound, with no thickness given and a ratio of 1.7 ± 0.3. The quoted fluence is a 2 nm cell average of a 1.5 Å probe (data record [C-001]; C-04). Vibrational signal is excited at long range: it is detected with the probe 100 nm from a specimen [C-003]. The paper's own Fig. 4e limits this concern, since the signals fall to about 0.1 (C–H) and 0.2 (C–D); a constant contribution from undamaged surroundings cannot be larger, though unequal floors could shift the ratio by some tens of per cent. Resolution: several areas with measured thickness, and off-axis or uniform broad illumination.

## 4. Minor and cosmetic points

- B-05: the crater follows a power law; the H/D speed ratio runs about 1.6–2.1 over 30–200 e⁻/Å², and "nm per unit fluence" in Table II is undefined.
- C-04: state probe size, step and how fluence is averaged.
- C-06: H₂/D₂ or mass loss is not measured.
- D-02: the ±0.1 is a fit uncertainty; deuterated points depart from the exponential, with two unexplained low points near 930 MGy.
- E-02: "no difference at the epicenter" is not measured, and EELS at a similar quoted fluence reports a difference.
- E-04: the knock-on argument quotes carbon rather than hydrogen, and 9.7 keV photoelectrons can give H up to about 21 eV; the conclusion for diffraction still holds.
- F-01: the general "chemical limit" statement goes beyond one compound.
- F-03: a diffusion mechanism shared with cryo-cooling is not tested.
- A-03: 0.429/0.375 is 1.14, not 1.2.
- C-02: the dashed lines in Fig. 4c,d bracket the peaks; they are not centroids.
- Fig. 5 caption: the 612 MGy panel is the 34th sweep at 18 MGy each.

## 6. References

Saha et al. [C-002] supports the crater method and also shows that crater size depends on the reflections used. Holton [C-004] supports the photoelectron range. Burr and Scarborough [C-006] (abstract) supports the 3.0× G-value difference. Chamberlain et al. [C-005] with their corrigendum [C-010] support the 2.4× (crystal structures, 80 kV); they attribute it mainly to knock-on, unlike the present paper's explanation for its own data. Senga et al. [C-007] supports the EELS precedent; its correction changes the licence only [C-011].

## 7. Methods

No Methods section or supplement is included. Replication, purity, thickness, fit windows, crater-edge definition, EELS background and probe parameters and X-ray dose inputs are missing. The design (matched isotopologues, three probes) is sound; the gaps are in reporting and replication.

## 8. What would settle the open questions

1. Several crystals per isotopologue, stated fit windows, the protiated lag examined, spread reported (I-1).
2. EELS on several areas with measured thickness, and off-axis or broad illumination (I-2).
3. Temperature series and partial deuteration, with H₂/HD/D₂ detection (which chemical step).
4. A second, chemically different compound (generality).
5. Release of the data record, supplement and code.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: perdeuteration reduces radiolytic damage | established |
| B-04: crater expansion suppressed | established |
| C-05: protection extends beyond the diffraction dose regime | established in part |
| E-03: origin is downstream chemistry | established |
| F-02: isotopic substitution established as a strategy | established |

B-02, B-04, E-03 and F-02 are established for p-terphenyl, with medium confidence; F-02 as a proof of principle and E-03 without fixing the chemical step.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | H and D share electronic scattering | 1 | Supported | none | High |
| A-02 | Recoil differences are trivial | 1 | Supported | none | High |
| A-03 | Cross-section ratio mismatch | 1 | Partially Supported | Cosmetic | High |
| A-04 | Agreement with earlier isotope effects | 1 | Supported | none | Medium |
| A-05 | KIEs underexplored for β damage | 1 | Supported | none | Low |
| B-01 | 4D-STEM fluence and dose | 1 | Supported | none | Medium |
| B-02 | Perdeuteration reduces radiolytic damage | 2 | Supported | none | Medium |
| B-03 | Bragg critical fluence ratio 2.6 | 2 | Partially Supported | Major | Medium |
| B-04 | Craters grow more slowly in d14 | 2 | Supported | none | Medium |
| B-05 | Crater speed ratio 1.9 | 2 | Partially Supported | Minor | Medium |
| B-06 | Power-law exponents | 1 | Supported | none | Medium |
| B-07 | Dwell-point dose three orders higher | 1 | Supported | none | Medium |
| C-01 | Stretch energies match FTIR | 1 | Supported | none | Medium |
| C-02 | Dashed lines are centroids | 1 | Contradicted | Cosmetic | High |
| C-03 | Fitted C–D signal decays 1.7× more slowly | 2 | Supported | none | Medium |
| C-04 | EELS fluence compared with the crater epicentre | 2 | Partially Supported | Minor | Medium |
| C-05 | Protection extends beyond diffraction regime | 3 | Partially Supported | Major | Medium |
| C-06 | Signal loss means H and D lost | 2 | Partially Supported | Minor | Medium |
| D-01 | X-ray dose rate | 1 | Supported | none | Medium |
| D-02 | X-ray critical dose ratio 2.4 | 2 | Partially Supported | Minor | Medium |
| D-03 | X-ray Bragg fading is visibly slower | 1 | Supported | none | High |
| D-04 | Hydrogen negligible in X-ray absorption | 1 | Supported | none | High |
| D-05 | Photoelectron range | 1 | Supported | none | High |
| E-01 | Primary yield is isotope-independent | 1 | Supported | none | High |
| E-02 | No isotope difference at the epicentre | 2 | Unsupported | Minor | Medium |
| E-03 | Mechanism is downstream chemistry | 2 | Supported | none | Medium |
| E-04 | Knock-on is negligible | 2 | Partially Supported | Minor | Medium |
| F-01 | Damage is a chemical limit | 2 | Partially Supported | Minor | Medium |
| F-02 | Established as a strategy | 2 | Supported | none | Medium |
| F-03 | Acts like cryo-cooling by suppressing diffusion | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Saha et al. (doi:10.5281/zenodo.25077570) | full_text | confirmed |
| C-002 | Saha et al. (arXiv:2404.18011) | full_text | confirmed |
| C-003 | Rez et al. (doi:10.1038/ncomms10945) | full_text | confirmed |
| C-004 | Holton (doi:10.1107/S0909049509004361) | full_text | confirmed |
| C-005 | Chamberlain et al. (doi:10.1002/smll.201402081) | abstract | confirmed |
| C-006 | Burr and Scarborough (doi:10.1021/j100839a006) | abstract | confirmed |
| C-007 | Senga et al. (doi:10.1038/s41565-025-01893-5) | full_text | confirmed |
| C-008 | Egerton (doi:10.1016/j.micron.2019.01.005) | metadata | unverified |
| C-009 | Howie (doi:10.1080/13642818508240634) | abstract | confirmed |
| C-010 | Chamberlain et al. (corrigendum) (doi:10.1002/smll.201700766) | abstract | confirmed |
| C-011 | Senga et al. (correction) (doi:10.1038/s41565-025-02040-w) | full_text | confirmed |
| C-012 | Rez et al. (erratum) (doi:10.1038/ncomms11592) | full_text | confirmed |
| C-013 | Li and Egerton (doi:10.1016/j.ultramic.2004.05.010) | metadata | unverified |
| C-014 | Cosslett (doi:10.1111/j.1365-2818.1978.tb02454.x) | metadata | unverified |
| C-015 | Yörük and Naumov (doi:10.1002/smtd.202501584) | metadata | unverified |
| C-016 | Tabuse et al. (doi:10.1016/s0969-806x(01)00436-4) | metadata | unverified |
| C-017 | Rayroux and Baertschi (doi:10.1002/hlca.19600430204) | metadata | unverified |
| C-018 | Fryer and Holland (doi:10.1016/0304-3991(83)90055-4) | metadata | unverified |
| C-019 | Nia et al. (doi:10.1016/j.bpj.2026.08.008) | metadata | unverified |
| C-020 | Baudour (doi:10.1107/s0567740877007043) | metadata | unverified |
| C-021 | Henglein (doi:10.1016/0304-3991(84)90087-1) | metadata | unverified |
| C-022 | Langmore and Smith (doi:10.1016/0304-3991(92)90024-e) | metadata | unverified |
| C-023 | Hubbell and Seltzer (no identifier) | none | unverified |

## Appendix C: Limits of this review

- Figs. S1–S6 were not supplied; the Zenodo files are restricted; only the record description was read.
- Burr–Scarborough, Chamberlain, its corrigendum and Howie were read as abstracts or indexed text only.
- Sources C-008 and C-013 to C-023 were not opened (record or nothing), so Table III fluences and the paper's background citations are unverified. No verdict of Contradicted and no Major finding rests on them.
- Values from figures are read by eye from rendered panels; uncertainties are given in 00_extraction.md.
- The knock-on, delocalization and stopping-power estimates are this review's order-of-magnitude calculations with recalled constants and formulae, not verified against a source.
- Some web reading was done by a fetch sub-agent, whose own model setting the tool does not report.
