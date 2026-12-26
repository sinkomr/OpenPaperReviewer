# Review of "Anomalous field evolution of the mixed-state linewidth in the second superconducting dome of LaFeAsO1−xMx (M = F, H)"

| | |
|---|---|
| Paper | arXiv:2607.10348, v1 |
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

The paper compares TF-µSR linewidths of LaFeAsO0.89F0.11 (first dome) and LaFeAsO0.75H0.25 (second dome). The central observation holds: at 4 K the H-doped sample's superconducting linewidth has a large maximum near 3 T that the F-doped sample does not have, visible before any subtraction. The temperature story holds only in part. The maximum does move down, from about 3 T to 2 T, up to 16 K, but the paper's own plotted data show no maximum from 18 K upward, although the abstract says it disappears near Tc (23.7 K) and Fig. 3(f) traces it there. The Pauli-paramagnetic explanation is not established: the model fit borrows Hc2 from another composition, adds an unexplained 8 T field scale that alone produces the peak, and the peak sits at about 4 % of Hc2.

**In plain language.** The researchers measured how uneven the magnetic field is inside two related superconductors. One of them behaves unusually, with the unevenness peaking at a moderate field, and that measurement is convincing. The statement that the peak persists almost up to the temperature where superconductivity ends is not backed by the plotted data, and the proposed cause has not been tested.

## 2. What the paper establishes

- Both powders become superconducting (A-01, A-02) and both show extra broadening below Tc (C-01).
- Above Tc the linewidth grows nearly linearly with field with the same slope in both samples (B-01 to B-04); an independent refit of the plotted values agrees.
- In the H sample the maximum moves to lower field on warming from 4 to 16 K (D-01).
- At 4 K the F sample decreases monotonically (C-04) and the H sample has a pronounced maximum near 3 T (C-02, C-05). The feature is absent above Tc and so belongs to the superconducting state (D-04).

Measuring a normal-state reference at every field, and comparing two samples under the same conditions, are well-chosen parts of the design.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The ridge of maxima is not in the data above 16 K (D-02)

Subtracting the normal-state width from the σ(T) points of Fig. 2 gives, for the H sample, a maximum at 3 T from 4 to 10 K and at 2 T from 12 to 16 K (0.015 µs⁻¹ high at 16 K). At 18, 20 and 22 K σsc falls at every step from 0.1 to 8 T. The dashed line of Fig. 3(f) nevertheless continues to about 0.25 T at 23.5 K. The abstract's "disappears near Tc" is contradicted: the maximum is gone by about three quarters of Tc. The shift to lower field up to 16 K stands, as do the 4 K findings. A finer field grid at 12–22 K with error bars would settle it.

![Superconducting linewidth of the H-doped sample against field at six temperatures](figures/sigma_sc_vs_H.png)

*What to look at: the maximum at 2–3 T is present up to 16 K and gone at 18 and 20 K. Redrawn by this review from values read off Fig. 2 and Fig. 3(b) of Khasanov et al., arXiv:2607.10348v1; quadrature subtraction applied; lines only join the points.*

#### I-2: The model fit does not carry the Zeeman interpretation (E-02, E-03, E-04)

- Ref. 11, cited for Hc2 = 75 T at x = 0.25, measured only x = 0.12 and 0.32; its value near 77 T belongs to x = 0.32 with Tc = 29.4 K [C-002].
- The paper says the upper critical fields were fixed to experimental values, but the fit adds Hc2,2 = 8 T without a source. That component alone makes the 3 T peak; the 75 T component has no maximum. It is also drawn above 8 T, beyond its own critical field.
- No single-component fit is shown, so its "failure" cannot be judged. No parameter has an uncertainty.

The model itself (Ref. 16) could not be opened, so the curves were not reproduced. The paper calls the model phenomenological, but then reads physical meaning into R. Showing the single-component fit, the expressions, and a fit with measured Hc2 would settle it.

#### I-3: Pauli effects are a hypothesis, not a shown cause (F-01)

An additional field-dependent broadening is shown. Its cause is not. The maximum is at H/Hc2 ≈ 0.04, where the Zeeman energy (0.17 meV) is about 5 % of a BCS-estimated gap scale (3.6 meV); the cited Zeeman examples are strongly Pauli-limited systems [C-006, C-007, C-008]. This comparison is an estimate by this review, not a calculation for this material. Field-induced magnetism, changes of vortex-lattice order, and a changing Knight-shift term were not tested. One cited work (Ref. 18) assigns the linewidth growth in CeCoIn5 to magnetism, not Zeeman currents [C-009].

#### I-4: One sample per dome (F-03)

The two samples differ clearly. Calling this a property of SC2 versus SC1 rests on one H-doped powder near the low-doping edge of SC2 and one F-doped powder. A second SC2 composition and an H-doped SC1 sample would test it.

## 4. Minor and cosmetic points

