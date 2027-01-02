# Review of "Evolution of the Saddle Point in Antimony Telluride Homologous Superlattices"

| | |
|---|---|
| Paper | arXiv:2604.21037v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports XRD, STS and ARPES on Sb2Te3 and (Sb2Te3)1(Sb2)n, n = 2-4, with scGW for n = 2, and claims a saddle point with a van Hove singularity at M that pz hybridization drives toward the Fermi level. What holds: long-period structures, gapless superlattice spectra, and an M-point ARPES band feature that is much closer to EF for n = 3 and 4 than for n = 2. The saddle itself is supported in part. The tunneling evidence for the singularity does not hold: the dotted "d2I/dV2" curves are inconsistent with the derivative of the dI/dV curves plotted with them, and dI/dV has no peak or shoulder at the quoted energies. The mechanism is not shown, because one composition was calculated and nothing was varied.

**In plain language.** The authors stack layers of two materials and look for a special point in the electrons' energy landscape that can make electrons act collectively. Photoemission pictures suggest something like it, and that it moves in the useful direction. The second, tunneling-based confirmation does not follow from the curves shown. The explanation of why it moves was not tested.

## 2. What the paper establishes

- Sb2Te3 shows a gap of about 0.2 eV (B-01), and no gap of that size remains for n = 2-4 (B-02).
- The long-period stacking is visible as (00l) reflections consistent with c = 17.6, 63.9 and 75.5 Å (A-01 and A-02, in part).
- ARPES was taken on an identified Te-rich termination (A-03), a sound choice that the core-level spectra support.
- For n = 2 the ARPES maps show saddle-like intensity at M near -0.25 eV (C-04, in part), and the M-point feature lies at about -0.095 and -0.065 eV for n = 3 and 4 (D-01, in part).
- The computed orbital character at Γ and M is as plotted (B-05, F-02); two hole pockets appear in measurement and calculation (C-01, C-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The tunneling evidence for the van Hove singularity does not follow from the spectra (E-01, E-02, E-03)

The derivative of the plotted dI/dV is negative or near zero at -0.19, -0.11 and -0.07 V with no maximum there beyond small ripples, while the dotted curves peak. The dI/dV curves are smooth at these energies. A two-dimensional van Hove singularity would appear as a peak in dI/dV [C-001], so even a correct d2I/dV2 maximum would not mark it. The agreement with ARPES (62 meV apart for n = 2, against a combined error of about 33 meV) and the STS trend rest on these maxima. Raw simultaneous harmonics with lock-in settings would resolve it.

![dI/dV from Fig. 5d-f, the dotted curve, and the numerical derivative of dI/dV](figures/fig5_sts_check.png)

*Compare the middle and bottom rows at the blue dotted lines (the STS energies of Fig. 5g). Redrawn from the vector paths of Fig. 5d-f of Shen et al., arXiv:2604.21037v1; the bottom row is this review's numerical derivative after 9-point smoothing on a 10 mV grid. Vertical scales are arbitrary.*

#### I-2: The hybridization mechanism is not tested (F-01, B-04)

Only n = 2 was calculated, so nothing computed depends on n, and no calculation removes or alters pz hybridization. At M the paper's own decomposition (Fig. S1) is mainly Te 5px with no visible Sb 5pz. Orbital weight near Γ likewise does not show what closes the gap. Calculations for n = 0, 2, 3, 4 with spin-orbit coupling and a hopping-suppressed control would test it.

### 3.2 Major

#### I-3: The saddle point is only partly demonstrated (C-04, C-05)

Fig. 3e,f support the geometry for n = 2. In Fig. 5a-c the two sides of M are not shown to be one band: a straight line fits each K-side set better than a parabola peaked at M and reaches M above the plotted M point by about 105, 19 and 35 meV. No line cuts are shown, and the origin of the point at M is not described.

#### I-4: Energies and K-M-K masses carry less than stated (D-01, D-03)

The n = 3 to 4 shift (30 meV) is within the ±31 meV error bars. The K-M-K masses come from unequal fit windows: the n = 3 and 4 parabolas stop near 0.03 Å-1. A 0.029 me parabola extended to the last n = 3 point (0.078 Å-1) would be 0.80 eV below M, against 0.31 eV measured.

#### I-5: The computed "DOS" cannot identify the singularity (C-07)

The paper takes the peak in Fig. 3c near -0.2 eV to correspond to the saddle. Fig. 3c is a sum along one k-path, so any flat segment of the path gives a peak, and the marked one is among several of similar or greater height. With E-01, no other evidence for a peak in the density of states is offered.

#### I-6: A singularity brought near EF is shown only in part (F-03)

ARPES brings a band feature to within about 0.1 eV of EF. No spectrum or zone-integrated DOS shows a maximum there; dI/dV is near its minimum at 0 V.

## 4. Minor and cosmetic points

- C-06: the calculated band is a flat-topped dome along K-M-K with a slight dip at M (Fig. S1, Fig. 3i): saddle-like only on a broad scale, which the paper's "flatter" caveat largely covers.
- B-06: the computed curve is lowest where the n = 2 dI/dV has its bump, and its sharp peaks are absent from dI/dV.
- F-04: no maximum of the DOS near EF is shown; dI/dV is near its minimum at 0 V.
- A-01: the (0114) label for the 1:4 peak at 28.47° does not fit c = 75.51 Å; no refinement is shown.
- A-02: only one (00l) per superlattice is in range, so the shrinking spacing is not visible.
- B-03: the positive-bias bump is absent for n = 3, as the paper notes.
- C-02: the measured Fermi map is three-fold; the computed one has six-fold symmetry imposed by construction, so it does not test the lattice symmetry.
- D-02: Γ-M masses depend on fit range and form.
- F-05: reference 13 names a series with m = 0-3; whether it studied three layers, against "limited to one or two layers", could not be checked (abstract only).
- F-06: neither cited source could be confirmed to predict the M-point saddle.
- F-07: reference 12 treats pure antimonene, not Sb2Te3 superlattices.
- From Methods Topic 5: the acknowledgments name the Advanced Light Source while the methods name SSRL; Fig. S5's legend labels both colours "Sb2Te3 Termination"; SI refers to FIG. 4(g) for Fig. 3(g); the Fig. 5 caption says (d)-(e) for d-f; reference 10 ends "an optional note".

## 6. References

Mohelsky et al. [C-003] (preprint) supports the gap comparison; the saddle prediction was not found in it. Ares et al. [C-004] (preprint) supports F-07 only in part. Johannsen et al. [C-002] (abstract only) supports the gap closing. Its title names m = 0-3, but which compositions were studied could not be read. Reference 10 [C-005] could not be accessed.

## 7. Methods

STS: lock-in settings, statistics, temperature and termination of Fig. 5 are missing, and the two harmonics disagree. ARPES: termination control and photon-energy selection are sound; extraction method, line cuts and a common fit window are missing. XRD: periods are consistent; refinement not shown. scGW: self-consistent GW with a published orbital decomposition; no stated spin-orbit coupling or convergence, one composition, a 0.6 eV shift. No data or code statement.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1 and 2):

