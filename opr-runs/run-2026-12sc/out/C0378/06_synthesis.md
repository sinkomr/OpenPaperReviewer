# Review of "Determination of the properties of a superconducting single crystal FeSe using an EPR spectroscopy"

| | |
|---|---|
| Paper | arXiv:2608.06602v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium. Claude Haiku 5.5 (claude-haiku-5-5) fetched web pages, effort: none exposed |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports X-band EPR-spectrometer measurements on one FeSe crystal and says that low-field non-resonant signals give Tc, the transition width and the lower critical field Hc1, and that two resonance lines show Fe2+. The raw observations largely stand: the crystal gives a strong field-dependent signal below about 9 K that is absent above, and two weak resonance features appear. The quantitative readings do not. The field at which the low-field signal changes sign, taken as Hc1 = 12 Oe at 6 K, rises toward Tc in the paper's own Fig. 3 (about 9 Oe at 5.6 K to 17 Oe at 7.4 K) and does not occur at all at 3.5 to 5 K, which no first critical field does. The 4 K "transition width" conflicts with the sharp magnetometry step of Fig. 1, and the Fe2+ assignment rests on g values of which the lower one is about 4.3, not 4.8, the usual mark of Fe3+.

**In plain language.** The authors put a superconducting crystal in an instrument normally used to study magnetic atoms. The instrument clearly notices when the crystal becomes superconducting. The specific numbers and the identification of the iron atoms that they draw from the signals are not supported, and in places their own plots show otherwise.

## 2. What the paper establishes

- A SQUID measurement showing a sharp superconducting transition with onset at 8.8 K (A-05).
- A non-resonant spectrometer signal that depends strongly on field below Tc (B-02) and is field independent from 9 to 25 K (B-01). This above-Tc comparison is a sound control for the low-temperature signal.
- In the low-field window, a systematic evolution with field of the signal's extrema (B-08), with extrema mostly near 6 K (B-06), and a smooth sign crossing at 5.6 to 8 K (B-05).
- Two resonance features, near 1575 and 3355 Oe, visible up to 25 K (F-01, in corrected form).
- The crystal's field range is far below Hc2 (E-02). A vortex-related origin of the broad high-field signal is plausible but untested (E-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The sign change is not the first critical field (D-01, D-04, D-05, D-02, D-03, B-05, B-04)

Measured from Fig. 3 (±0.5 Oe), the signal crosses the above-Tc level at 8.9 Oe (5.6 K), 10.9 Oe (6.2 K), 14.9 Oe (7 K) and 16.7 Oe (7.4 K). At 3.5, 4.3 and 5 K it is positive from zero field and never crosses. Hc1 of FeSe falls with rising temperature, from about 25 Oe near 2 K to about 12 Oe near 8.75 K in the paper's own reference [11] (C-001, read as its preprint). So the statement that the 12 Oe crossing at 6 K equals the first critical field is contradicted, and with it the proposed method (abstract, conclusion 2). The statement in p. 5 that signals are negative from 0 to 12 Oe and positive above 14 Oe holds only near 6 K.

![Fig. 3 of the paper with the sign crossings marked](figures/fig3_crossings.png)

*The crossing moves to higher field as temperature rises, and the 3.5, 4.3 and 5 K curves never cross. From Fig. 3 of Bondarenko et al., arXiv:2608.06602v1; cropped, with circles and a text line added by this review.*

The change is also not sharp: it spreads over 10 to 20 Oe, comparable with the 20 Oe modulation amplitude, which is too large to fix the position of a feature near 12 Oe reliably. No remanent-field check, negative-field sweep, sweep history or orientation is given. A field offset or remanent field is an ordinary explanation for a zero crossing displaced from zero, since the non-resonant derivative signal is centred on true zero field; this is a hypothesis, not shown here, and a constant offset alone would not explain the change with temperature. Phase reversals of low-field microwave absorption, relative to EPR and with temperature, were reported before (C-002); the paper does not separate its observation from these, so that it is "previously unknown" is not shown.