- The subtraction assumes unchanged normal-state broadening below Tc; it is not stated (C-03). The maximum survives other choices.
- Hc2 = 60 T comes from F-doped material with Tc of 25–28 K; the sample has Tc = 18.5 K (E-01).
- The Hc2(T) scaling of the peak position is asserted, not tested (D-03).
- The "Zeeman becomes dominant" reading has no separate evidence (F-02).
- Fig. 1(b,c) axis "χ/4π" should be 4πχ.
- No error bars are visible on σ; the supplement referred to is missing.

## 6. References

Iimura (Ref. 4) and Michal–Mineev (Ref. 20) support their use. Kawachi (Ref. 11) supports the dome contrast but not an x = 0.25 Hc2. Hunte and Kohama (Refs. 39, 40) support a value near 60 T for material that differs in Tc. Refs. 14, 15, 19 support in part (form factor or variance, other regimes). Ref. 18 does not support its use. Ref. 4 (Iimura) has a published correction that could not be opened. Ref. 16 and Ref. 17 were not read. All preprint versions; published versions were not opened.

## 7. Methods

The field and temperature coverage with a normal-state reference is sound. Gaps: no spectra, fit function or field-cooling protocol in the main text; unstated subtraction assumption; ridge line not tied to located maxima; model fit under-documented; no data statement and no supplement.

## 8. What would settle the open questions

1. σsc(H) cuts at 12–22 K on a finer grid with error bars, and the Fig. 3(f) line redrawn from them (smallest set for I-1).
2. The single-component fit, model expressions, free parameters and uncertainties, with Hc2 measured on these samples (I-2).
3. Spectra and Knight shift through the 3 T peak, and a zero-field or line-shape test for magnetism (I-3).
4. One or two further SC2 compositions (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: broadening below Tc in both samples | established |
| C-04: monotonic decrease in the F sample | established |
| C-05: maximum near 3 T in the H sample | established |
| D-01: maxima shift to lower field on warming | established |
| F-01: consistent with Pauli-paramagnetic contribution | established in part |
| F-03: SC2 response differs from SC1 | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | bulk superconductivity | 1 | Supported | | Medium |
| A-02 | Tc values | 1 | Supported | | High |
| A-03 | F and H phase diagrams agree | 1 | Supported | | High |
| A-04 | SC1 orbital, SC2 paramagnetic | 2 | Supported | | Medium |
| A-05 | Zeeman can give a maximum | 1 | Supported | | Medium |
| B-01 | field-dependent normal width | 1 | Supported | | High |
| B-02 | anisotropic Knight shift | 1 | Supported | | Medium |
| B-03 | Eq. (1) fits | 1 | Supported | | High |
| B-04 | common k | 2 | Supported | | Medium |
| C-01 | broadening below Tc | 1 | Supported | | High |
| C-02 | raw σ(4 K, H) | 2 | Supported | | High |
| C-03 | quadrature subtraction | 2 | Partially Supported | Minor | Medium |
| C-04 | F sample monotonic | 1 | Supported | | High |
| C-05 | H sample maximum | 2 | Supported | | High |
| D-01 | ridge shifts down | 2 | Supported | | Medium |
| D-02 | ridge disappears near Tc | 2 | Contradicted | Major | High |
| D-03 | shift follows Hc2(T) | 2 | Unsupported | Minor | Medium |
| D-04 | tied to superconducting state | 2 | Supported | | Medium |
| E-01 | single component for F | 2 | Partially Supported | Minor | Medium |
| E-02 | Hc2 from experiment | 2 | Partially Supported | Major | High |
| E-03 | single component fails for H | 2 | Unsupported | Major | Medium |
| E-04 | larger R, stronger Zeeman | 2 | Unsupported | Major | Medium |
| F-01 | Pauli-paramagnetic contribution | 2 | Partially Supported | Major | Medium |
| F-02 | peak marks Zeeman dominance | 2 | Unsupported | Minor | Medium |
| F-03 | SC2 differs from SC1 | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Iimura et al. 2012 | full_text | confirmed |
| C-002 | Kawachi et al. 2023 | full_text | confirmed |
| C-003 | Kohama et al. 2009 | full_text | confirmed |
| C-004 | Hunte et al. 2008 | full_text | confirmed |
| C-006 | Michal and Mineev 2010 | full_text | confirmed |
| C-007 | Ichioka and Machida 2007 | full_text | confirmed |
| C-008 | White et al. 2010 | full_text | confirmed |
| C-009 | Spehling et al. 2009 | full_text | confirmed |
| C-010 | Dalmas de Réotier and Yaouanc 2011 | metadata | unverified |
| C-011 | Brandt 2003 | full_text | confirmed |
| C-012 | Sonier, Brewer and Kiefl 2000 | metadata | unverified |
| C-013 | Bianchi et al. 2008 | metadata | unverified |

## Appendix C: Limits of this review

- The Supplemental Information was not supplied: spectra, fit details and sample preparation could not be assessed.
- Ref. 16, the model behind Eq. (4), was not read (no open copy found); the fits were not reproduced. C-012, a benchmark for two checklist items, was not opened.
- Sources were read as arXiv preprints.
- Plot values were read from rendered figures (about ±0.005 µs⁻¹); statistical errors are not shown in the paper.
- Core checklist cards carry their own benchmark sources, which were not re-verified here.
