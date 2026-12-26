# Review of "Nanocavity-enabled anti-Stokes initialisation of trions in quantum dots"

| | |
|---|---|
| Paper | arXiv:2612.17341v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The supplementary material was not available, so every claim whose evidence sits only there is marked Cannot Evaluate.

## 1. Summary

The paper reports emission at the quantum-dot line (about 640 nm) from CdSe/CdS dots in gold nanoparticle-on-mirror cavities pumped at 750–800 nm, 0.36–0.40 eV below the exciton, with a near-linear power dependence. That observation stands. The proposed explanation does not yet: nothing measured identifies a trion or shows one being initialised, which the title asserts, and the paper's own text says its spectra and lifetimes do not determine the charge sign (E-06). The observations offered for a surface-state pathway are compatible with it but also with other routes, the excitation resonance that singles it out is visible but has wide, undefined error bars, and the measurement behind the lifetime argument is not described for 780 nm excitation.

**In plain language.** Tiny semiconductor crystals squeezed between gold surfaces give off red light when lit with lower-energy, near-infrared light. The experiments show that this happens. They do not show which electronic state inside the crystal makes it happen, or that a particular charged state is being prepared.

## 2. What the paper establishes

- Sub-gap excitation of emission at the dot's line, up to about 0.4 eV below the exciton, from single nanocavities (B-01, B-02), a larger shift than the previous maxima read here (B-03).
- A route to probe sub-gap pathways, with access to charged states left as something to explore (G-01).
- A near-linear power dependence over about three decades, from ten nanocavities, which excludes unsaturated two-photon absorption (C-01, C-02).
- A small red shift from the above-gap emission (B-07), a cavity resonance near 650 nm from 176 dark-field spectra (A-02), and fluctuations that grow with power (D-02).
- An exponential excitation background with an energy scale near 17–19 meV (C-04), far outside band-edge fine structure (C-05).
- Scattering signatures of exciton–plasmon coupling (F-01) and asPL that follows changes of the junction (F-04).

Done well: constant-intensity wavelength scans with spectra shown, maximum-likelihood dwell-time fits on unbinned data, and an explicit statement that lifetimes and spectra do not fix the charge sign.

## 3. Main problems

### 3.1 Critical

#### I-1: No measurement identifies a trion or its initialisation (E-06)

The title states anti-Stokes initialisation of trions. No charge-state, spin or photon-correlation measurement is shown; page 6 says the available spectra and lifetimes "do not uniquely distinguish these configurations or determine the charge sign", and page 8 asks for direct tests. Each listed sign of a trion (red shift, fluctuations, a shorter fast decay, a cooling dependence) has other explanations. Resolving it needs charge-controlled or magneto-optical spectroscopy of the emitting state.

### 3.2 Major

#### I-2: The excitation resonance is weakly established (C-03)

In Fig. 2c a coherent run of points rises above the exponential background near 783 nm (up to roughly 4–7 times, read from the figure), and the single nanocavity of Fig. 2b shows a recovery there too. But the error bars are undefined and span factors of about 3–10, the 800 nm point lies about ten times above the fitted curve, R² on data spanning decades does not test the peak, and no background-only comparison, repeat scan or per-particle set is given. The resonance is the observation that most favours a specific intermediate state.

#### I-3: The 780 nm lifetime measurement is not described (D-04)

Methods describe a 520 nm pulsed source and a 550 nm long-pass; they give no source or pump rejection for the 780 nm decays. The 0.9 ns component is close to the 0.67 ns instrument response and is tail-fitted, although the trace does extend beyond the response. A description of the 780 nm set-up, a nanocavity without dots, and reconvolution fits would settle it.

#### I-4: Photon delays and "access" (D-06, D-07)

In Fig. 4b dim bins extend to longer delays, and no per-state mean or uncertainty is given. The map is densest near 7–8 kcts/s, while the histogram in Fig. 4c peaks near 11–12 kcts/s with its bright/dim threshold at 9.1 kcts/s; on the map's scale that threshold cannot give 69 % bright. Constant lifetime with varying intensity also follows from changes in collection efficiency, which junction rearrangements like the paper's picocavity events could cause. The Abstract says the delays indicate modulated access, where page 4 says they suggest it. Intensity-gated decays on several particles with a cavity reference and a checked count-rate scale would settle it.

#### I-5: Surface-state pathway and reset cycle are hypotheses (E-01, E-03)

Linear power dependence and identical-looking emission are also what phonon-assisted up-conversion gives: ref. 28 reports, for CdSe/CdS dots without a cavity, linear power dependence and energy gains above 0.31 eV without defect states [C-003]. No measurement here shows the resident electron, the trapped electron or its reset by about 0.36 eV. The paper labels the cycle a proposal; a charge-controlled sample and time-resolved detection of the trap would test it.

