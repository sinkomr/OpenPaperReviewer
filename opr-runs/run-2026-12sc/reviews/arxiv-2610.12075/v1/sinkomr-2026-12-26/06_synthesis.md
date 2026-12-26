# Review of "Field-resolved hierarchy of superconducting energy gaps in PdTe"

| | |
|---|---|
| Paper | arXiv:2610.12075v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports soft point-contact spectroscopy on PdTe, finds two gap-like energy scales near 0.5 and 1.1 meV, and says that they respond differently to a magnetic field: the smaller is tied to the loss of zero resistance near 4.5 kG and the larger survives to 7.5 kG. The two-gap description of the zero-field spectra holds up in recomputation. The field interpretation holds only in part, and the tie to zero resistance does not hold: the paper measures no resistance in field, and the reference it cites for the comparison gives a zero-resistance critical field of 2.3 kG, about half of 4.5 kG. The field analysis also fixes parameters in a way that decides which gap is said to survive.

**In plain language.** A tiny metal contact was used to measure the energy needed to break superconducting pairs in PdTe. Two different energies seem to be present. The paper then says one of them disappears when the material stops conducting without resistance in a magnet. Published measurements on other PdTe samples show that this happens at a much lower field than the paper assumes, and the paper did not measure it on its own crystal.

## 2. What the paper establishes

- Zero resistance near 4.4–4.5 K at zero field (A-04).
- Andreev-like spectra that disappear on warming, so not a temperature-independent junction feature (C-02).
- Spectra of two contacts that a two-gap s-wave BTK model describes with scales of about 0.5–0.6 and 1.1 meV (B-04, D-01). A second gap lowers the residual under every constraint set I tried (B-05).
- Stated fit parameters that regenerate the plotted curves, once BTK is averaged over injection angle and a small baseline shift (and, in field, an amplitude factor) is applied; the paper states none of these three (B-06, B-07).
- Among single-gap s, p and d fits as tried, s has the lowest residual (B-03); the paper correctly says this does not fix the pairing symmetry (E-06).
- The specific-heat gap values it compares with are quoted correctly (E-02).
- Superconducting features in the contact to fields of at least 6 kG, well above published bulk critical fields. This is the most interesting observation in the paper, if the field calibration and the crystal's own critical field are confirmed.

## 3. Main problems

### 3.1 Critical

#### I-1: The lower field scale is not tied to zero resistance (D-04, D-05)

No resistance is measured in field. The paper says ref. [14] shows the zero-resistance transition reaching a field similar to 4.5 kG when the zero-resistance criterion rather than the onset is used (p. 5). Ref. [14] (arXiv:2310.08462v1, Fig. 2) defines its boundary by zero resistance and finds 0.23 T = 2.3 kG; it is the partial, finite-resistance transition that extends higher [C-001]. Ref. [10] gives about 1.5 kG [C-007], and ref. [11] finds bulk superconductivity nearly gone at 1.5 kG [C-003]. The measured crystal could differ, but that is not shown. Measuring ρ(T, H) on the same crystal along the same field direction would resolve it.

![Field dependence of the superconducting excess at zero bias](figures/field_scales.png)

*Dashed lines: published zero-resistance critical fields; dotted lines: the paper's H1 and H2. Points redrawn by this review from values read off Fig. 4a and 4b of Lee et al., arXiv:2610.12075v1; the lines join read points only. See also I-3 for the mismatch between the two curves.*

### 3.2 Major

#### I-2: Which gap survives in field depends on the model (D-02, D-06, E-01)

Z, Γ and w are frozen and only the gaps vary, so loss of superconducting area or field broadening can only appear as a changed gap. No normal-core term is used, although BTK with only the gap changed is known to be inadequate in field [C-013]. At 5 kG the plotted curve has more contrast than the data. At 6 kG the surviving feature is weak, and calling it the larger gap (now 0.5 meV) rather than the dominant smaller gap follows from the model. In my refits of the digitized spectra, keeping both gaps at their zero-field values and only shrinking the superconducting fraction fits worse than the paper's gaps, so the gaps or the broadening do change. But keeping the small gap at 0.59 meV while the large gap falls to 0.32–0.36 meV, with Γ and fraction free, fits 3–6 kG about as well as the paper's assignment. A fit with a normal fraction and Γ(H), on better-resolved spectra from several contacts, would settle it.

#### I-3: The two characteristic fields are loosely determined (D-03, D-07)