1. Raw simultaneous dI/dV and d2I/dV2 with lock-in settings, from several identified terraces and crystals for each n.
2. scGW or DFT with spin-orbit coupling for n = 0, 2, 3, 4, with a zone-integrated DOS and a test that suppresses interlayer pz coupling.
3. ARPES line cuts through M along both directions, with the extraction method, a common fit window and uncertainties.
4. Repeated cleaves to size the n = 3 to 4 shift.
5. XRD refinement plots and corrected indices.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: gap closes in the superlattices | established |
| C-04: saddle point at M | established in part |
| D-01: saddle energy moves toward EF | established in part |
| E-01: d2I/dV2 maxima mark the van Hove singularity | contradicted |
| F-01: pz hybridization drives it toward EF | not established |
| F-03: a singularity brought near EF systematically | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | XRD indexing and space groups | 1 | Partially Supported | Minor | Medium |
| A-02 | Reflections shift and crowd with n | 1 | Partially Supported | Minor | High |
| A-03 | ARPES on QL termination | 1 | Supported | none | Medium |
| B-01 | Sb2Te3 gap 0.22 eV | 1 | Supported | none | Medium |
| B-02 | Gap closes in superlattices | 1 | Supported | none | Medium |
| B-03 | Extra states above EF | 2 | Partially Supported | Minor | Medium |
| B-04 | Gap closing from pz hybridization | 2 | Unsupported | Major | High |
| B-05 | Orbital character near 0.2 eV | 1 | Supported | none | Medium |
| B-06 | Computed DOS resembles dI/dV | 2 | Contradicted | Minor | Medium |
| C-01 | Two hole pockets | 1 | Supported | none | Medium |
| C-02 | Trigonal Fermi surfaces | 1 | Partially Supported | Minor | Medium |
| C-03 | Bulk and surface bands | 1 | Supported | none | Medium |
| C-04 | Saddle point at M | 2 | Partially Supported | Major | Medium |
| C-05 | Same saddle for n = 2-4 | 2 | Partially Supported | Major | Medium |
| C-06 | Calculation reproduces saddle | 2 | Partially Supported | Minor | Medium |
| C-07 | DOS peak from saddle | 2 | Unsupported | Major | High |
| D-01 | Saddle energy moves to EF | 2 | Partially Supported | Major | Medium |
| D-02 | Γ-M masses | 2 | Partially Supported | Minor | High |
| D-03 | K-M-K masses | 2 | Unsupported | Major | High |
| E-01 | d2I/dV2 marks the singularity | 2 | Contradicted | Critical | High |
| E-02 | STS and ARPES energies coincide | 2 | Partially Supported | Major | High |
| E-03 | STS singularity moves to EF | 2 | Unsupported | Major | High |
| F-01 | pz hybridization drives it to EF | 2 | Unsupported | Critical | High |
| F-02 | Te px density at M | 1 | Supported | none | Medium |
| F-03 | Singularity aligned with EF | 2 | Partially Supported | Major | Medium |
| F-04 | Enhanced DOS at EF | 2 | Unsupported | Minor | Medium |
| F-05 | Only one or two layers studied before | 2 | Cannot Evaluate | Minor | Low |
| F-06 | Saddle predicted in Sb2Te3 | 1 | Cannot Evaluate | Minor | Low |
| F-07 | Layering moves M valence band | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al., Nature Physics 6, 109 (2010), read as arXiv:0912.2102v1 | full_text | confirmed |
| C-002 | Johannsen et al., PRB 91, 201101 (2015) | abstract | confirmed |
| C-003 | Mohelsky et al., PRB 109, 165205 (2024), read as arXiv:2312.07402v2 | full_text | confirmed |
| C-004 | Ares et al., Appl. Mater. Today 24, 101132 (2021), read as arXiv:2107.11218v1 | full_text | confirmed |
| C-005 | Persson, Materials Project entry (2015) | none | unverified |
| C-006 | Poudeu and Kanatzidis, Chem. Commun. 2672 (2005) | none | removed |

## Appendix C: Limits of this review

- Reference 10 was not opened. Johannsen et al. was read as an abstract only (publisher refused; repository blocked by the network settings). Published versions of references 11 and 12 were not opened.
- Numbers from Fig. 5 come from its vector paths; calculated-band values come from raster images (Figs. 3b, S1), good to about 0.02 eV.
- Raw STS and ARPES data are not available, so how the dotted curves and extracted points were produced could not be checked.
- Background references without an identifier lookup were not checked.
