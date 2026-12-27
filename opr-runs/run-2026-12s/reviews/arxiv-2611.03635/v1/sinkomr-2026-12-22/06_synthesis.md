# Review of "Ultrafast X-ray-induced dephasing of valence electrons"

| | |
|---|---|
| Paper | arXiv:2611.03635v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the ratio R of the weak, bond-sensitive Si (222) reflection to the ordinary (220) reflection with energy-chirped X-ray pulses, and reads a fall of R over the first tens of femtoseconds as X-ray-induced dephasing of valence bonds, with a response time of 18.6 fs, from which it concludes that pulses shorter than about 50 fs are needed. The measured fall, and a fluence-ordered partial recovery later, are visible in the data. The attribution of the fall to the X-ray dose is not supported: the fall is the same over a 25-fold range of fluence, and at these doses the number of excited electrons is roughly a thousand times too small to remove the reported fraction of bond scattering. Delay is set by changing the electron-beam energy, and no scan without a preceding dose shows that this setting does not itself change R.

**In plain language.** The experiment looks for X-rays disturbing the electrons that bond silicon atoms together. The signal does change along the experiment's time axis, but turning the X-ray strength up or down 25 times does not change the early part, which is not how damage behaves. Something in the measurement itself may be producing it. Until that is checked, the advice to use much shorter X-ray pulses does not follow from this data.

## 2. What the paper establishes

- R = I222/I220 falls with the nominal delay setting, identically for six fluences up to about 25-30 fs (C-01), and at later settings higher fluence gives higher R (C-02). Both are visible without any fit.
- The (222) reflection is a sensible bond-charge probe (A-03, A-04), and recording it together with (220) from the same pulses cancels much of the shot noise (B-03, B-06). Scan directions agree (B-05), and the photon spectrum fixes the energy scale of the electron image (B-02).
- The doses are far below the damage thresholds quoted from simulation (D-03).
- The background statements on diffract-before-destroy and on fast electrons and slow cores stand (A-01, A-02).
- Methods done well: a fluence series over a factor of 25, two scan directions, 500 shots per point, beam-position monitoring, a damage-threshold cross-check, and a fit table with reduced χ² and residuals.

## 3. Main problems

### 3.1 Critical

#### I-1: The fall of R is not shown to be caused by the X-rays (D-01, D-02, E-01, D-04, E-02, E-03)

**Dose independence.** At fixed delay, 25 times more fluence gives the same R up to about 30 fs (Fig. 4B). Later differences run the other way, towards less suppression at higher dose. The model has no fluence dependence in the suppression term, so it predicts a 2.13 % drop in R even as the dose goes to zero, which the paper itself says cannot be (p. 7).

**Magnitude (reviewer calculation).** At 50 fs and the lowest fluence the paper gives 0.92 meV/atom. With 3.66 eV per electron-hole pair [C-001] that is at most 2.5×10^-4 pairs per atom, 6×10^-5 of the valence electrons. The fitted loss there is about 19 % of the (222) intensity (10 % in amplitude), some 1000 times more. Even at the highest fluence the excitations fall short by tens of times. A factor of ten in the assumed bond change per excitation would not close the gap.

**The paper's replies.** It says the model does not cover the zero-fluence limit (p. 7); saturation at about 10 % amplitude loss that 25 times more excitation does not deepen is not explained. It checks beam position, background and shot fluctuations (pp. 23-25, Figs. S4, S5), which narrow some instrumental causes but do not show R flat without dose.

**Alternative.** Delay is changed by changing the electron energy, which moves a different slice of the bunch onto the Bragg energy. Slice pointing, divergence or position, seen differently by two rocking curves of unequal width and 0.4 eV offset (Fig. S1), arrival-time spread, or background and detector response at a few counts per shot would all depend on the setting and not on attenuation. This review does not say which, if any, acts.

