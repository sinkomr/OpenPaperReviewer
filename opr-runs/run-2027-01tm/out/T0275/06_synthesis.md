# Review of "Strain patterning of flexomagnetism"

| | |
|---|---|
| Paper | arXiv:2602.23494v1 |
| Notices on the paper | none found (arXiv listing; published version's Europe PMC record) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

v1 contains no supplementary material. Where the review uses a supplement, it is that of the later published version (Science Advances, doi:10.1126/sciadv.aeg7141), which may differ from what v1 intended.

## 1. Summary

The paper implants He through a stripe mask into 20 nm GdAuGe films to write a periodic out-of-plane strain, and reports that the resulting transverse strain gradients induce ferromagnetism up to about 318 K, confirmed as flexomagnetic by magnetic force microscopy (MFM). The strain patterning itself is clearly shown, as are a weak excess moment in one patterned film and an alternating, field-dependent MFM contrast at the stripe edges at 20 K. The attribution to the strain gradient is not established. The magnetic comparison is one patterned film against one uniform film that is not shown to have gone through the same lithography, nothing is scaled with the gradient or the stripe geometry, and the M(H) panels disagree by about a factor of ten with the M(T) panel and with the Curie law for Gd3+. The paper's own symmetry analysis also forbids the linear coupling that the MFM alternation would suggest.

**In plain language.** The authors made stripes of stretched and unstretched crystal in a very thin film, and that part works. They then saw a faint magnetic signal and a striped pattern in a magnetic microscope. The tests done do not yet show that the stretching gradient causes the signal, and some of the plotted magnetisation values do not agree with each other.

## 2. What the paper establishes

- A masked He implantation writes a periodic eps_zz pattern of about 2 %, mapped directly by nanobeam diffraction (C-01), building on established He strain doping (B-01). The elastic model gives a strain step about 20 nm wide (C-06).
- Uniformly dosed films keep a low-temperature cusp near 7.5 to 8.5 K and show no ferromagnetic excess up to 4.3 % strain (B-05; the multi-strain data are in the published supplement).
- One patterned film has a small excess moment, about 0.004 mu_B/f.u. at 100 Oe, persisting to about 320 K, which the uniform film lacks (D-01). The uniform film's M(H) is linear without resolvable coercivity (D-06).
- At 20 K, MFM shows peaks and valleys of about +/-0.4 Hz at 7 T alternating at successive stripe edges (E-02), with small, flat signals inside the stripes (E-05). This is a clear observation over many periods.
- The 6mm symmetry analysis is correct: only a shear gradient can change chi_zz linearly (F-01).
- Background statements on gradients and on GdAuGe's antiferromagnetism hold (A-01, A-03, A-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The ferromagnetic signal is not shown to come from the strain gradient (D-02, F-06, F-07, D-08)

The patterned and uniform films differ in more than the gradient. The patterned film went through photolithography and still carries resist (Fig. 5a); the text describes no lithography for the uniform film. Implantation through a mask can also add defects or recoiled material at stripe edges. The signal is small: about 0.004 mu_B/f.u. at 100 Oe. For an assumed 4 x 4 mm, 20 nm film (area not stated) this is about 2x10^-7 emu, comparable to about 1 ng of iron (the only film size given is a ~1.5 mm length for the diffraction sample, and a smaller film means a smaller moment); trace contamination and processing artefacts are known sources of weak room-temperature signals [C-016]. This does not show that the signal is contamination, and an iron particle alone would not explain a 318 K onset; it shows that a matched control is needed. The best reply is the MFM contrast that follows the stripe edges, which stray particles would not; but it is seen at 20 K in field and does not tie the 318 K moment to the edges (I-2). No second film, stripe period or dose shows the moment following the design. **Resolve with:** a film given the same lithography but no gradient, and two or more stripe periods with moment proportional to boundary length.

#### I-2: MFM does not confirm flexomagnetism (E-09, E-01, E-08, E-10, E-07)

The alternating contrast is real, but: it is measured at 20 K, far below the 318 K onset; there is no boundary contrast at 0 T although SQUID reports remanence; it grows up to 7 T, which suggests an induced response more than a ferromagnet; only one gradient size exists, so linearity in the gradient is untested; the paper's Eq. 4 forbids a linear chi_zz response to d eps_zz/dx; and the diffraction and MFM maps are matched by mask period, not co-registered. The MuMax3 calculation takes the observed alternating pattern as its input (Eq. 12), with a lift of 1 um instead of 300 nm and magnetisations of up to 3x10^6 A/m, where full Gd3+ saturation from the paper's lattice constants is 1.02x10^6 A/m. It therefore cannot test the origin. **Resolve with:** temperature series through 318 K, edge signal against gradient size, a processed non-gradient reference, and a forward model with independent inputs compared in Hz.

### 3.2 Major

#### I-3: Magnetisation scales and anisotropy in Fig. 4 are not self-consistent (D-03, D-04, D-10, D-11)

At 150 K the patterned film's field-cooled moment at 100 Oe is 0.0054 mu_B/f.u. (Fig. 4a), while its remanence is 0.044 (Fig. 4b). The uniform film reads 0.10 mu_B at 0.1 T (Fig. 4b), but free Gd3+ gives M = mu_eff^2 mu_B B/(3 k_B T) = 0.0094 mu_B [C-015], and Fig. 4a agrees with the small value. In Fig. 4c, H||y is below and H||z is eight times above the isotropic paramagnetic value at 2 T, although most of the film is far from any boundary. A normalisation or background problem is the obvious candidate; the data cannot say which. The easy-axis and domain statements rest on these curves, and no domains are imaged. **Resolve with:** raw moments in emu, film dimensions, subtraction curves, and control loops in all three geometries.

![Fig. 4a and 4b of the paper side by side](figures/fig4ab_scale.png)

*Compare the red curves at 150 K: about 0.005 mu_B/f.u. at 0.01 T in panel a, against a remanence of about 0.04 in panel b. From Fig. 4 of Samanta et al., arXiv:2602.23494v1; CC BY 4.0; cropped to panels a and b.*

#### I-4: The 10^6 m^-1 gradient is a model value, not a measurement (C-08; minor: C-05, D-07)

The measured boundary signal is bimodal: two lattice constants (about 2 % and 0.4 %) exchange intensity over a few hundred nm. The 750 nm ramp is their average, not a resolved gradient; 10^6 m^-1 is the model value, and the measured figure is 2.7x10^4 m^-1. The paper gives both as bounds on p. 4, but its introduction states 10^6 m^-1 as generated. Relatedly, if the ferromagnetism were confined to the modelled 20 nm, two edges per 10 um period fill 0.4 % of the film and the quoted 0.2 mu_B average would need 50 mu_B per Gd, above the 7 mu_B limit. **Resolve with:** a probe-deconvolved or TEM strain profile and a quantitative stray-field map.

#### I-5: Shear is dismissed on a plane where it must vanish (C-07; minor: F-05)

Fig. 3f is drawn at mid-thickness of a model that is mirror symmetric about that plane, so eps_zx is zero there by construction. Shear is the one channel the symmetry analysis allows, so its size elsewhere in the real, substrate-supported film matters. The 4f-5d mechanism is also asserted with no calculation or spectroscopy, though p. 7 places a microscopic description outside the paper's scope. **Resolve with:** eps_zx(x, z) with substrate and implant-depth profile; element-specific spectroscopy and exchange calculations.

## 4. Minor and cosmetic points

- A-02: at least ref 10 and ref 18 give gradients of 2.5 to 3.6x10^5 m^-1, below the 10^6 to 10^8 range.
- B-02, C-03: fringes show interface quality and order, not absence of defects or atomic smoothness.
- B-03, B-04: the c strain is not linear in dose (4.3 % end value holds); eps_xx reaches about -0.95 % at one dose.
- B-06, B-07: the DFT margin nearly vanishes at 10 % (one AFM state); no biaxial result is shown (Cannot Evaluate). The published Methods describe a different DFT setup from v1's.
- C-02, C-04: wafer-scale reproducibility and isolation of a single gradient component are not demonstrated.
- C-09: by the paper's own numbers the gradient is not at the upper end of other platforms.
- D-05: remanence reads 0.044, not 0.06 mu_B. D-09: the caption's "only along x" conflicts with the H||z loop in the inset and text.
- D-12: the cited GdAuGe precedent is an antiferromagnetic to ferri/ferromagnetic change at 2 K. D-13: the large RKKY shifts cited are in another system.
- E-03, E-04, E-06: no reference structure for the edge-contrast shape; the peak is not linear in field; the simulated broadening is set by chosen inputs.
- F-02, F-03, F-04: the symmetry-counting remark lacks a baseline; the symmetry-breaking suggestion is speculative; uniform strain keeps the ground state but changes exchange energies.
- Presentation (methods Topic 6): Fig. 5h lacks a unit and cites Fig. 3(b); Fig. 3 caption order; Eq. 11 "permittivity"; unresolved "??" references.

## 6. References

Refs 24, 26, 27, 37 support their uses. Refs 10 and 18 support strain-gradient magnetism in bent membranes, but ref 18 not a paramagnetic-to-ferromagnetic change in GdAuGe, and their gradients are below the range cited. Ref 40 gives background symmetry theory. Refs 29, 30, 31 and 36 could not be read well enough (abstract or record only). Ref 25 has no DOI in the list and was not checked.

## 7. Methods

Sound: graded-dose diffraction, a direct nanobeam map of the stripe pattern, uniform-dose controls for the effect of strain alone, and a full MFM field series. Gaps: magnetometry scale and processing controls; diffraction resolution at edges; single-temperature MFM without a reference; models whose boundary conditions or inputs decide the result; one film per condition, no uncertainties, no numerical data.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 to 3.

1. Magnetometry on a processed film without a gradient, and on patterns with at least two periods and two doses.
2. Raw moments, film dimensions and subtraction curves for Fig. 4, with M(H) above 340 K.
3. MFM from 20 K to above 318 K, including zero field after saturation, with a processed reference.
4. Probe-deconvolved or TEM strain profile of one edge.
5. Quantitative stray-field imaging (NV or scanning SQUID) of an edge.
6. Forward model from strain (including eps_zx) to MFM signal in Hz.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: He patterning writes transverse strain gradients | established |
| B-05: uniform strain keeps the antiferromagnetic state | established |
| D-01: patterned film has a ferromagnetic-like M(T) excess to about 318 K | established (one film) |
| D-02: the gradient induces near-room-temperature ferromagnetism | not established |
| D-03: hysteretic, nonlinear M(H) | established in part |
| E-01: MFM response localised at the edges | established in part |
| E-02: alternating peaks and valleys | established |
| E-08: spatial correlation with largest gradient | established in part |
| E-09: flexomagnetic response confirmed | not established |
| F-06: gradient-induced magnetic phase transition | not established |
| F-07: robust, deterministic flexomagnetic route | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | gradients break inversion | 1 | Supported | none | High |
| A-02 | bending gradient range | 1 | Partially Supported | Minor | Medium |
| A-03 | bending mixes components | 1 | Supported | none | High |
| A-04 | GdAuGe ground state | 1 | Supported | none | High |
| B-01 | He gives c-axis strain | 1 | Supported | none | High |
| B-02 | fringes and damage | 1 | Partially Supported | Minor | High |
| B-03 | c strain versus dose | 1 | Partially Supported | Minor | High |
| B-04 | a nearly constant | 1 | Partially Supported | Minor | High |
| B-05 | uniform strain keeps AFM | 2 | Supported | none | Medium |
| B-06 | DFT uniaxial | 2 | Partially Supported | Minor | Medium |
| B-07 | DFT biaxial | 2 | Cannot Evaluate | Minor | High |
| C-01 | strain patterning | 2 | Supported | none | High |
| C-02 | wafer-scale and reproducible | 2 | Unsupported | Minor | High |
| C-03 | crystallinity after patterning | 1 | Partially Supported | Minor | Medium |
| C-04 | single gradient component | 2 | Partially Supported | Minor | Medium |
| C-05 | 750 nm effective gradient | 2 | Partially Supported | Minor | Medium |
| C-06 | simulated relaxation length | 1 | Supported | none | Medium |
| C-07 | shear strain negligible | 2 | Unsupported | Major | High |
| C-08 | gradient of order 1e6 | 2 | Unsupported | Major | High |
| C-09 | upper end of platforms | 2 | Contradicted | Minor | High |
| D-01 | M(T) excess to 318 K | 2 | Supported | none | Medium |
| D-02 | gradients induce ferromagnetism | 3 | Unsupported | Critical | Medium |
| D-03 | hysteresis at 150 K | 2 | Partially Supported | Major | Medium |
| D-04 | 0.2 muB at 0.1 T | 2 | Contradicted | Major | High |
| D-05 | remanence value | 1 | Contradicted | Minor | High |
| D-06 | uniform film linear | 1 | Supported | none | High |
| D-07 | local moment larger | 2 | Unsupported | Minor | High |
| D-08 | defects excluded | 3 | Unsupported | Major | High |
| D-09 | loop only along x | 1 | Contradicted | Minor | High |
| D-10 | field-direction anisotropy | 2 | Unsupported | Major | Medium |
| D-11 | easy axis and domains | 3 | Unsupported | Major | High |
| D-12 | prior PM-to-FM reports | 2 | Partially Supported | Minor | High |
| D-13 | large RKKY shifts | 2 | Partially Supported | Minor | Medium |
| E-01 | response at boundaries | 3 | Partially Supported | Major | Medium |
| E-02 | alternating peaks and valleys | 2 | Supported | none | High |
| E-03 | unlike steps and walls | 2 | Partially Supported | Minor | Medium |
| E-04 | linear field dependence | 1 | Partially Supported | Minor | High |
| E-05 | stripe interiors | 1 | Supported | none | Medium |
| E-06 | broadening reproduced | 1 | Unsupported | Minor | High |
| E-07 | simulation validates origin | 3 | Unsupported | Major | High |
| E-08 | spatial correlation | 3 | Partially Supported | Major | High |
| E-09 | flexomagnetism confirmed | 3 | Unsupported | Critical | Medium |
| E-10 | linear odd contribution | 3 | Unsupported | Major | High |
| F-01 | only shear allowed | 2 | Supported | none | High |
| F-02 | rank-5 more permissive | 1 | Unsupported | Minor | Medium |
| F-03 | symmetry breaking cause | 3 | Unsupported | Minor | High |
| F-04 | exchange unaltered by strain | 2 | Partially Supported | Minor | Medium |
| F-05 | 4f-5d mechanism | 3 | Unsupported | Minor | High |
| F-06 | induced phase transition | 3 | Unsupported | Critical | Medium |
| F-07 | deterministic route | 3 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | LaDuca et al. (ref 18), arXiv:2406.05589 | full_text | confirmed |
| C-002 | Du et al. (ref 10), arXiv:2006.10100 | full_text | confirmed |
| C-003 | Ram et al. (ref 26), arXiv:2312.10352 | full_text | confirmed |
| C-004 | Kurumaji et al. (ref 27) | full_text | confirmed |
| C-005 | Guo et al. (ref 24), arXiv:1506.08659 | full_text | confirmed |
| C-006 | Sass et al. (ref 37), arXiv:1910.06488 | full_text | confirmed |
| C-007 | Eliseev et al. (ref 40), arXiv:1103.5206 | full_text | confirmed |
| C-008 | Tseng et al. (ref 31) | abstract | confirmed |
| C-009 | Park et al. (ref 36) | abstract | confirmed |
| C-010 | Lukashev and Sabirianov (ref 39) | abstract | confirmed |
| C-011 | Shen et al. (ref 30) | abstract | unverified |
| C-012 | Tang et al. (ref 29) | metadata | unverified |
| C-013 | Samanta et al., published article, Sci. Adv. (2026) | full_text | confirmed |
| C-014 | Samanta et al., published supplement | full_text | confirmed |
| C-015 | Mugiraneza and Hallas, Commun. Phys. 5, 95 (2022) | full_text | confirmed |
| C-016 | Garcia et al., J. Appl. Phys. 105, 013925 (2009) | full_text | confirmed |
| C-017 | Kazakova et al., J. Appl. Phys. 125, 060901 (2019) | abstract | confirmed |

## Appendix C: Limits of this review

- v1 has no supplement; the published version's supplement was used, and its DFT setup differs from v1's Methods.
- The publisher's page refused automated access; published text and supplement were read from Europe PMC and the PMC open-access bucket.
- Refs 29 and 30 are unverified, refs 31, 36, 39 and C-017 were read as abstracts, and preprints stand in for published versions of refs 10, 18, 24, 26, 37, 40.
- Values read from plots carry the stated reading uncertainties. No numerical data were available; film area and volume are not stated.
- The contamination estimate assumes a film area and is an order-of-magnitude illustration.
- No human has checked this review.
