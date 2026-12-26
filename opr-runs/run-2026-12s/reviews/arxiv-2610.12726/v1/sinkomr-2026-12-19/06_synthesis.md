# Review of "Homogeneous to multi-scale inhomogeneous complex magnetism in Ba3LnRu2O9 (Ln = Gd, Ho), Revealed by µSR and Machine-Learned Muon-Site Calculations"

| | |
|---|---|
| Paper | arXiv:2610.12726, version v1 (8 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-19) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0–6); Sonnet 5.5 (claude-sonnet-5-5) as a separate sub-agent for phase 7, effort: none exposed (no value visible to that agent) |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports zero-field (ZF) and longitudinal-field (LF) muon spin relaxation on Ba3HoRu2O9 and ZF µSR on Ba3GdRu2O9, with calculated muon sites, and concludes that the Ho compound has a "multi-scale inhomogeneous" ground state, the Gd compound a "homogeneous" one, and that the rare-earth ion tunes between them through 4d–4f competition. What holds: the Ho ZF asymmetry drops by about 78 % and its rates peak near 10 K, matching the neutron TN2; the 2–5 K relaxation under 2–3 kG is below what any static field distribution would leave, so fluctuations persist deep in the ordered phase; the Gd compound orders near 14.5 K. What does not: the Redfield result (local fields of 1.1–1.5 kG) is inconsistent with the paper's own equation and plot (about 60 G follows from the plotted fit); the inference of broad field distributions and spatial inhomogeneity from two relaxation components and a missing oscillation is not tested against two muon sites or fit degeneracy; the Gd "homogeneous" label rests on a misread 1:2 amplitude rule while the ≈ 70 % of the Gd signal lost below TN (the 2/3 of a static powder) hides the field scale; the muon-site "confirmation" is an unvalidated output of the authors' own code, compared with a range rather than a value. The single most important reason is that the quantitative µSR evidence offered for inhomogeneity, Table I, does not follow from Eq. (4) and Fig. 7.

**In plain language.** The authors measured how quickly muons lose their spin direction inside two related magnetic oxides. In the holmium compound, the muons keep relaxing even in strong applied fields at low temperature, which suggests that part of the magnetism is not frozen; that observation is credible. But the numbers they derive to show strong local fields do not match their own formula and graph, and the claim that the holmium sample is a patchwork of magnetic regions, while the gadolinium sample is uniform, is not shown by comparing only two samples on different instruments. The computer calculation of where muons sit is not checked against any independent result.

## 2. What the paper establishes

- A-03, B-01, B-03, B-09, D-01, D-05, C-01, C-02, C-07: the fits describe the data, the Ho ZF asymmetry loses about three quarters of its high-temperature value and the ZF rates peak at 10–11 K, consistent with the neutron TN2 ≈ 10 K of C-001; Gd shows a step in its asymmetries and a peak in λ and σ at ≈ 15 K; the Ho relaxation at 2–60 K is still present at 3000 G (5 K and 2000 G at 2 K); and at 2–5 K the late-time LF polarization (≈ 0.06 at 5 K and 3000 G) is below the 1/3 that any static field distribution leaves in a powder, so fluctuations survive deep in the ordered phase (C-02, checked in Phase 7).
- Narrow forms of other claims that stand: the ZF relaxation rises gradually below about 60 K (B-08); the Gd compound shows static order below ≈ 14.5 K with ≈ 70 % of its sample signal lost, about the 2/3 of a static powder (D-02); the calculated Gd fields of 3–5 kG are compatible with that loss (E-05); K1 and K2 phase coexistence below TN2 is established independently by neutron diffraction (C-001), which the µSR can only be compatible with (E-07, F-01).
- Methods done well: LF scans at several temperatures with a second 2000 G temperature scan (a design that can separate static from dynamic relaxation), figure panels that show independent spectra, and the use of the same fit model for ZF and LF of the Ho sample.

## 3. Main problems

### 3.1 Critical

#### I-1: Redfield fit: Table I fields do not follow from Eq. (4) and Fig. 7 (C-05, C-06)