**Consequences.** The claim of an effect at negligible ionisation (D-02), that outer electrons are shown to be more susceptible (D-04), that pulses below 50 fs, or few- to sub-femtosecond, are required (E-01, E-02) and the concern for cuprate experiments (E-03) all rest on it. Published simulations do support reduced excitation with shorter pulses, but at 1-10 µJ/µm², 30 to several thousand times the fluences here [C-009].

**What would resolve it.** The same setting scan with a monochromatised or unchirped beam, or with the earlier part of the spectrum removed. A flat R there, with the fall reappearing when the preceding dose is restored, would reinstate the claim; a fall that persists would show it is instrumental.

### 3.2 Major

#### I-2: Time axis, intensity profile and resolution (B-01, B-04, C-03, C-05)

Fig. 3 shows the electron current rising about 30-fold between 25 and 125 fs, not 5-fold, and a curved chirp, against the linear ramp assumed in the model (B-04; p. 26). The (220) intensity measures photons per energy interval, not per unit time. The streaked trace is about 20-33 fs wide at fixed energy, and no resolution is measured or folded into the fit, against a claim of few-femtosecond resolution (B-01). Matching electron and photon spectra fix the energy scale, not the time map. The robustness to a measured fluence profile is asserted without results (C-05). So τ = 18.6 ± 2.1 fs is a parameter of one model with unquantified systematic error (C-03). Resolution needs a measured t(E), arrival-time spread and profile, and a refit.

#### I-3: The coherent-phonon identification (D-07)

The mode is the triply degenerate Γ25' optical phonon. By symmetry (reviewer derivation), an excitation that keeps the cubic symmetry exerts no linear force on it, so a lasting shift growing with fluence, as the model assumes, is not expected; an anisotropic or spatially structured excitation is needed (the beam's linear polarisation could give a brief one, which the paper does not argue). The cited hard X-ray observation used a grating pump and calls the mechanism unclear [C-006]. The fit prefers 15 THz over an instantaneous response only modestly. Azimuth or polarisation dependence following the Raman tensor would settle it.

#### I-4: Separating electronic and lattice contributions is prospective (E-05)

The two-reflection geometry is workable, but the separation demonstrated is a two-function fit whose electronic part (I-1) and lattice part (I-3) are not identified.

## 4. Minor and cosmetic points

- The agreement with optical studies does not test τ (D-05): they report about 450 as to 5 fs and beyond, for near-infrared excitation and other quantities [C-005], [C-003], [C-004]. The paper notes the excitations differ (p. 6).
- Simultaneous detection does not make jitter cancel exactly: the reflections differ in rocking width and Bragg energy, and R is a ratio of means (B-03).
- The shot-fluctuation test cannot exclude a static multiple-beam term, which would shift R0 (B-06).
- Reduced χ² = 2.27 for 221 degrees of freedom (C-04).
- (220) linearity does not independently show intact cores or a linear flux (C-06).
- The fitted 15.1 ± 1.5 THz is consistent with 15.6 THz but weakly preferred (D-08); ref. 31 supports only in part (D-09).
- Support from ref. 12 for (222) suppression could not be checked (D-06).
- Attosecond pulses as a solution rest on simulations at much higher fluence (E-04); imaging of devices is an outlook (E-06).
- The data deposit could not be opened (B-07).
- The abstract in the PDF differs from the arXiv listing (for example "a ... reflection" against "reflections", "fluences" against "pulse energies"); the listing says 8 pages and the PDF has 34. The PDF abstract has a garbled phrase, "compromising measuring their locations".
- R0 ≈ 6 % is lower than a rough estimate from the rocking-curve ratio and foil thicknesses (Methods, topic 4).

## 6. References

Refs. 8, 29 and 34 support their use. Refs. 31, 32, 33 and 44 support in part: grating geometry, optical excitation, or theory at much higher fluence. Ref. 12 could not be judged from its abstract. The other references were checked as records only, except where the access table says otherwise. Ref. 37's year differs from the record (2007 against 2006); refs. 39 and 55 carry corrections that touch no claim here.

## 7. Methods

