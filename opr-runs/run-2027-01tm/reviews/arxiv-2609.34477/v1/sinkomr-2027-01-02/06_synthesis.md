# Review of "Electronic and topological properties of Ce-based honeycomb ferromagnet Ce2Zn6Ge3"

| | |
|---|---|
| Paper | arXiv:2609.34477v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports quantum oscillations, magnetotransport and band calculations for Ce2Zn6Ge3, a ferromagnet with TC near 7 K, and concludes that its 4f electrons are localized and that it is topologically nontrivial. The ferromagnetism, the observation of oscillations and negative longitudinal magnetoresistance, and the preference for a localized-4f Fermi surface stand. "Strong evidence" for topology does not: the Berry phase is close to π only for a carrier type the paper does not state, the magnetoresistance does not discriminate, and one of the two marked Weyl crossings is gapped in the paper's own figure. Separately, some Fermi-surface numbers disagree with the paper's own spectra.

**In plain language.** The study shows that this crystal is a magnet whose f electrons mostly stay on their atoms. It does not yet show that the material is "topological". Some of the tabulated electron masses and frequencies need to be redone.

## 2. What the paper establishes

- Ferromagnetic order near 7 K with the c axis easy (A-02, A-05), and crystals with RRR about 35 (A-03), good enough to show quantum oscillations in two techniques (B-01).
- Low-frequency orbits near 0.1 and 0.3–0.4 kT that change little with field direction in the high-field data (C-02).
- Light cyclotron masses, below about 1 me, and closer agreement with a localized-4f than an itinerant calculation, mainly for the β sheets (C-01, C-05, C-06).
- A negative longitudinal magnetoresistance, largest near TC, and a nearly isotropic in-plane magnetoresistance (D-01, D-03).
- A fitted oscillation phase on the α branch that, under the usual TDO–resistivity relation, means a non-zero Berry phase (D-07, D-08).

Measuring both field geometries to 30 T at 60 mK, and computing both the localized and itinerant cases, are sound design choices.

## 3. Main problems

### 3.1 Critical

#### I-1: The topology conclusion is not established (D-13)

Section 4 says topology is "clearly established". None of the three signatures carries that. The Berry phase is near π only under conditions the paper does not state (I-2), and no measured orbit is shown to enclose a calculated node. The negative longitudinal magnetoresistance is largest where spin scattering is strongest, turns positive at 3 K, and current jetting is not excluded [C-002]; Sec. 3.3 itself says it is not definitive. Only one marked crossing is gapless (I-3).

Resolution: spectroscopy of nodes or surface arcs, or a complete Berry-phase analysis on an orbit shown to enclose a node.

### 3.2 Major

#### I-2: "Close to π" depends on an unstated carrier type (D-07, D-08)

The paper writes the oscillation phase as φB/2π + φD with no Onsager 1/2, whereas its own reference 39 gives φ = −1/2 + φB/2π + φ3D [C-001, preprint] (D-05, Minor). Fig. 7(a) shows that this formula was fitted to the TDO frequency; if that falls as resistivity rises (assumed here), the sign supplies the missing half period. Then, for the α minimum cross-section:

| Route | Electron-like | Hole-like |
|---|---|---|
| Fitted curve of Fig. 7(a) | 0.85π | 0.35π |
| Fan intercept 0.30 | 0.65π | 0.15π |

These are magnitudes of the Berry phase, computed here. An intercept of 0.20–0.39 moves the fan values by about ±0.2π, and the opposite signal relation adds π. The paper's fan conversion, 2π(n0 + 1/8) = 0.85π, does not follow from the standard relation. A non-zero phase is indicated; "close to π" is not shown. Resolution: state the carrier type and signal relation and give the fit parameters.

#### I-3: Only one of the two marked Weyl crossings is shown as gapless (D-09)

In Fig. 8(b) the bands in the right-hand square repel, with a gap of about 1.5 meV (read from the figure); the left-hand pair crosses. No chirality or surface states are given. A crossing off the plotted line cannot be excluded from the figure. Resolution: node coordinates and chiralities.

![Enlarged Fig. 8(b) showing the two marked points](figures/fig8b_marked_crossings.png)

*Left square: bands cross. Right square: bands do not touch. From Fig. 8(b) of Huang et al., arXiv:2609.34477v1; cropped and enlarged.*

#### I-4: In-plane frequency labels and the high-field/low-field agreement (B-06)