Eq. (4) gives a zero-field rate λ(0) = 2γμ²Hloc²τc. With γμ = 2π × 135.53 MHz/T and Table I values at 5 K (Hloc = 1488.2 G, τc = 0.0215 µs), λ(0) = 690 µs⁻¹, against ≈ 0.62 µs⁻¹ plotted (Fig. 7a): a factor of ≈ 1100; at 50 K the factor is ≈ 180; without the 2π the 5 K value is still 28 times too large. The plotted curves (plateau, λ(1000 G) ≈ 0.25, λ(3000 G) ≈ 0.06) give τc ≈ 0.014 µs and Hloc ≈ 58 G (46–69 G within reading uncertainty) at 5 K, and Hloc ≈ 66 G at 50 K; the correlation times agree with Table I within about 1.5, the fields do not. The Table I values also violate the model's own condition γμHlocτc ≪ 1 (2.7 at 5 K; 0.07 from the plotted fit). The abstract's "strong local magnetic fields" and the agreement with the calculated dipolar fields (I-5) rest on these values. Separately, a single τc is fitted to λ2 alone, so "distributed spin fluctuation timescales" (C-06) is not demonstrated. What would resolve it: the fit values with uncertainties, and a curve computed from them.

### 3.2 Major

#### I-2: Two relaxation components and a missing oscillation do not show broad field distributions or spatial inhomogeneity (B-04, B-05, E-03, F-01)

Two exponentials are fitted at all temperatures to 100 K, where Ho and Ru are paramagnetic (A1 ≈ 11–13.5 %, A2 ≈ 8–10 %, λ1 ≈ 0.5, λ2 ≈ 0.2 µs⁻¹), and their amplitudes swap between 20 and 45 K with a fixed sum of ≈ 21 % and single-point jumps outside the error bars (Fig. 3a). The paper's own calculation assigns two muon sites (24l and 12j), and on p. 9 it says "the crystal geometry dictates the presence of the two relaxation channels". The A1/A2 ratio, offered as proof of phase coexistence (E-03), varies from 0.3 to 3.1 and is 1.1–1.7 above 50 K, not 2:1, where no coexistence of magnetic phases is claimed. The missing oscillation (B-04) is expected at a pulsed source for the paper's own fields of 10–23 MHz (C-004: the pulse width sets an upper limit to measurable frequencies; C-013: ≈ 80 ns FWHM and a limit of ≈ 6 MHz at ISIS). The headline "multi-scale inhomogeneous magnetic state" with "broad local-field distributions" (F-01) therefore stands only as persistent LF relaxation plus a non-single-exponential ZF signal; the field distribution was not measured. Resolving it needs a one- vs two-component comparison with χ², characterisation of the sample, and ZF at a continuous source.

#### I-3: The 46 K energy scale is not identified by the µSR data (B-08)

The 10 K scale is clear. For 46 K the ZF data show a gradual upturn of both rates below ≈ 60 K and one-point bumps at 46 K (λ1 0.86 vs 0.60 at its neighbours); finite relaxation continues, flat, to 100 K (Fig. 3b). The value and its Ru–Ho assignment come from the neutron paper (C-001), which gives TN1 ≈ 50 K. What stands: a gradual rise compatible with TN1. Resolving it needs finer temperature steps through 40–60 K with an onset criterion.

#### I-4: The Gd "homogeneous" conclusion (D-02, D-03, D-04)

A1 + A2 falls from ≈ 16.9 % at 50 K to ≈ 5.1 % at ≤ 12 K (Fig. 3c), so the 1:2 ratio of the two fitted components is not the 1/3 : 2/3 split of a static powder, which would leave the sum unchanged; the "perfect match" (D-03) is a coincidence of a split of the 30 % that remains (that 30 % is itself the 1/3 tail of a static powder, which supports static order at all muon sites but not a narrow field distribution). The Gaussian rate σ = 0.11–0.26 µs⁻¹ is a field width of 1.2–3.1 G (σ/γμ), the scale of nuclear fields and already present at 50 K, so it describes the surviving tail and not the electronic field scale; the paper's calculated Gd fields (3248 and 5095 G) are compatible with the lost 70 % but are not tested by it (E-05, Minor). The contrast with Ho is between different instruments, backgrounds and models (D-04). What stands: static order below 14.5 K. What would resolve it: the lost fraction measured (continuous-source ZF) and the same protocol on both compounds.

#### I-5: Muon-site and dipolar-field "confirmation" is unvalidated and partly circular (E-01, E-04, E-07)

