# Review of "Pressure dependence of electronic inhomogeneity and spin correlations in the organic superconductor β-(BEDT-TTF)2I3 probed by 13C NMR"

| | |
|---|---|
| Paper | arXiv:2612.32669v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses single-site 13C NMR on a β-(BEDT-TTF)2I3 crystal at ambient pressure and at 0.25, 0.45 and 1.2 GPa. The main observations stand: the line broadens strongly below about 165 K at ambient pressure, the broadening is largely removed by pressure, the Knight shift and (T1T)−1 under pressure behave like a Fermi liquid, and the Korringa factor falls with pressure. Two conclusions need narrowing. The Korringa factor at 1.2 GPa is 1.5 by the paper's own figure, not nearly unity (I-1). And the causal readings, that inhomogeneity lowers Tc and that antiferromagnetic correlations are tied to superconductivity, rest on shared trends with Tc values taken from the literature (I-2, I-3).

**In plain language.** The researchers used a magnetic probe to watch electrons in an organic superconductor as they squeezed it. Squeezing makes the electron environment more uniform and weakens a sign of magnetic interaction between electrons. The data show those changes well. They do not yet show that either one is what sets the temperature at which the material superconducts.

## 2. What the paper establishes

- Two inequivalent carbon signals and their angle dependence (A-05).
- At ambient pressure, strong orientation-dependent broadening and a T2−1 peak near 150 K (B-01, B-02), reasonably read as electronic inhomogeneity (B-05, B-06).
- Pressure removes most of the broadening (C-01, C-02, C-03).
- Under pressure Ks and (T1T)−1 are Fermi-liquid-like (D-03, D-04), with a Korringa factor well above 1 at 0.25 GPa that falls with pressure (E-02, E-05).
- Methods done well: site-selective enrichment to avoid the Pake doublet, a lead manometer, and comparison of bare and coated crystals and of shifts with and without the cell.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The Korringa factor at 1.2 GPa is 1.5, not nearly unity (E-03)

Fig. 8 plots 1.5, and recomputation from Figs. 6 and 7 with the stated F = 1.6 gives 1.50. By the paper's own criterion, correlations of antiferromagnetic type remain at 1.2 GPa. F has no uncertainty (the central tensor values give 1.4 and 1.75 for the two sites, E-01) and the tensor errors are large, so the distance from unity is not settled either way. The abstract's 'approaches unity' is fair; the Summary's 'nearly unity' is stronger than the plotted value. Saying that K falls to about 1.5, or giving an uncertainty on K that reaches 1, would resolve it. Superconductivity at 1.2 GPa was not tested.

![Fig. 8: the high-Tc points end at 1.5](figures/fig8.png)

*The rightmost red square sits at 1.5 on an axis starting at 1. From Fig. 8 of Kumagai et al., arXiv:2612.32669v1; cropped.*

#### I-2: A causal effect of inhomogeneity on Tc is not tested (C-05)

Pressure changes the broadening and, by the literature, Tc, but also much else. A cited specific-heat study attributes the low Tc to a density-of-states loss below 22 K [C-004], and the paper's ambient Knight shift does drop there. States prepared at ambient pressure, with line width, Ks and Tc measured on one crystal, would separate the two.

#### I-3: The link between spin correlations and superconductivity rests on a shared trend (E-06)

K and literature Tc both fall with pressure over three points. An earlier proton study reports that the density of states also falls with pressure [C-008], which would lower Tc without any role for spin fluctuations; the paper's own Ks also falls, from about 320 to 275 ppm between 0.25 and 1.2 GPa. K is 1.5 where Tc is taken to vanish. Tc and K on the same crystal at more pressures, compared with the change in Ks, would test the link.

## 4. Minor and cosmetic points

- Fig. 4(a) peak positions are about 90 ppm above Figs. 2(b) and 3(b) (A-06).
- The site-B tensor gives 399 ppm along x where the data show 448 ppm; rotations disagree along c* (A-07).
- F = 1.6 lacks an uncertainty and x is not a principal axis of the quoted tensors (E-01).
- Fig. 8 plots the coated crystal as a high-Tc point at 0.12 GPa with no explanation, although its line is still broad (C-04).
- The T2 anisotropy does not exclude direct dipolar relaxation (B-04).
- "Demonstrate" and "establishes" overstate the superstructure and ethylene links (B-07, B-08).
- The earlier 13C study already proposed an electronic origin for the broadening, which the introduction does not say (A-04).
- The Fermi-surface inference has no separate support (E-07).
- Eq. (11) has 2π/T2 where a Lorentzian width in angular frequency is 2/T2.
- No data availability statement; fit functions, recovery curves and error-bar definitions are absent.