Table 1 lists B∥ab frequencies 0.03, 0.11, 0.32 kT as α′1, α, α′2 (Fig. 3(a) shows the third peak at 0.38). The high-field data (Fig. 4c) put those labels at about 0.13, 0.35, 0.70 kT, so the low-field labels appear offset by one, and the statement that the two sets agree does not hold. Resolution: matched-angle table and relabelled Table 1.

#### I-5: B∥c effective masses (B-08)

Digitized from Fig. 3(c), the α′2 amplitude keeps 0.21 of its 0.3 K value at 3 K and α keeps 0.47. LK fits give α′2 about 0.86–0.94 me and α about 0.50–0.54 me for average fields 9.55–10.43 T; Table 1 gives α′2 0.55 and α 0.42. The curve labels in Fig. 3(d) are exchanged relative to Fig. 3(c) for α/α′2 and β/β′. The β and β′ masses agree with the refit.

![Fig. 3(c) and (d)](figures/fig3cd_mass_data.png)

*Compare how fast each peak in (c) falls with the curve carrying its label in (d). From Fig. 3 of Huang et al., arXiv:2609.34477v1; cropped.*

## 4. Minor and cosmetic points

- Composition and refinement data are not shown (A-01); the comparison with earlier crystals has no number and reference 24 could not be read (A-04).
- The specific-heat hump is more naturally exchange splitting than a CEF-split ground state (A-06). Rarity and reduced moment are unsupported by shown data (A-07, A-08).
- Abstract says four frequencies; five fundamentals are tabulated (B-02).
- The temperature shift of the α frequency is about a third, not slight (B-03); references 31 and 33 do not support the statement (B-04); the chemical-potential explanation ignores the nearby TC (B-05).
- The 0.03 kT in-plane feature spans about two periods and its plotted amplitudes do not follow the Fig. 3(a) peaks; it may be a background residue, which refits with other windows would test (B-07).
- Pocket assignments rest on untabulated calculations (B-09, B-10); the splitting and volume discrepancies have untested explanations (C-03, C-04); no Sommerfeld coefficient is given (C-07). The localized-4f comparison would be stronger with tabulated ferromagnetic orbit areas and band masses (C-01).
- The phase formula as written for resistivity lacks the Onsager 1/2 (D-05).
- MR is not evidence of topology, as the paper partly says (D-04); the fan intercept lacks an error (D-06).
- Magnetic configurations and energies are not shown (D-11); the honeycomb link is asserted (D-12).
- Quantum-criticality and platform statements are prospects (E-01, E-03); the CeRh6Ge4 contrast omits the localized Fermi surface found there (E-02).
- Typography: reference 31 volume and article number are swapped; the Fig. 2(c) caption mentions a red fit line that is not visible; the K-path axis unit in Fig. 8 reads Å.

## 6. References

Reference 39 supports the fan method but not the formula as written. References 11, 12 and 32 support their use; 13 in part. References 31 (preprint) and 33 do not support the statement on temperature-dependent frequencies. Reference 24 could not be read.

## 7. Methods

Sound: crystal quality sufficient for oscillations; two techniques; wide angle and temperature coverage; localized and itinerant calculations. Gaps: processing parameters, LK traceability, Berry-phase conventions, current-jetting controls, quantitative DFT comparison, node characterization, data availability.

## 8. What would settle the open questions

Smallest set for the Critical issue: (1) Hall data and simultaneous SdH/TDO to fix the carrier type of α and the signal phase; (2) filtered α-orbit fit with all parameters and errors; (3) computed Berry phase and node chiralities for the FM bands, showing whether any measured orbit encloses a node.

