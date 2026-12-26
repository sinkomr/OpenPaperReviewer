# Review of "Zero-field capacitance spectroscopy of giant valley splitting in silicon quantum wells"

| | |
|---|---|
| Paper | arXiv:2612.34221v1 |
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

The paper measures gate capacitance of one SIMOX silicon quantum well at 4.2 K, at 0 and 14 T, and reads the zero-field features as the filling of a second valley branch, with a splitting of up to about 35 meV. The 14 T filling sequences, the step in the zero-field capacitance, the splitting arithmetic and the exclusion of an orbital excited state all hold up to checking. The main limit is that the zero-field fit cannot measure the quantum capacitance on an absolute scale: the lower plateau is set to the textbook value and the geometric term is free, so the "ratio of about two" holds for that input. What the fit does determine, given a quadratic background whose justification is not shown, is the step in inverse capacitance, and it matches the expected one.

**In plain language.** Electrons in thin silicon can sit in two nearly equivalent "valleys", and the energy gap between them matters for silicon quantum devices. The paper detects the gap by measuring how easily charge can be added to the layer. The gap estimate is reasonable, but part of the agreement with theory was put into the analysis. The method has been shown on one device with help from strong-magnetic-field measurements, which the paper says.

## 2. What the paper establishes

- Capacitance at 14 T shows fourfold filling steps at negative back bias and finer unit and even-filling structure in the split region at positive bias; the spacings recompute from the geometry (F-01, F-02, B-04, B-05).
- At 60 and 100 V the zero-field capacitance has a step on a rising background (C-05); at 60 V its position matches the 14 T features (E-01, D-06).
- Given the bare density of states and a quadratic background, the paper's fit (recovered from its plotted curves) has a step in 1/C that agrees with one-to-two valley occupation to about 1% (100 V) and 7% (60 V) (D-04).
- The lowest orbital excited state is well above the Fermi level; the reviewer's own calculation reproduces the quoted energies to about 2 meV (E-02, E-03).
- A splitting of about 35 meV at 100 V follows from the feature separation and is consistent with an independent transport bias law, and the 60 V value agrees with two opened studies (E-04, E-06).
- As a statement of potential, zero-field features assigned with the help of 14 T data give a splitting estimate (F-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The absolute quantum capacitance and the plateau ratio rest on the fixed lower value (D-03, D-04, F-03)

The lower plateau C_Q1 is set to 10.17 nF and the geometric capacitance is free (Eq. 4-5). A constant can be moved between 1/C_Q and 1/C_G without changing the fit, so the first 10 nF "step" and the agreement of the lower plateau with theory are inputs, not results. For the sigmoid of Eq. 5, 1/C_Q is a constant plus a logistic of the same width, so the data fix only (1 - 1/R)/C_Q1. Refitting the plotted 100 V model curve gives R = 1.33, 1.98 and 3.70 for C_Q1 = 5.1, 10.2 and 15 nF with identical residuals. The paper states that C_Q1 was fixed and that the result depends on the geometric model, but does not say that R itself changes with the input, and prints no R or uncertainty. The measured quantity is the step in 1/C; stating it, and its agreement with the bare prediction, would keep the physics with a claim the data carry. Interaction corrections to the thermodynamic density of states, not discussed, could move the true C_Q1 from the bare value [C-007] (the size for this device is a reviewer estimate, not a measurement).

#### I-2: The background that carries the extraction is not shown (C-04)

The quadratic form is justified by a Schrodinger-Poisson capacitance curve that does not appear in the paper. The fit symbols hide the data inside the fit windows. A linear-background model reproduces the plotted 100 V curve to within the symbol size with R = 3.7 instead of 2.0, and at 60 V the linear fit fails to locate the step inside the window. The figure therefore does not show that the data choose the quadratic form. Plotting the calculated background over the fit windows with the fitted C_GM, and listing the parameters, would settle it.

## 4. Minor and cosmetic points

- C-01 (Contradicted, Minor): Fig. 3a shows the V_BG = -60 V onset near V_FG = -1.5 V, while Fig. 2 puts it near +1.5 V at the same bias. The 60 V onsets agree. The valley analysis does not use this position, but the trace, its label or the axis should be checked.

![Fig. 2 map beside Fig. 3a traces](figures/onset_minus60.png)

*Compare the edge of the black region at V_BG = -60 V (left, near +1.5 V) with the blue trace's rise (right, near -1.5 V). From Figs. 2 and 3a of Noborisaka et al., arXiv:2612.34221v1; cropped, rescaled and placed side by side.*

- F-06: the splitting rests on one device, on a high-field assignment and on voltage separations with an assumed density of states, not on the extracted C_Q. The claim of potential stands; running the analysis, fixed in advance, on a second device would test more than it.
- E-05: state how the per-volt points in Fig. 4c were obtained. Ridge B is not separable below about 10 V, and the points from 5 to 56 V lie on a line to 0.05 meV rms.
- Give an uncertainty on the 35 meV value; the 100 V derivatives are not shown (E-04).
- Show the Hall data used for filling labels (B-06), and loss and frequency dependence (A-07, B-08).
- A-04: ref. 15 could not be opened, so the attribution is unjudged.
- A-06 (Cosmetic): ref. 23 determines valley gaps, not spin gaps, in silicon.
- The comparison of the front-gate capacitance with C_GF mixes raw and offset-corrected values (C-03).
- A study of valley splitting in SIMOX wells in the quantum Hall regime, Phys. Rev. B 69, 161304 (2004), is relevant and not cited [C-005].

## 6. References

Refs 16 [C-001] and 33 [C-002] support their use; for ref. 33 the optical agreement rests on its own stated comparison, the figure with the optical values not having been viewed. Ref. 23 [C-004] supports "valley gaps" only. Refs 27 [C-006], 30 [C-007] and 31 [C-008] support their use in part (different field orientation or material). Ref. 15 [C-003] could not be read. Records of the other references checked by identifier match; ref. 3 has a published correction notice and is background only; ref. 5 was not checked by identifier. Luryi [C-009] and Goodall et al. [C-010] were confirmed as records only; they appear only in the checklist.

## 7. Methods

Sound: feature spacings at 14 T, the arithmetic of the conversions, the exclusion of the orbital state. Gaps: fit degeneracy and unshown background, no parameters or uncertainties, no description of derivative and point extraction, no zero-field analysis of the -60 V control, no interaction estimate, one device, no data statement.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Show the SP background with the fitted C_GM and all fit parameters with uncertainties (I-2).
2. Quote the step in 1/C, and R for a C_Q1 fixed by an independent C_G if one can be had (I-1).
3. Run the same analysis on a second device and on the -60 V sweep (F-06, Topic 4).
4. Check the -60 V trace against the Fig. 2 map.
5. Give the extracted A and B voltages for Fig. 4c.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: prior transport identification | established |
| A-02: capacitance probes thermodynamic DOS | established |
| D-04: plateau ratio about two | established in part |
| E-04: splitting about 35 meV | established |
| E-06: agreement with transport and optics | established |
| F-01: 14 T sequences show polarization | established |
| F-03: zero-field C_Q matches theory | established in part |
| F-06: probe without high-field runs | established (as potential) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Prior transport identification | 1 | Supported | none | High |
| A-02 | Capacitance probes thermodynamic DOS | 1 | Supported | none | High |
| A-03 | Splitting at ordinary interfaces | 1 | Supported | none | Medium |
| A-04 | SdH valley-fraction identification | 1 | Cannot Evaluate | Minor | Low |
| A-05 | Zero-field conductance needs field check | 1 | Supported | none | High |
| A-06 | Capacitance used for spin and valley gaps | 1 | Partially Supported | Cosmetic | High |
| A-07 | Adequate response at 600 Hz | 1 | Unsupported | Minor | Medium |
| B-01 | Polarity-dependent patterns | 1 | Supported | none | High |
| B-02 | Features at 60 V | 1 | Supported | none | High |
| B-03 | Field energy scales | 1 | Supported | none | High |
| B-04 | Fourfold spacing at negative bias | 1 | Supported | none | High |
| B-05 | Unit spacing at positive bias | 2 | Supported | none | Medium |
| B-06 | Hall assignment of fillings | 1 | Cannot Evaluate | Minor | Medium |
| B-07 | Upper-valley onset features | 2 | Supported | none | Low |
| B-08 | Why nu = 1 is faint | 1 | Unsupported | Minor | Medium |
| C-01 | Onset at -60 V | 1 | Contradicted | Minor | High |
| C-02 | Onsets and gradual rise at positive bias | 1 | Supported | none | High |
| C-03 | Front accumulation above 0.5 V | 1 | Supported | none | Medium |
| C-04 | Quadratic background justified by SP | 2 | Cannot Evaluate | Major | Medium |
| C-05 | Sigmoid needed | 2 | Supported | none | Medium |
| C-06 | Peak from interactions | 2 | Supported | none | Low |
| D-01 | Fixed lower plateau value | 1 | Supported | none | High |
| D-02 | Steps in extracted C_Q | 2 | Supported | none | High |
| D-03 | Two equal steps | 2 | Partially Supported | Major | High |
| D-04 | Plateau ratio about two | 2 | Partially Supported | Major | Medium |
| D-05 | Voltage boundaries | 2 | Supported | none | Medium |
| D-06 | Agreement with 14 T features | 2 | Supported | none | High |
| E-01 | A and B match split feature | 2 | Supported | none | High |
| E-02 | First excited orbital is fourfold | 2 | Supported | none | Medium |
| E-03 | Orbital state unlikely for B | 2 | Supported | none | Medium |
| E-04 | Splitting of about 35 meV | 2 | Supported | none | Medium |
| E-05 | Linear bias dependence | 2 | Partially Supported | Minor | Medium |
| E-06 | Agreement with transport and optics | 2 | Supported | none | Medium |
| F-01 | 14 T sequences show polarization | 2 | Supported | none | High |
| F-02 | Even and fourfold sequences | 2 | Supported | none | Medium |
| F-03 | Zero-field C_Q matches theory | 2 | Partially Supported | Major | Medium |
| F-04 | Model dependence limits uniqueness | 1 | Supported | none | High |
| F-05 | Support for transport features | 2 | Supported | none | Medium |
| F-06 | Probe without high-field runs | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. Takashina, Y. Ono, A. Fujiwara, Y. Takahashi, Y. Hirayama, Valley Polarization in Si(100) at Zero Magnetic Field, Phys. Rev. Lett. 96, 236801 (2006) | full_text | confirmed |
| C-002 | J. Noborisaka, K. Nishiguchi, A. Fujiwara, Electric tuning of direct-indirect optical transitions in silicon, Sci. Rep. 4, 6950 (2014) | full_text | confirmed |
| C-003 | T. Ouisse et al., Subband structure and anomalous valley splitting in ultra-thin silicon-on-insulator MOSFET's, Physica B 249-251, 731 (1998) | metadata | unverified |
| C-004 | V. S. Khrapai, A. A. Shashkin, V. T. Dolgopolov, Strong enhancement of the valley splitting in a two-dimensional electron system in silicon, Phys. Rev. B 67, 113305 (2003) | full_text | confirmed |
| C-005 | K. Takashina, A. Fujiwara, S. Horiguchi, Y. Takahashi, Y. Hirayama, Valley splitting control in SiO2/Si/SiO2 quantum wells in the quantum Hall regime, Phys. Rev. B 69, 161304 (2004) | abstract | confirmed |
| C-006 | Y. Niida, K. Takashina, A. Fujiwara, T. Fujisawa, Y. Hirayama, Spin splitting of upper electron subbands in a SiO2/Si(100)/SiO2 quantum well with in-plane magnetic field, Appl. Phys. Lett. 94, 142101 (2009) | abstract | confirmed |
| C-007 | J. P. Eisenstein, L. N. Pfeiffer, K. W. West, Compressibility of the two-dimensional electron gas: Measurements of the zero-field exchange energy and fractional quantum Hall gap, Phys. Rev. B 50, 1760 (1994) | abstract | confirmed |
| C-008 | L. Li, C. Richter, S. Paetel, T. Kopp, J. Mannhart, R. C. Ashoori, Very Large Capacitance Enhancement in a Two-Dimensional Electron System, Science 332, 825 (2011) | full_text | confirmed |
| C-009 | S. Luryi, Quantum capacitance devices, Appl. Phys. Lett. 52, 501 (1988) | metadata | unverified |
| C-010 | R. K. Goodall, R. J. Higgins, J. P. Harrang, Capacitance measurements of a quantized two-dimensional electron gas in the regime of the quantum Hall effect, Phys. Rev. B 31, 6597 (1985) | metadata | unverified |

## Appendix C: Limits of this review

- No raw data or code: the refit uses curves digitized from Fig. 3b, where symbols cover the data, so the refit works on the paper's plotted model curves.
- The reviewer's Schrodinger-Poisson and interaction estimates are simplified (one dimension, Hartree only; interaction term unscreened).
- Ref. 15 not read; ref. 27 and ref. 30 (and Phys. Rev. B 69, 161304) read as abstracts only; refs 16, 23 and 31 read as preprints; ref. 33's figures not viewed.
- The arXiv listing shows no ancillary files; no supplementary material is referred to.
- A page-fetching helper agent was used once in Phase 4; the tool did not report its model. The quotations relied on from those pages were fetched again and read by the main reviewing agent.