## 6. References

Refs. [7], [11], [13] and [25] support their use as far as their abstracts go. [12], [14] and [23] support theirs in part ([14]'s abstract does not give the direction of the pressure dependence). [15] and [22] could not be read, so the κ-NCS values of Fig. 8 and χs are unchecked. An uncited 1H NMR study of this compound under pressure [C-008] bears on E-06.

## 7. Methods

Line-width contrasts are large and robust. Relaxation fits are not shown. The hyperfine analysis is standard but has site-B inconsistencies and no uncertainty carried into F or K. The sample state under pressure is inferred from the literature, not checked.

## 8. What would settle the open questions

1. Uncertainty on F and K, with the principal values used (I-1).
2. Tc of the same crystal in each condition, including the coated one (I-2, I-3, C-04). Items 1 and 2 are the smallest set for the headline issues, with item 3 for I-2.
3. States prepared at ambient pressure by annealing, to vary disorder without pressure (I-2).
4. Corrected Fig. 4(a) axis and a joint tensor fit with residuals.
5. Recovery and decay curves; deuterated-crystal T2.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: broadening below the superstructure onset | established |
| B-02: orientation-dependent T2 peak | established |
| B-06: electronic inhomogeneity in low-Tc state | established |
| C-02: pressure suppresses broadening | established |
| C-03: high-Tc state less inhomogeneous | established |
| C-05: inhomogeneity contributes to lower Tc | established in part |
| D-03: Fermi-liquid behaviour under pressure | established |
| E-02: Korringa factor falls with pressure | established |
| E-03: Korringa factor nearly unity at 1.2 GPa | established in part |
| E-05: SC emerges from correlated Fermi liquid | established |
| E-06: SC linked to antiferromagnetic correlations | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Established; [8] describes it as the first ambient-pressure S-based derivative. | 1 | Supported | none | Medium |
| A-02 | Ref. [7]'s abstract gives these values. | 1 | Supported | none | Medium |
| A-03 | Ref. [11]'s abstract reports the satellites absent. | 1 | Supported | none | Medium |
| A-04 | Ref. [12] already attributed the broadening to a spatial spin distribution; this is not said. | 2 | Partially Supported | Minor | Medium |
| A-05 | Two resolved peaks, angle dependence in Fig. 3. | 1 | Supported | none | High |
| A-06 | Fig. 4(a) shift axis is about 90 ppm off the other figures. | 1 | Partially Supported | Minor | High |
| A-07 | Site-B tensor does not reproduce the site-B data of Fig. 3(b). | 2 | Partially Supported | Minor | Medium |
| B-01 | Width rises from about 2 to 10 kHz below about 165 K. | 2 | Supported | none | High |
| B-02 | Peak of about 11 kHz for x, under 4 kHz for y. | 2 | Supported | none | High |
| B-03 | A hedged, conventional reading of a T2 peak. | 2 | Supported | none | Medium |
| B-04 | Direct proton–carbon dipolar coupling is also anisotropic and is not excluded. | 2 | Partially Supported | Minor | Medium |
| B-05 | Much larger width along the large-coupling axis; hedged wording. | 2 | Supported | none | Medium |
| B-06 | Hedged conclusion consistent with anisotropic broadening and earlier work. | 2 | Supported | none | Medium |
| B-07 | Coincidence in temperature suggests this; it does not demonstrate it. | 2 | Partially Supported | Minor | Medium |
| B-08 | The study does not observe the superlattice or isolate the ethylene groups. | 2 | Partially Supported | Minor | Medium |
| C-01 | Visible directly in the spectra. | 1 | Supported | none | High |
| C-02 | Low-temperature width falls from about 11 kHz to 2.5–4 kHz. | 2 | Supported | none | High |
| C-03 | Narrow lines at pressures where the literature places the high-Tc state. | 2 | Supported | none | Medium |
| C-04 | Plausible, but Fig. 8 turns it into a 0.12 GPa high-Tc point with no stated basis. | 2 | Partially Supported | Minor | Medium |
| C-05 | The data show association; a causal effect on Tc is not tested and an alternative is not discussed. | 2 | Partially Supported | Major | Medium |
| D-01 | A modest but visible change of slope. | 2 | Supported | none | Medium |
| D-02 | Ambient Ks falls by about 60 ppm below 30 K. | 2 | Supported | none | High |
| D-03 | Both quantities are nearly constant at low temperature under pressure. | 2 | Supported | none | High |
| D-04 | Flat within the scatter. | 2 | Supported | none | Medium |
| D-05 | Flat T1T contrasts with the reported low-temperature rise in (TMTSF)2PF6; hedged. | 2 | Supported | none | Medium |
| E-01 | Central tensor values give a site mean of 1.57; the missing uncertainty is noted under E-03. | 2 | Supported | none | Medium |
| E-02 | K goes 3.1, 2.6, 1.5 across the three pressures. | 2 | Supported | none | High |
| E-03 | The 1.2 GPa value is 1.5, not nearly unity. | 2 | Partially Supported | Major | Medium |
| E-04 | Both series fall in Fig. 8; [14]'s abstract reports a pressure-dependent κ Korringa factor, not its direction. | 2 | Supported | none | Medium |
| E-05 | At 0.25 GPa the metal is Fermi-liquid-like with K near 3. | 2 | Supported | none | Medium |
| E-06 | A shared downward trend at three pressures does not single out spin correlations. | 2 | Partially Supported | Major | Medium |
| E-07 | NMR here does not resolve Fermi-surface sheets. | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Vainrub et al., PRL 69, 3116 (1992), https://api.openalex.org/works/doi:10.1103/physrevlett.69.3116 | abstract | confirmed |
| C-002 | Murata et al., JPSJ 54, 2084 (1985), https://api.openalex.org/works/doi:10.1143/jpsj.54.2084 | abstract | confirmed |
| C-003 | Schultz et al., PRB 33, 7823 (1986), https://api.openalex.org/works/doi:10.1103/physrevb.33.7823 | abstract | confirmed |
| C-004 | Fortune et al., PRL 68, 2933 (1992), https://api.openalex.org/works/doi:10.1103/physrevlett.68.2933 | abstract | confirmed |
| C-005 | Itaya et al., PRL 102, 227003 (2009), https://api.openalex.org/works/doi:10.1103/physrevlett.102.227003 | abstract | corrected |
| C-006 | Kimura et al., PRB 84, 045123 (2011), https://api.openalex.org/works/doi:10.1103/physrevb.84.045123 | abstract | confirmed |
| C-007 | Kuwata et al., PRB 83, 144505 (2011), https://api.openalex.org/works/doi:10.1103/physrevb.83.144505 | abstract | confirmed |
| C-008 | Kato et al., Physica B 194–196, 1993 (1994), doi:10.1016/0921-4526(94)91496-6, https://www.osti.gov/etdeweb/biblio/7276259 | abstract | confirmed |
| C-009 | Emge et al., PRB 30, 6780 (1984), https://api.openalex.org/works/doi:10.1103/physrevb.30.6780 | abstract | confirmed |
| C-010 | Kawamoto et al., PRB 52, 15522 (1995), https://api.openalex.org/works/doi:10.1103/physrevb.52.15522 | abstract | unverified |
| C-011 | Saito and Kawamoto, SSNMR 73, 22 (2016), doi:10.1016/j.ssnmr.2015.12.001 | metadata | unverified |
| C-012 | Miyagawa et al., Synth. Met. 85, 1537 (1997), doi:10.1016/s0379-6779(97)80337-2 | metadata | unverified |
| C-013 | Yagubskii et al., JETP Lett. 39, 12 (1984) | none | unverified |
| C-014 | Mori et al., Chem. Lett. 13, 957 (1984), doi:10.1246/cl.1984.957 | metadata | unverified |
| C-015 | JCGM 100:2008, doi:10.59161/JCGM100-2008E | none | unverified |
| C-016 | Nogami et al., Synth. Met. 16, 367 (1986), doi:10.1016/0379-6779(86)90173-6 | metadata | unverified |
| C-017 | Ravy et al., PRB 38, 4469 (1988), doi:10.1103/physrevb.38.4469 | metadata | unverified |
| C-018 | Kawai and Kawamoto, JPSJ 78, 074711 (2009), doi:10.1143/jpsj.78.074711 | metadata | unverified |

## Appendix C: Limits of this review

No full text of any cited source was obtained: publisher and repository hosts were blocked or not reached, so outside sources were read as abstracts only, or not at all ([15], [22]). [4] was not looked up and [17]'s record lookup failed. Values read from figures carry reading errors of a few ppm or a few percent. No raw data were available. The Korringa form-factor formula was not checked against its source.