#### I-6: The exclusion of thermal routes rests on unseen data (E-02)

The Boltzmann estimate is correct, but the rise of asPL on cooling is only in SI S13, and Methods say all measurements were conducted at room temperature. Ref. 27's abstract reports the opposite temperature trend for colloidal dots [C-009]. Showing asPL, sPL and cavity resonance against temperature would settle it.

#### I-7: The bare-film control is only in the unavailable supplement (B-06)

That asPL appears only in nanocavities, which carries "nanocavity-enabled", rests on SI Fig. S1a. No detection limit or enhancement factor is given in the main text.

## 4. Minor and cosmetic points

- asPL fluctuates clearly more than sPL, but Figs. 3c,d give roughly 2–6 times, not "nearly ten"; Fig. 3d is at matched pump intensity (D-01).
- Page 6 cites Fig. 3e for fluctuations rising in asPL "but not sPL"; the panel shows asPL only (D-02).
- A shorter prompt decay is compatible with a trion, as worded, but does not discriminate one, and the main text of ref. 61 does not state the factor of two in radiative rate attached to it (D-05) [C-006].
- The asPL–Raman correlation in one picocavity event is what any change in local field gives; it does not point to hot-carrier tunnelling (F-03).
- The range "20–220 meV" for earlier shifts is contradicted by a cited source, ref. 28, with gains above 310 meV (B-08) [C-003].
- EDX maps suggest sizes that differ from the quoted 12 nm particle and 8 nm core (A-01).
- The 9.5 % relative efficiency cannot be checked; absorbance near 785 nm appears to sit on a baseline; p. 3 says "approximately", p. 5 ">" (B-05).
- Claims resting only on the supplement or an unread passage: A-03, A-04, B-04, C-06, D-10, E-05, F-02.
- One emitter is not shown (D-03); exponents do not single out 3/2 (D-09); dwell-fit robustness is not shown (D-08); hot-carrier and vibrational reset are untested (E-04).
- Power units differ between Figs. 2a, 3a, 3d and 3e; Fig. 3e's "quadratic fit" does not look like a square law; the Fig. 3d count axis is labelled "# of NPoMs" (D-01, D-02).
- The detuning is given as 360 meV and as ~350 meV (C-05); refs 51 and 89 are the same paper.
- Methods give "LDH-P-C-400B" for a 520 nm source; the model number is worth checking (not verified here) (D-04).

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Refs 27 (abstract), 46 and 62 support their use. Ref. 10 supports the phenomenology but not the same mechanism. Ref. 28 supports prior colloidal up-conversion and contradicts the quoted range. Ref. 61 does not, in the text read, state the factor of two. Ref. 24 could be read only as an abstract, which does not give the 1–3 dot mode extent. The automated record check matched 91 of 92 entries; the remaining DOI resolves at Crossref. Most other references were not opened.

## 7. Methods

Excitation spectroscopy: good design, weak statistics at the resonance. Time-resolved work: sound dwell-fit method, but the 780 nm set-up is undescribed and Figs. 4b and 4c disagree. Controls: mostly in the unavailable supplement. Fluctuations: same particle under both pumps (Figs. 3a–c, at very different intensities) and seven particles at matched intensity (Fig. 3d); units inconsistent. Characterisation: large dark-field statistics, no size statistics. Data are promised on publication only.

## 8. What would settle the open questions