The conversion to Hc1 ≈ 27 Oe uses a formula that could not be checked, since only the abstract of the cited source was read and it does not mention it (C-006); a published fit for pin-free strips and disks (C-005) would give about 36 to 46 Oe from the same input. The agreement offered as confirmation does not state temperatures: in the source's trapped-moment data 25 Oe is the value near 2 K, and at 6 K its two methods give about 21 and 24 Oe. Rough agreement cannot confirm an input that is not established.

*What would resolve it:* bipolar sweeps with about 1 Oe modulation, a field marker and zero-field cooling, over a fine temperature series, compared with M(H) on the same crystal.

#### I-2: The transition width is not 4 K (C-03)

The 4 K is the temperature span over which the EPR signal is non-zero, ending at the lowest temperature measured. Fig. 1, on the same crystal, shows a step about 0.4 to 0.8 K wide with onset at 8.8 K. The amplitude of a field-derivative signal inside the superconducting state is not the width of the transition. *Resolve:* state a width criterion that gives the same answer in both measurements.

#### I-3: The resonances do not show Fe2+ (F-03, F-04, F-02, F-01)

The lower feature is at about 1575 Oe in Figs. 2 and 6, not 1400 Oe, so g ≈ 4.3 rather than 4.8 (h ν/μB = 6721 G at 9.407 GHz; 6721/1575 = 4.27; 6721/3355 = 2.00). A line at g = 4.3 is characteristic of high-spin Fe3+ in a rhombic site (C-003), the opposite of the paper's exclusion of Fe3+. High-spin Fe2+ is usually hard or impossible to see at X-band (C-004, unverified; the finding does not depend on it). No empty-cavity, holder or angle-dependence data place either line in FeSe. These data therefore do not identify the iron valence; they do not prove the lines are Fe3+ either. *Resolve:* background runs, angular and temperature dependence, and line fits.

### 3.2 Major

#### I-4: Temperature derivatives of resistance are not measured (C-01, C-05, C-06, C-07)

The signal is a field derivative of microwave loss, as the paper says, but is then read as dR/dT. No resistance of this crystal was measured. Fig. 5 shows curves for "a certain superconductor" and their derivatives, one flipped in sign; the zero-field data are positive below about 5.1 K while the model curve never is, so it does not "completely correspond". Zero resistance at 4.0 K and an inflection at 6 K are not established.

#### I-5: The quoted transition range is wrong (C-02)

Reference [11] reports Tc = 9.4 K and does not place the transition at 4 to 8 K; Fig. 1 of this paper puts it near 8.4 to 8.8 K.

#### I-6: Tc is located only coarsely (C-04)

The EPR signal is still non-zero at 8 K and vanishes at the next point, 9 K. It detects superconductivity setting in between these, consistent with the 8.8 K onset, but "about 8 K" is low and the grid cannot give better than about 1 K.

#### I-7: The high-field signal's origin is plausible but untested (E-01)

Its disappearance above 9 K ties it to superconductivity. Vortex dissipation is not separated from weak links, cavity detuning by a screening sample or vibration; no hysteresis, orientation or modulation dependence is shown.

## 4. Minor and cosmetic points

- A-01: the cited works do not show an accurate determination of ion charge states; [5] uses a DPPH probe to study vortices.
- A-04: p. 2 says the signal is proportional to absorption; p. 5 correctly says to its field derivative.
- B-03: broad 2 kOe minima are seen at 3.5 to about 6 K, not to 25 K.
- B-07: zero-field signals turn positive below about 5.1 K, not 4.0 K.
- B-09: 8 K is called non-superconducting although Fig. 1 gives Tc = 8.8 K.
- B-10: conclusion 1 says signals vary up to 25 K; they vary below about 9 K.
- B-06, C-08, C-09: extrema are not all at 6 K; the broadening mechanism omits vortex motion; the resonator Q is discussed but not reported.
- F-05: iron has g ≈ 2.1, not 4. F-06: no result on the Fe-Se bond is stated.
- Eq. (2) includes μ0, which does not belong with H in oersted, and calls it a susceptibility.
- Reference [10] is not cited in the text. Fig. 6 shows a 7.5 K curve where Figs. 2 to 4 list 7.4 K.
- "Referenses" and "trasition" are typos.