H1 and H2 are placed by eye on one contact. Fig. 4b changes by 0.83 % between 0 and 10 kG, while the spectra of Fig. 4a show a zero-bias excess of about 3.5 % over their wings at 0 kG; the two differ by factors of 4 to 8. The gap extrapolations use the same spectra, so they are not independent, and they depend on the chosen form: 4.6–8 kG for the small gap and 6.3–10 kG for the large one across four simple forms. The quoted 5.1 ± 0.2 and 7 ± 0.5 kG carry only the uncertainty within Eq. (4).

#### I-4: A common closing temperature is assumed more than measured (C-03)

Above 1.7 K the error bars are large (Δl = 0.3 ± 0.3 meV at 3.5 K), no spectrum between 3.5 and 5 K is shown, and the curves in Fig. 3c share one Tc by construction. Both gaps do fall on warming.

#### I-5: Earlier field-dependent data are not compared (A-02)

Ref. [15] had already measured the field dependence of two gaps in PdTe, with fitted curves ending near 1.3 and 1.6 kOe [C-002]; the paper compares gap sizes with it but not fields.

## 4. Minor and cosmetic points

- B-06, B-07 (no change to the verdicts): state the angle average, the baseline shift and the 90 mK amplitude factor (about 0.49). The one-gap to two-gap ratio depends on the normalization allowed. The inset unit Ω^-2 does not match a normalized conductance.
- B-01: the low-temperature drop of zero-bias conductance needs a finite barrier; Z ≈ 0 would not give it.
- B-02: the d²G/dV² arrows (±1.0, ±1.7 mV) do not sit at the gap values.
- C-01: the 1.7 K fit misses by about half the signal.
- A-01: ref. [11] measured specific heat to 0.05 K.
- A-03: Γ of 0.3–0.5 meV is far above kB·T, so "minimized" broadening is not shown.
- A-05: a contact-size estimate is missing.
- E-03: the surface-sensitivity argument says the PCAR scales are larger than earlier bulk ones, while p. 4 says the large gap is smaller than the specific-heat value of 1.93 meV. The sentence is hedged and no conclusion rests on it.
- E-04: ref. [21] is theory on an iron-based superconductor.
- E-05: could not be checked beyond the abstract of ref. [13].
- Cosmetic: "fully gaped" in Fig. 3a; the colours of Δl and Δs swap between Figs. 3c and 4c; Δs is 0.5 meV in the text and 0.60 in Fig. 3c; ref. [16] (BTK theory) is cited for the soft-contact preparation.

## 6. References

[14] contradicts the use made of it for the zero-resistance comparison. [11] supports the gap values. [15] supports the gap comparison and contains field data the paper does not mention. [10], [12], [17], [19], [20] were read and support their use or supply values used here. [21] does not fit the sentence it supports. [9], [13] and [16] could be read only as abstracts. All full texts were read as arXiv versions.

## 7. Methods

Sound: immersion cooling design; a second contact for field work; a normal-state spectrum above Tc; an explicit model comparison; stated constraints. Gaps: unstated angle average, baseline shift and amplitude factor; no field-broadening or vortex term; no contact table; no field direction; no field transport; no data or code statement.

## 8. What would settle the open questions

The first item is the smallest set that resolves the Critical finding.