1. Charge-controlled or magneto-optical spectroscopy of the emitting state (smallest set for the Critical finding).
2. Repeat excitation scan with per-particle data and error definition.
3. Full description of the 780 nm timing measurement, with a dot-free cavity control.
4. Intensity-gated decays with a cavity reference, on several particles, and a corrected FLID map.
5. Temperature series and bare-film control, shown with detection limits.
6. Photon antibunching on the same nanocavities.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: asPL up to 400 meV detuning | established |
| B-03: Large shifts are rare | established |
| B-06: Only nanocavities show asPL | not established (control not available) |
| C-01: Linear power dependence | established |
| C-03: Narrow sub-gap resonance | established in part |
| D-06: Comparable mean photon delays | established in part |
| D-07: Fluctuations modulate access | established in part |
| E-01: Surface-state pathway to trion-like states | established in part |
| E-03: Proposed charge-primed cycle | established in part |
| E-06: Initialisation of trions | not established |
| F-01: Exciton–polariton splitting | established |
| F-04: Local environment influences asPL | established |
| G-01: Route to explore charged states | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | QD dimensions | 1 | Partially Supported | Minor | Medium |
| A-02 | Cavity resonance | 1 | Supported | none | High |
| A-03 | Mode covers 1–3 QDs | 2 | Cannot Evaluate | Minor | Low |
| A-04 | Storage stability | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | asPL up to 400 meV detuning | 2 | Supported | none | High |
| B-02 | Shift at 785 nm | 1 | Supported | none | High |
| B-03 | Large shifts are rare | 2 | Supported | none | Medium |
| B-08 | Comparison with 20–220 meV | 2 | Contradicted | Minor | High |
| B-04 | High-energy tail | 2 | Cannot Evaluate | Minor | Medium |
| B-05 | 9.5 % relative efficiency | 2 | Cannot Evaluate | Minor | Medium |
| B-06 | Only nanocavities show asPL | 2 | Cannot Evaluate | Major | Medium |
| B-07 | Red shift of asPL | 1 | Supported | none | High |
| C-01 | Linear power dependence | 1 | Supported | none | High |
| C-02 | Not two-photon absorption | 1 | Supported | none | High |
| C-03 | Narrow sub-gap resonance | 2 | Partially Supported | Major | Medium |
| C-04 | Urbach energy from PLE | 1 | Supported | none | Medium |
| C-05 | Not band-edge fine structure | 1 | Supported | none | Medium |
| C-06 | Purcell factor 10⁴ | 2 | Cannot Evaluate | Minor | Medium |
| D-01 | asPL fluctuates ten times more | 2 | Partially Supported | Minor | Medium |
| D-02 | Fluctuations grow with power | 1 | Supported | none | High |
| D-10 | Temperature independence and 0.2 Hz | 2 | Cannot Evaluate | Minor | Medium |
| D-03 | Single-QD dominance | 2 | Unsupported | Minor | High |
| D-04 | Lifetime values | 2 | Partially Supported | Major | Medium |
| D-05 | Prompt decay consistent with charged exciton | 2 | Partially Supported | Minor | Medium |
| D-06 | Comparable mean photon delays | 2 | Partially Supported | Major | Medium |
| D-07 | Fluctuations modulate access | 2 | Partially Supported | Major | Medium |
| D-08 | Dwell-time fit parameters | 1 | Partially Supported | Minor | Medium |
| D-09 | Exponents near 3/2 | 2 | Unsupported | Minor | Medium |
| E-01 | Surface-state pathway to trion-like states | 3 | Partially Supported | Major | High |
| E-02 | Thermal promotion disfavoured | 2 | Cannot Evaluate | Major | Medium |
| E-03 | Proposed charge-primed cycle | 3 | Partially Supported | Major | Medium |
| E-04 | Reset by hot carriers or ligand vibrations | 3 | Unsupported | Minor | High |
| E-05 | Shell and ligand dependence | 2 | Cannot Evaluate | Minor | Medium |
| E-06 | Initialisation of trions | 3 | Unsupported | Critical | High |
| F-01 | Exciton–polariton splitting | 2 | Supported | none | Medium |
| F-02 | Picocavity volume | 2 | Cannot Evaluate | Minor | Medium |
| F-03 | Correlation supports hot-carrier tunnelling | 2 | Unsupported | Minor | High |
| F-04 | Local environment influences asPL | 2 | Supported | none | Medium |
| G-01 | Route to probe pathways and explore charged states | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hua and Decca (2022) | full_text | confirmed |
| C-002 | Hu et al. (2024) | abstract | confirmed |
| C-003 | Ye et al. (2021) | full_text | confirmed |
| C-004 | Wu et al. (2023) | full_text | confirmed |
| C-005 | Galland et al. (2011) | full_text | confirmed |
| C-006 | Hou et al. (2019) | full_text | confirmed |
| C-007 | Crouch et al. (2010) | abstract | confirmed |
| C-008 | Ye and Searson (2011) | full_text | confirmed |
| C-009 | Poles et al. (1999) | abstract | confirmed |
| C-010 | Törmä and Barnes (2015) | full_text | confirmed |

## Appendix C: Limits of this review

- The supplementary material was not supplied: no ancillary files on arXiv and no published version found.
- Data are not yet deposited.
- Ref. 24, ref. 27 and the blinking-analysis paper were read as abstracts only; several others as partial or preprint copies. Every source in Appendix B was opened at least as an abstract, which is what "all" in the citation-verification line means. Refs 29, 30, 45, 47, 50 and most mechanism references were not used to judge any claim.
- Values read from figures carry the reading uncertainty of a rendered preprint page.
- No literature survey for novelty was made.