Then: (4) amplitude tables and refitted masses with stated windows; (5) matched-angle frequency table; (6) multi-contact magnetoresistance; (7) spectroscopy of nodes or surface arcs.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: ferromagnetic transition near 7 K | established |
| C-01: angle dependence favours localized 4f | established, qualitatively |
| C-06: localized ferromagnetism suggested | established |
| D-01: negative longitudinal MR observed | established |
| D-08: Berry phase close to π | established in part: non-zero; near π only if α is electron-like |
| D-09: two pairs of Weyl points in the calculation | established in part |
| D-13: strong evidence for nontrivial topology | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase and composition | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | FM transition | 1 | Supported |  | High |
| A-03 | RRR value | 1 | Supported |  | High |
| A-04 | Quality versus earlier work | 1 | Cannot Evaluate | Minor | Low |
| A-05 | Easy axis | 1 | Supported |  | High |
| A-06 | Origin of the hump | 2 | Unsupported | Minor | Medium |
| A-07 | Rarity | 1 | Cannot Evaluate | Minor | Low |
| A-08 | Reduced moment | 1 | Cannot Evaluate | Minor | High |
| B-01 | Quantum oscillations observed | 1 | Supported |  | High |
| B-02 | Number of frequencies | 1 | Partially Supported | Minor | High |
| B-03 | Temperature-dependent frequency | 1 | Partially Supported | Minor | High |
| B-04 | References for T-dependent F | 1 | Partially Supported | Minor | Medium |
| B-05 | Mechanism of the shift | 2 | Unsupported | Minor | Medium |
| B-06 | High-field versus low-field | 2 | Contradicted | Major | High |
| B-07 | In-plane entries of Table 1 | 2 | Unsupported | Minor | Medium |
| B-08 | B∥c masses and mass range | 2 | Contradicted | Major | High |
| B-09 | Split pairs | 2 | Partially Supported | Minor | Medium |
| B-10 | Neck and belly orbits | 2 | Partially Supported | Minor | Medium |
| C-01 | Localized calculation preferred | 2 | Supported |  | Medium |
| C-02 | Nearly isotropic low branches | 2 | Supported |  | Medium |
| C-03 | Splitting discrepancy | 2 | Unsupported | Minor | Medium |
| C-04 | Pocket size and correlations | 2 | Unsupported | Minor | Medium |
| C-05 | Branch count | 2 | Supported |  | Medium |
| C-06 | Localized magnetism | 2 | Supported |  | Medium |
| C-07 | Sommerfeld coefficient | 2 | Unsupported | Minor | High |
| D-01 | Negative LMR observed | 1 | Supported |  | High |
| D-02 | LMR below TC | 2 | Supported |  | Low |
| D-03 | Planar MR | 1 | Supported |  | High |
| D-04 | MR and topology | 2 | Unsupported | Minor | High |
| D-05 | Phase formula | 2 | Contradicted | Minor | Medium |
| D-06 | Fan intercept | 2 | Partially Supported | Minor | Medium |
| D-07 | Berry phase from LK fit | 2 | Partially Supported | Major | Medium |
| D-08 | Nontrivial Berry phase | 2 | Partially Supported | Major | Medium |
| D-09 | Weyl points | 2 | Partially Supported | Major | Medium |
| D-10 | Orbital character | 2 | Supported |  | Low |
| D-11 | Magnetic ground state | 2 | Cannot Evaluate | Minor | High |
| D-12 | Role of the honeycomb | 2 | Unsupported | Minor | Medium |
| D-13 | Topological material | 3 | Unsupported | Critical | Medium |
| E-01 | FM QCP candidate | 2 | Partially Supported | Minor | Medium |
| E-02 | Contrast with CeRh6Ge4 | 2 | Partially Supported | Minor | Medium |
| E-03 | Platform | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al., PRL 120, 146602 (2018), preprint read | full_text | confirmed |
| C-002 | dos Reis et al., current jetting, preprint read | full_text | confirmed |
| C-003 | Wu et al., SmSb, preprint read | full_text | confirmed |
| C-004 | Wu et al., PrAlSi, preprint read | full_text | confirmed |
| C-005 | Beaulieu et al., MoTe2, preprint read | full_text | confirmed |
| C-006 | Wang et al., CeRh6Ge4 quantum oscillations, preprint read | full_text | confirmed |
| C-007 | Shen et al., CeRh6Ge4 QCP, preprint read | full_text | confirmed |
| C-008 | Wu et al., CeRh6Ge4 ARPES, preprint read | full_text | confirmed |
| C-009 | Grytsiv et al. (2003) | metadata | unverified |

## Appendix C: Limits of this review

- Numbers read from raster figures (including the phase of the fit curve in Fig. 7(a)) carry reading uncertainty; raw data were not available.
- The FFT windows are not stated, so refitted masses are given as a range.
- Published versions of the sources were not opened; preprints were read. Reference 24 was not reached. Reference 38 and Shoenberg were not opened.
- The Kramers-degeneracy point (A-06) and the TDO signal–resistivity relation are established physics or assumptions from memory, not checked against a source here.
- Absence of related work and rarity claims were not surveyed.