The sites are the output of the authors' own code. Its method paper (C-002) lists these two compounds as benchmarks and cites this paper as the experimental reference; it states the method is not meant for cases needing contact hyperfine terms; and a general caution on potential-based sites is in C-003. "Excellent quantitative agreement" is a range of four calculated fields (777–1678 G) with two values, which is not a discriminating test, and the value itself is I-1. The Ho moments entering the dipolar sums are the 8.1 K values of Table 1 in the Supplemental Material of the cited neutron work (C-001), not the saturation moments the text calls them (E-02, Minor, Section 4). Resolving it: an independent DFT+µ site and a comparison with a measured quantity.

#### I-6: Tuning by rare earth, anisotropy and a 4d–4f mechanism are stated beyond two compounds (F-02, F-03, F-04)

One sample each of two members of a series, on different spectrometers, with LF data on Ho only, cannot establish a tuning factor, a role of single-ion anisotropy, or a 4d–4f mechanism. The discussion (p. 10) itself says the state "is not just a basic result of Ho being anisotropic", while the conclusion attributes it to Ho anisotropy. What stands: the two spectra differ. What would resolve it: the same protocol on further Ln, including a non-4f reference.

## 4. Minor and cosmetic points

- A-02: the abstract's TN1 = 46 K has no stated source; the cited neutron work gives ≈ 50 K (C-001).
- A-04: Abg is called temperature-independent, but is 0.907 %, 1.5 % and ≈ 2.4 % for the Ho sample in different fits, and 11 % for the Gd sample.
- B-02: the ZF drop is ≈ 78 %, not "nearly a 2/3 drop"; B-06: the 10 K maxima are real, "critical slowing down" is one reading; B-07: relaxation persists to 100 K, not only to 46 K.
- C-03: the text says A2 decreases with LF at 5 and 10 K; Fig. 6a,b shows it flat or rising. C-04, C-08: amplitude exchange between components is read physically without testing for fit covariance.
- E-02: the dipolar-sum moments are the 8.1 K values of Table 1 in the Supplemental Material of [18] (C-001), not "saturation" moments, and the temperature is not stated; the main text of [18] says ~10.1 µB for Ho. E-05: the calculated Gd fields (3–5 kG) are compatible with the ≈ 70 % ZF loss, but the fitted Gaussian width of 1–3 G is no test of them.
- E-06, F-05, F-06, F-07: novelty and significance statements are asserted; F-06 omits the structural part of Zorko et al.'s result (C-005); F-05 is an absolute negative with no search described (C-009 found nothing contradicting it).
- Figure references: the 2000 G scan (Fig. 8) is called Fig. 7a–c in the text, and the Redfield fits (Fig. 7) are called Fig. 6(a–e).
- [47], [48] are beam-time proposals listed as references with no data identifier.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given (the intake question was not asked because the run was automated).

## 6. References