## 6. References

[11] was read as a preprint: it does not support the 4 to 8 K range, and its 25 Oe is, in its trapped-moment data, a value near 2 K. [5], read as a preprint, does not support the charge-state sentence. [3] (abstract) is tentative; [4] (record only), [6] and [1] could not be read. [12]: only the abstract was read, which describes a critical-state analysis and does not mention Eq. (1). A reader would expect the low-field microwave absorption literature (for example arXiv:cond-mat/0103369) to be discussed.

## 7. Methods

Sound: magnetometry characterisation of the same crystal; above-Tc spectra as a control for the low-temperature signal; stated spectrometer frequency, power and modulation. Gaps: 20 Oe modulation for structure within 30 Oe; no field calibration, sweep history or orientation; no cavity or holder background; model curves in place of transport; resonance fields quoted loosely; one crystal, no uncertainties, no data statement, and no statement on smoothing although Fig. 3 is very smooth.

## 8. What would settle the open questions

The first two form the smallest set that addresses the Critical findings.

1. Low-field sweeps through zero in both directions after zero-field cooling, with about 1 Oe modulation and a field marker, every 0.2 K; compare with M(H) on the same crystal (I-1, I-2).
2. Spectra of the empty cavity with the quartz rods, and angle and temperature dependence of the resonance lines, with line fits (I-3).
3. Four-probe R(T,H) on the same crystal (I-4, I-5).
4. Hysteresis and modulation-amplitude dependence of the high-field signal (I-7).
5. Deposit of the raw spectra with processing steps.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: field independent above 8 K | established |
| C-03: transition width about 4 K | contradicted |
| C-04: Tc from the EPR signal | established in part |
| D-01: 12 Oe sign change is Hc1 | contradicted |
| D-04: previously unknown sharp 180-degree change in the mixed state | contradicted |
| D-05: non-resonant signals determine Hc1 | not established |
| E-01: high-field signal reflects the mixed state | established in part |
| F-01: resonances at 1400 and 3400 Oe | established in part |
| F-02: g = 4.8 and 2.0 | established in part |
| F-03: resonances show Fe2+ | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | EPR and ion charge states in cuprates | 1 | Unsupported | Minor | Medium |
| A-02 | Hc1(T) from EPR in cuprates | 2 | Cannot Evaluate | Minor | Low |
| A-03 | no prior detailed EPR study of FeSe | 1 | Supported |  | Low |
| A-04 | the signal is proportional to absorption | 1 | Contradicted | Minor | High |
| A-05 | SQUID onset temperature | 1 | Supported |  | High |
| B-01 | field independent above 8 K | 1 | Supported |  | High |
| B-02 | nonlinear field dependence below Tc | 1 | Supported |  | High |
| B-03 | wide minima from 3.5 to 25 K | 1 | Contradicted | Minor | High |
| B-04 | negative up to 12 Oe, positive from 14 Oe | 2 | Contradicted | Major | High |
| B-05 | sign change described as a 180-degree phase change | 1 | Partially Supported | Major | High |
| B-06 | extrema near 6 K | 1 | Partially Supported | Minor | High |
| B-07 | negative signals vanish below 4.0 K | 1 | Contradicted | Minor | High |
| B-08 | field reduces negative and raises positive extrema | 1 | Supported |  | High |
| B-09 | 8 K is the non-superconducting state | 1 | Contradicted | Minor | High |
| B-10 | signals vary across the whole field and temperature range | 1 | Partially Supported | Minor | High |
| C-01 | Fig. 4 is the temperature derivative of the resistive transition | 2 | Unsupported | Major | High |
| C-02 | FeSe resistive transition lies at 4 to 8 K | 1 | Contradicted | Major | High |
| C-03 | transition width of 4 K | 2 | Contradicted | Critical | High |
| C-04 | Tc about 8 K from the EPR signal | 2 | Partially Supported | Major | High |
| C-05 | zero resistance at 4.0 K and inflection at 6 K | 2 | Unsupported | Major | High |
| C-06 | model completely corresponds to the zero-field data | 2 | Contradicted | Major | High |
| C-07 | derivative 4 confirmed by the 29.3 Oe data | 2 | Unsupported | Major | High |
| C-08 | field broadening from supercurrent carried by pairs | 2 | Unsupported | Minor | Medium |
| C-09 | superconductor raises the resonator Q | 1 | Partially Supported | Minor | Medium |
| D-01 | the 12 Oe sign change is the first critical field | 3 | Contradicted | Critical | High |
| D-02 | Hc1 of about 27 Oe | 2 | Unsupported | Major | High |
| D-03 | closeness to 25 Oe confirms the interpretation | 2 | Unsupported | Major | High |
| D-04 | previously unknown sharp 180-degree phase change on entering the mixed state | 3 | Contradicted | Critical | High |
| D-05 | non-resonant signals determine Hc1 | 3 | Unsupported | Critical | High |
| E-01 | nonlinear signal up to 6000 Oe corresponds to the mixed state | 2 | Partially Supported | Major | Medium |
| E-02 | Hc2 of about 170 kOe | 1 | Supported |  | High |
| F-01 | resonances at 1400 and 3400 Oe | 1 | Partially Supported | Major | High |
| F-02 | g values of 4.8 and 2.0 | 2 | Partially Supported | Major | High |
| F-03 | the resonances show Fe2+ in FeSe | 2 | Unsupported | Critical | High |
| F-04 | Fe3+ excluded because such g values are not typical | 2 | Contradicted | Major | High |
| F-05 | g of pure iron is 4 | 1 | Contradicted | Minor | High |
| F-06 | new information on the Fe-Se bond | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Abdel-Hafiez et al. 2013 (preprint read) | full_text | confirmed |
| C-002 | Joshi et al., cond-mat/0103369 | full_text | confirmed |
| C-003 | Horner et al., arXiv:1412.3293 | full_text | confirmed |
| C-004 | Misra et al. 2010 | abstract | unverified |
| C-005 | Brandt, cond-mat/0003417 | full_text | confirmed |
| C-006 | Zeldov et al., PRB 49, 9802 | abstract | confirmed |
| C-007 | Talanov et al. (preprint read) | full_text | confirmed |
| C-008 | Lyfar' et al. 1987 | abstract | confirmed |
| C-009 | Khasanov et al. 1993 | metadata | unverified |
| C-010 | Sputtered Fe films, cond-mat/0602094 | full_text | confirmed |
| C-011 | Kasahara et al., arXiv:1411.1232 | full_text | confirmed |
| C-012 | Altshuler and Kozyrev 1961 | none | unverified |
| C-013 | Aliev et al. 1989 | none | unverified |
| C-014 | Zeldov et al., PRL 73, 1428 | abstract | confirmed |

## Appendix C: Limits of this review

- [1], [4] and [6] were not read; A-02 cannot be evaluated.
- Misra et al. (C-004) could not be reopened at verification (captcha); only its abstract was read then, so the remark on Fe2+ visibility at X-band is unverified.
- [11] and [5] were read as arXiv preprints; C-02, D-01 and D-03 rest on the preprint of [11].
- The text of [12] beyond its abstract was not read.
- No numerical data were available; fields and crossings were read from figure images.
- The Fe3+ benchmark (C-003) is from an iron enzyme, not an iron chalcogenide; it shows what g = 4.3 usually means, not what is in this cavity.
- The search for prior FeSe EPR work was limited.