1. ρ(T, H) of the measured crystal to 0.1 K along the field direction used, with the field at the sample checked.
2. G(V, H) on several contacts, fitted with a normal fraction and Γ(H), and G(0, H) taken from the same data.
3. The fit script and normalization.
4. Spectra between 3.5 and 4.5 K.
5. A comparison with ref. [15] on field scales, sample Tc and orientation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: two scales near 0.5 and 1.1 meV | established |
| B-05: one gap is not adequate | established |
| C-03: both vanish toward the same Tc | established in part |
| D-03: two characteristic fields, 4.5 and 7.5 kG | established in part |
| D-04: lower field tied to loss of zero resistance | contradicted |
| D-06: higher-energy response persists | established in part |
| D-07: gap analysis independently agrees | established in part |
| E-01: field-resolved hierarchy | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Earlier specific-heat analysis limits | 1 | Partially Supported | Minor | Medium |
| A-02 | Field robustness unresolved | 1 | Partially Supported | Major | High |
| A-03 | Thermalization and broadening | 1 | Unsupported | Minor | Medium |
| A-04 | Zero resistance at 4.5 K | 1 | Supported | none | High |
| A-05 | Contact not thermal | 1 | Partially Supported | Minor | Medium |
| B-01 | Origin of zero-bias suppression | 1 | Contradicted | Minor | High |
| B-02 | Second-derivative structures | 1 | Partially Supported | Minor | Medium |
| B-03 | s-wave smallest residual | 1 | Supported | none | Medium |
| B-04 | Two energy scales | 2 | Supported | none | Medium |
| B-05 | Single gap inadequate | 2 | Supported | none | Medium |
| B-06 | Eight-fold residual ratio | 1 | Supported | none | Medium |
| B-07 | Stated fit parameters | 1 | Supported | none | High |
| C-01 | Model follows temperature evolution | 1 | Partially Supported | Minor | High |
| C-02 | Not a temperature-independent artifact | 1 | Supported | none | High |
| C-03 | Common Tc | 2 | Partially Supported | Major | High |
| D-01 | Second contact has similar gaps | 1 | Supported | none | Medium |
| D-02 | Constrained field fits | 2 | Partially Supported | Major | Medium |
| D-03 | Two characteristic fields | 2 | Partially Supported | Major | Medium |
| D-04 | Lower scale and zero resistance | 3 | Contradicted | Critical | Medium |
| D-05 | Reading of ref. [14] | 1 | Contradicted | Major | High |
| D-06 | Higher-energy response persists | 2 | Partially Supported | Major | Medium |
| D-07 | Independent gap analysis agrees | 2 | Partially Supported | Major | High |
| E-01 | Field-resolved hierarchy | 2 | Partially Supported | Major | Medium |
| E-02 | Comparison with specific-heat gaps | 1 | Supported | none | High |
| E-03 | Larger scales than bulk probes | 2 | Unsupported | Minor | Medium |
| E-04 | Surface superconductivity elsewhere | 1 | Partially Supported | Minor | High |
| E-05 | Tc and density of states | 1 | Cannot Evaluate | Minor | Low |
| E-06 | Limits on pairing symmetry | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhao et al. [14] | full_text | confirmed |
| C-002 | Shi et al. [15] | full_text | confirmed |
| C-003 | Chapai et al. [11] | full_text | confirmed |
| C-004 | Karki et al. [9] | abstract | confirmed |
| C-005 | Daghero and Gonnelli [17] | full_text | confirmed |
| C-006 | Blonder et al. [16] | abstract | confirmed |
| C-007 | Tiwari et al. [10] | full_text | confirmed |
| C-008 | Yang et al. [12] | full_text | confirmed |
| C-009 | Duong et al. [13] | abstract | confirmed |
| C-010 | Schimmel et al. [19] | full_text | confirmed |
| C-011 | Moreno et al. [20] | full_text | confirmed |
| C-012 | Mascot et al. [21] | full_text | confirmed |
| C-013 | Miyoshi et al. (not cited by the paper) | full_text | confirmed |
| C-014 | Donald et al. [22] | full_text | confirmed |
| C-015 | M. Z. Hasan and C. L. Kane [1] | metadata | unverified |
| C-016 | X.-L. Qi and S.-C. Zhang [2] | metadata | unverified |
| C-017 | M. Sato and Y. Ando [3] | metadata | unverified |
| C-018 | J. Alicea [4] | metadata | unverified |
| C-019 | L. Fu and C. L. Kane [5] | metadata | unverified |
| C-020 | Y. S. Hor et al. [6] | metadata | unverified |
| C-021 | S. Sasaki et al. [7] | metadata | unverified |
| C-022 | M.-X. Wang et al. [8] | metadata | unverified |
| C-023 | Y. G. Naidyuk and I. K. Yanson [18] | metadata | unverified |

## Appendix C: Limits of this review

- Refs. [9], [13], [16] were read only as abstracts; ref. [18] and the background refs. [1–8] were checked only as records.
- All other sources were read as arXiv versions, including ref. [14], on which the Critical finding rests; its published version was not opened.
- Raw data and fit code are not available. Recomputations use values digitized from the figures; data points are less exactly read than curves, so residual comparisons below about 0.001 in G/GN are not meaningful.
- My BTK model is the angle-averaged s-wave form with Dynes broadening, inferred from the paper's notation and from how well it reproduces the curves; the paper does not state it, and the fit code is not available. The zero-resistance comparison does not depend on it.
- No supplementary material exists for the paper.