- [18] (C-001, full text): supports two orderings and the K1/K2 coexistence below TN2; gives TN1 ≈ 50 K; the moments the paper used (Ho 4.952 and 4.127 µB) are the 8.1 K values of Table 1 of its Supplemental Material, which the main text of [18] (Ho ≈ 10.1 µB) does not match. Supports in part.
- [35] (C-002, full text): the method exists; its benchmark for these two compounds cites this paper; its authors state limits. Supports in part.
- [41] (C-005, abstract only): magnetostructural inhomogeneity in α-NaMnO2; the paper's wording omits the structural requirement. Supports in part.
- [36] (textbook), [21], [37], [38]: not opened; no statement of this review rests on them alone (the Redfield arithmetic uses the paper's own Eq. 4).
- Brought in by the review: Möller et al. 2013 (C-003), Blundell 1999 (C-004) and Giblin et al. 2014 (C-013, ISIS pulse width), all full text.

## 7. Methods

Sound: the LF design, with temperature and field scans and a 2000 G scan. Gaps: the fit model and missing-fraction accounting (Topic 1), no sample characterisation (Topic 2), a maximum field of about twice the internal field (Topic 3), an inconsistent Redfield table (Topic 4), an unvalidated muon-site step (Topic 5), a two-compound comparison across spectrometers (Topic 6), no uncertainties on Table I (Topic 7), no data or code availability (Topic 8). Details in `05_methods.md`.

## 8. What would settle the open questions

1. The Redfield fit values with uncertainties and the curve computed from them (settles I-1, which with I-5 carries the headline "strong local fields"). The smallest set to resolve the Critical finding is this alone.
2. A characterisation of both samples (diffraction, susceptibility) and one- vs two-component χ² for the ZF fits above 60 K (I-2).
3. ZF µSR of both compounds at a continuous source, with the lost fraction measured (I-2, I-4).
4. Gd LF measured in the same way as the Ho LF, and LF on Ho to about 1 T at 2 K to measure the static field scale (I-4).
5. An independent DFT+µ site for one compound, and the fields recomputed with the lowest-temperature moments (I-5).
6. The same protocol on more rare earths including Y or Lu (I-6).
7. Finer temperature steps through 40–60 K, with an onset criterion (I-3).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-08: a 46 K energy scale identified by µSR | established in part |
| B-09: quasi-static magnetism near 10 K | established |
| C-02: dynamic fluctuations survive deep inside the ordered phase | established |
| C-05: strong local fields (Hloc 1.1–1.5 kG) from the Redfield analysis | contradicted |
| D-02: comparatively homogeneous static AF state in Ba3GdRu2O9 | established in part |
| E-07: calculated sites explain the broad field distribution | established in part |
| F-01: multi-scale inhomogeneous magnetic state in Ba3HoRu2O9 | established in part |
| F-02: rare-earth tuning from homogeneous to inhomogeneous via 4d–4f forces | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample preparation | 1 | Supported | none | Medium |
| A-02 | Two orderings, TN1 = 46 K and TN2 = 10 K | 1 | Partially Supported | Minor | Medium |
| A-03 | Gd compound, single ordering at 14.5 K | 1 | Supported | none | Medium |
| A-04 | Background component | 1 | Partially Supported | Minor | Medium |
| B-01 | Two-exponential fit of the ZF spectra | 1 | Supported | none | Medium |
| B-02 | "nearly a 2/3 drop" near TN2 | 1 | Partially Supported | Minor | High |
| B-03 | "nearly long-range magnetic order" | 1 | Supported | none | Medium |
| B-04 | Absence of oscillations "suggests that the internal fields are broadly distributed" | 2 | Unsupported | Major | Medium |
| B-05 | Two components: "the magnetic state is heterogeneous" | 2 | Unsupported | Major | Medium |
| B-06 | λ maxima at 10 K as critical slowing down | 1 | Partially Supported | Minor | Medium |
| B-07 | Finite relaxation "up to nearly TN1 ~ 46 K" | 1 | Partially Supported | Minor | High |
| B-08 | A 46 K energy scale from µSR | 2 | Partially Supported | Major | Medium |
| B-09 | Quasi-static magnetism near 10 K | 1 | Supported | none | Medium |
| C-01 | Incomplete LF decoupling | 2 | Supported | none | Medium |
| C-02 | Dynamics survive deep in the ordered phase | 2 | Supported | none | Medium |
| C-03 | A2 "decreases correspondingly" with LF | 1 | Contradicted | Minor | High |
| C-04 | Spectral-weight redistribution as mixed static and dynamic regions | 2 | Unsupported | Minor | Medium |
| C-05 | Hloc ≈ 1.1–1.5 kG from the Redfield fit | 2 | Contradicted | Critical | High |
| C-06 | Distributed fluctuation timescales | 2 | Unsupported | Major | Medium |
| C-07 | Incomplete recovery under 2000 G at 2 K | 2 | Supported | none | Medium |
| C-08 | Amplitude changes as fractions, "rather than as a loss of muon polarization" | 1 | Partially Supported | Minor | Medium |
| D-01 | Exponential plus Gaussian fit | 1 | Supported | none | Medium |
| D-02 | Gaussian dominance as a homogeneous static AF state | 2 | Partially Supported | Major | Medium |
| D-03 | The A1:A2 ≈ 1:2 ratio as a "perfect match" | 2 | Unsupported | Major | High |
| D-04 | Gaussian in Gd vs exponential in Ho | 2 | Unsupported | Major | Medium |
| D-05 | Peak in the Gd exponential rate at 14.5 K | 1 | Supported | none | Medium |
| E-01 | Two predicted muon sites in Ba3HoRu2O9 | 2 | Unsupported | Major | Medium |
| E-02 | Input moments of the dipolar sums | 1 | Partially Supported | Minor | Medium |
| E-03 | A1/A2 not locked at 2:1 "confirms that the signals in the Ho compound are driven by genuine magnetic phase coexistence" | 2 | Unsupported | Major | Medium |
| E-04 | "Excellent quantitative agreement" between calculated and Redfield fields | 2 | Unsupported | Major | Medium |
| E-05 | Gd fields "align perfectly" with the Gaussian relaxation | 2 | Partially Supported | Minor | Medium |
| E-06 | Novelty of ML muon-site modelling | 1 | Unsupported | Minor | Medium |
| E-07 | The measured distribution as a consequence of K1 and K2 domains | 2 | Partially Supported | Major | Medium |
| F-01 | A multi-scale inhomogeneous magnetic state in Ba3HoRu2O9 | 2 | Partially Supported | Major | Medium |
| F-02 | Rare-earth ion as a tuning factor from homogeneous to inhomogeneous | 3 | Partially Supported | Major | Medium |
| F-03 | Ho anisotropy stabilises distributed dynamics, Gd isotropy favours order | 2 | Unsupported | Major | Medium |
| F-04 | 4d–4f interaction "is responsible" | 2 | Unsupported | Major | Medium |
| F-05 | "Not reported in any d-f coupled magnetic systems" | 2 | Unsupported | Minor | Low |
| F-06 | Zorko et al. on α-NaMnO2 | 1 | Partially Supported | Minor | Medium |
| F-07 | "Atomic-level view" and relevance to spintronic and quantum applications | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Basu et al., PRB 102, 020409 (2020) (paper's ref. [18]) | full_text | confirmed |
| C-002 | Pandey et al., arXiv:2609.17063 (MEOWN) (ref. [35]) | full_text | confirmed |
| C-003 | Möller et al., Phys. Scr. 88, 068510 (2013), arXiv:1307.0651 | full_text | confirmed |
| C-004 | Blundell, Contemp. Phys. 40, 175 (1999), arXiv:cond-mat/0207699 | full_text | confirmed |
| C-005 | Zorko et al., Nat. Commun. 5, 3222 (2014) (ref. [41]) | abstract | confirmed |
| C-006 | Slichter, Principles of Magnetic Resonance (ref. [36]) | none | unverified |
| C-007 | Hayano et al., PRB 20, 850 (1979) | metadata | unverified |
| C-008 | Doi and Hinatsu, J. Mater. Chem. 12, 1792 (2002) (ref. [21]) | metadata | unverified |
| C-009 | Lewtas et al., PRB 81, 014402 (2010) (ref. [42]) | abstract | confirmed |
| C-010 | Jeevan et al., PRB 84, 184405 (2011) (ref. [37]) | metadata | unverified |
| C-011 | Gill et al., PRB 106, 224410 (2022) (ref. [38]) | metadata | unverified |
| C-012 | Hillier et al., Nat. Rev. Methods Primers 2, 4 (2022) (ref. [28]) | abstract | confirmed |
| C-013 | Giblin et al., Nucl. Instrum. Methods A 751, 70 (2014), arXiv:1404.4542 | full_text | confirmed |
| C-014 | Kushwaha et al., PRB 109, 224418 (2024) (ref. [20]) | none | unverified |
| C-015 | Kumar et al., arXiv:2512.24758 (ref. [22]) | metadata | unverified |

## Appendix C: Limits of this review

- The Supplemental Material appended to the arXiv file of [18] was read in Phase 7 (E-02); the difference between its Table 1 and the main text of [18] for the Ho moment is not explained in the file.
- References [20], [21], [22], [36]–[40], [43]–[46] were not opened; the Redfield validity condition and the textbook form of Eq. (4) are recalled, not verified, though the Critical finding I-1 uses only the paper's own Eq. (4), Table I and Fig. 7 and the muon gyromagnetic ratio.
- Values read off plots (Fig. 3, 6, 7, 8) carry reading uncertainties of ≈ 0.02–0.05 µs⁻¹ for rates and ≈ 0.3–0.7 % for amplitudes; Fig. 8 values were read at 110 dpi and carry larger uncertainty; no raw data were available to refit.
- The static-powder recovery numbers in the C-02 block are calculations for a single field magnitude; a distribution of fields changes them, but not the lower limit of 1/3, which the C-02 verdict uses. That verdict reads the late-time level off Fig. 5a (≈ 0.06 of ≈ 22 %), with a reading uncertainty of about ±0.03.
- MEOWN was not run; its code is not public. The muon-site results were judged only by their documentation.
- The ISIS pulse width and frequency limit were looked up in Phase 7 (C-013); the B-04 verdict rests on C-004, C-013 and the paper's own acknowledgement.
- Phase 7 was done by a separate sub-agent; see `07_verification.md`.