The two-reflection self-referencing is a sound idea but lacks a no-dose scan (topic 1). The time axis, profile and resolution are the weakest calibration (topic 2). Dose estimates are consistent at order of magnitude, without stated uncertainties (topic 3). Data reduction at a few counts per shot has no robustness test (topic 4). The fit is reported with χ² and residuals but lacks systematics and alternatives (topic 5). Data could not be checked and no code statement is made (topic 6).

## 8. What would settle the open questions

1. **Smallest set for the Critical findings:** the setting scan without preceding dose, at the same counts, with I220 and I222 shown separately.
2. A dose dependence at fixed early delay over a much wider fluence range, extending upward until R changes.
3. A measured t(E), arrival-time spread and dN/dt, then a refit with instrument response.
4. An excited-state calculation of F222 at about 10^-4 excitations per electron.
5. Azimuth or polarisation dependence of the late-time recovery.
6. Background and threshold variations on shot-level data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: diffract-before-destroy assumes pulses outrun damage | established |
| A-02: cores slow, outer electrons fast | established |
| B-01: chirped pulses give few-femtosecond resolution | established in part |
| C-03: response time 18.6 ± 2.1 fs | established in part |
| D-01: valence-bond dephasing on sub-20-fs timescales | contradicted |
| D-02: present where ionisation is negligible | not established |
| E-01: pulses below 50 fs required | not established |
| E-05: path to separate electron and lattice parts | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Diffract-before-destroy assumption | 1 | Supported | none | Medium |
| A-02 | Cores move slowly, outer electrons respond fast | 1 | Supported | none | Medium |
| A-03 | Forbidden reflection probes bond electrons | 1 | Supported | none | High |
| A-04 | Bond term dominates at room temperature | 1 | Supported | none | Low |
| B-01 | Few-femtosecond time encoding | 2 | Partially Supported | Major | Medium |
| B-02 | Spectrum confirms the energy correlation | 2 | Supported | none | Medium |
| B-03 | Simultaneous detection removes jitter ambiguities | 1 | Partially Supported | Minor | Medium |
| B-04 | Intensity rises linearly, fluence as t squared | 2 | Contradicted | Major | Medium |
| B-05 | No accumulated damage | 2 | Supported | none | Medium |
| B-06 | Multiple scattering is negligible | 1 | Partially Supported | Minor | Medium |
| B-07 | Data are openly available | 1 | Cannot Evaluate | Minor | High |
| C-01 | Early suppression independent of fluence | 2 | Supported | none | High |
| C-02 | Later divergence with fluence | 2 | Supported | none | High |
| C-03 | Response time of 18.6 fs | 2 | Partially Supported | Major | Medium |
| C-04 | The model describes the data | 2 | Partially Supported | Minor | High |
| C-05 | Measured fluence profile gives the same fit | 2 | Cannot Evaluate | Major | Medium |
| C-06 | Linear (220) intensity indicates flux ramp and intact cores | 1 | Partially Supported | Minor | Medium |
| D-01 | The suppression is X-ray-induced valence-bond dephasing | 2 | Contradicted | Critical | Medium |
| D-02 | Effect present where direct ionization is negligible | 3 | Unsupported | Critical | Medium |
| D-03 | Dose is three orders below damage thresholds | 1 | Supported | none | High |
| D-04 | Outer electrons shown to be more susceptible | 2 | Unsupported | Major | Medium |
| D-05 | Agreement with optical few-femtosecond responses | 2 | Unsupported | Minor | Medium |
| D-06 | Support from Inoue et al. | 2 | Cannot Evaluate | Minor | High |
| D-07 | Restoring term is a coherent optical phonon | 2 | Unsupported | Major | Medium |
| D-08 | Fitted frequency matches the optical mode | 2 | Partially Supported | Minor | Medium |
| D-09 | Ref. 31 shows hard X-rays drive the mode | 2 | Partially Supported | Minor | High |
| E-01 | Pulses shorter than 50 fs are required | 3 | Unsupported | Critical | Medium |
| E-02 | Few- to sub-femtosecond pulses even at low fluence | 3 | Unsupported | Major | Medium |
| E-03 | Concern for cuprate charge-order experiments | 3 | Unsupported | Major | Medium |
| E-04 | Attosecond pulses offer a solution | 2 | Partially Supported | Minor | High |
| E-05 | A path to separate electron and lattice contributions | 2 | Partially Supported | Major | Medium |
| E-06 | Bond contrast and in operando imaging | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Scholze et al., J. Appl. Phys. 84, 2926 (1998), doi:10.1063/1.368398 | abstract | confirmed |
| C-002 | Medvedev, Li, Ziaja, Phys. Rev. B 91, 054113 (2015), arXiv:1504.05053 | full_text | confirmed |
| C-003 | Zimin et al., Nature 618, 276 (2023) | full_text | confirmed |
| C-004 | Wörle et al., Phys. Rev. B 104, L041201 (2021), arXiv:2101.01439 | abstract | confirmed |
| C-005 | Schultze et al., Science 346, 1348 (2014) | abstract | confirmed |
| C-006 | Ferrari et al., Commun. Phys. 8, 257 (2025) | full_text | confirmed |
| C-007 | Hase et al., arXiv:1309.3358 (preprint of Nature 426, 51) | full_text | confirmed |
| C-008 | Inoue et al., Optica 12, 530 (2025) | abstract | confirmed |
| C-009 | Lipp, Inoue, Ziaja, arXiv:2607.29351 (2026) | full_text | corrected |
| C-010 | Inoue et al., arXiv:2308.14560 (preprint of Phys. Rev. B 110, L100102) | full_text | corrected |
| C-011 | Chapman, Caleman, Timneanu, Phil. Trans. R. Soc. B 369, 20130313 (2014) (ref. 2) | metadata | unverified |
| C-012 | Chapman et al., Nature 470, 73 (2011) (ref. 3) | metadata | unverified |
| C-013 | Roberto and Batterman, Phys. Rev. B 2, 3220 (1970) (ref. 19) | metadata | unverified |
| C-014 | Hastings and Batterman, Phys. Rev. B 12, 5580 (1975) (ref. 20) | metadata | unverified |
| C-015 | Prat et al., Phys. Rev. Lett. 124, 074801 (2020) (ref. 23) | metadata | unverified |
| C-016 | Comin and Damascelli, Annu. Rev. Condens. Matter Phys. 7, 369 (2016) (ref. 21) | metadata | unverified |
| C-017 | Ghiringhelli et al., Science 337, 821 (2012) (ref. 41) | metadata | unverified |
| C-018 | Vonka et al., data deposit, doi:10.5281/zenodo.22026090 (ref. 49) | none | unverified |
| C-019 | Craievich et al., Proc. FEL2013, 236 (2013) (ref. 24) | none | unverified |
| C-020 | Sze and Ng, Physics of semiconductor devices, doi:10.1002/0470068329 (ref. 37) | metadata | unverified |
| C-021 | Aidukas et al., Nature 632, 81 (2024) (ref. 39) | metadata | unverified |
| C-022 | Juranić et al., J. Synchrotron Radiat. 25, 1238 (2018) (ref. 55) | metadata | unverified |

## Appendix C: Limits of this review

- zenodo.org, DataCite, opg.optica.org, proceedings.jacow.org and several other hosts are blocked in this session: the data deposit, ref. 12's full text and ref. 24 were not seen. Raw data were not analysed.
- Values from Figs. 3 and 4 were read from rendered pages; the time-profile and ridge-width readings carry the stated uncertainties.
- Full-text sources were read in the sections relevant to the points made, some as preprints.
- The attenuation coefficients used in two side estimates (Si absorption length, Al foils) are from memory and are not the basis of any verdict.
- Phase 7: ridge widths in Fig. 3 are colour-scale readings. No outside source was opened for the symmetry argument in D-07 beyond [C-007] and [C-006]; it is the reviewer's derivation.
- The methods cited in Phase 1 cards and the paper's refs. 2, 3, 19-23 and 41 were not opened beyond their records.
