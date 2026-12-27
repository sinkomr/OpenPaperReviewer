# Review of "Modulations of the photoswitching performances of azobenzene-based molecular devices by the π-conjugated spacers"

| | |
|---|---|
| Paper | arXiv:2611.32611v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures conducting-AFM junctions of four azobenzene monolayers with different conjugated spacers, in two batches, and interprets the results with a single-level model and DFT. The switching itself is well shown: every molecule in both batches conducts more after visible or near-UV irradiation and less again after UV or heating, by factors of roughly 9 to 1000. The ranking of spacers is not established. The abstract's cis/trans ratio of about 10³ for the thiophene and phenylthiophene junctions is not what the tables give (about 100 and 400-600); the values near 10³ are cis over pristine. The two batches differ by factors of up to more than 100 and were irradiated differently. The fitted equality of the two electrode couplings follows from the form of the model.

**In plain language.** Light makes these molecular films conduct electricity much better, and that effect is real in the data shown. Which connecting piece in the molecule works best is not settled, because repeat samples disagree widely and some headline numbers compare different things. The explanation offered, a better contact with the top electrode, is possible but not demonstrated.

## 2. What the paper establishes

- Trans-to-cis irradiation raises the conductance of all four monolayers in both batches, and the current falls again on back irradiation or heating (B-01, B-02).
- In batch #2 the bithiophene film needed a larger light dose and reached a lower current than the others (C-03); AZ2's ratio of about 500 matches the tables (B-08).
- Within the single-level model, the HOMO level moves little compared with the change in current (D-01), and the fitted effective coupling is several to tens of times larger in the cis state (D-03, D-05).
- The calculated HOMO shift for AZ1 and AZ2 agrees in sense and rough size with the fits (E-01). The calculated transmission is higher for cis in AZ1-AZ3 (ratios 5, 3 and 18), a qualitative agreement (E-02); the ratios are one to two orders below batch #2, and AZ4 disagrees, as the paper says.
- Methods done well: many traces with full distributions, a second batch reported in full although it disagrees, measured light powers with a photon-dose axis, tabulated trace rejection, an explicit test of the assumed number of molecules, and a plain statement that current is only an indirect probe of isomer population.

## 3. Main problems

### 3.1 Critical

None. Each headline claim that fails as written survives in a narrower form.

### 3.2 Major

#### I-1: The cis/trans ratios and the ranking by spacer (B-03, B-04)

Tables 1 and 2 give batch #2 cis/trans ratios of about 100 for AZ1 (flagged by the paper as an underestimate), 425-625 for AZ3, 453-486 for AZ2 and about 1000 for AZ4. The "ca. 10³" quoted for AZ1 and AZ3 matches cis over pristine (1370-1673 and 805-875). Fig. 3b, titled cis/trans, plots the larger of the two ratios for each molecule. Compared like for like, AZ2 is clearly lowest only as cis over pristine, where the paper says its value is underestimated (it is also lowest in Fig. 3b, but there its cis/trans is set against others' cis over pristine); as cis/trans it is above AZ3 by zero-bias conductance and below it by current. Resolving it needs one ratio definition and complete back-switching.

#### I-2: Batch differences and the triple-bond conclusion (B-05, B-06, F-03)

The batches are described as behaving similarly and as measured with the same protocol. Their cis/trans ratios differ by factors of 3.6 to 116 and the order of spacers changes. Irradiation wavelengths and times differ: for example AZ2 got 30 min at 405 nm in batch #1 and 65 min in batch #2, and the batch #2 kinetics show little switching at 30 min. AZ4's ratio falls from 1000 to 8.6, but AZ2's falls from 486 to 8.7 and AZ1's cis/pristine ratio from 1673 to 36. Irreproducibility is therefore not shown to be a property of the triple bond. Several films per molecule under one protocol would decide it.

#### I-3: Switching kinetics (C-02, C-01)

Speed is ranked by the log-log slope of current against photon number. A slope is not a rate. AZ1 (3.97±0.41) and AZ3 (1.97±0.07) differ twofold on the paper's own measure, yet are called similar. In Fig. 4b their doses for half the log-current rise are about 4×10¹⁸ and 3×10¹⁸ photons, so what is shown is a comparable dose, at different wavelengths, on one film each. AZ2's slower response holds. A dose constant from a stated model, with isomer fraction measured, would settle it.

#### I-4: Where the coupling changes, and why (D-04, F-01, F-02, F-06)

In Eq. S4 the voltage drop is divided as Γ1/(Γ1+Γ2). Off resonance, I = N(8e²/h)Γ1Γ2 V / {[ε0+ηeV][ε0-(1-η)eV]} with η = Γ1/(Γ1+Γ2), which is odd in V only for η = 1/2. Symmetric curves therefore force Γ1 ≈ Γ2, and only the product is set by the size of the current. The joint increase of both couplings, read as interface feedback, comes from the model; the cited feedback study says individual couplings cannot be extracted [C-001]. It also means the fits cannot support a change at the top contact in particular. A shorter junction in the cis state would be absorbed into Γ; a related C-AFM study explained its switching that way [C-003]. The flat top ring comes from one calculated geometry per isomer and is a plausible, untested mechanism.

## 4. Minor and cosmetic points

- NMR listings for AZ1-AZ3 do not fit the structures and the AZ2 and AZ3 HRMS values miss by about 12 ppm (A-01).
- The area of a tilted molecule should be πd²/(4 cos θ), not π(d/cos θ)²/4; this gives 0.22-0.29 nm² (A-03).
- Compliance truncates at least the AZ1 cis distribution (A-04).
- The pristine ε0 range is 0.77-0.88 eV, not 0.77-0.81 (D-02).
- The finer ranking of AZ3 behind AZ1 and AZ4 rests on the same slopes and is not carried into the conclusions (C-01).
- The paper says GGA trends are correctly predicted and cites Darancet et al., whose preprint says GGA can give "even incorrect trends" [C-005] (E-05; published version not opened).
- A short-range power law in current does not show a broad spread of switching times (C-04).
- The AZ4 and AZ3 back-switching comparisons use one time point or different wavelengths (C-05, C-06). No data are shown for optical back-switching of AZ2 (C-07).
- Fig. S12 reads as a ratio near 0.4 for AZ4, not about 1 (E-04). The multiple-conformation explanation is not calculated (F-04).
- AZ2's 36 nA state is labelled 65 min (Figs. 1f, S11) and plotted at 130 min (Fig. 4).
- Fig. 5i and 6i say 325 nm for 20 min where Figs. 1i and 2i say 30 min; Fig. S9 captions 385-405 nm where panel (e) says 365 nm; SI section VI calls Fig. S6 "Figure S3".
- References 7 and 14 are the same article. The SI link on p. 17 is a placeholder.
- The monolayer paragraph does not say how the trimethylsilylethyl protecting group is removed.

## 6. References

[31] supports the general idea of interface feedback but states that individual couplings cannot be extracted. [28] supports GGA imprecision and contradicts the reassurance about trends (preprint read). [29] (abstract) supports cis being more conductive for some geometries; its quoted range of 1 to 77 could not be checked. [15] (abstract) reports a length-based explanation the paper does not discuss. [24] (abstract) supports the protecting-group chemistry. [16] (preprint) is as described. [18] and [30] could not be checked for the statements they are cited for.

## 7. Methods

Trace statistics are large and openly shown, but the independent unit is the film, with one or two per molecule and batch. Trace rejection is documented but clips some cis currents. Light dose is measured, but wavelengths differ between samples and no optical measure of isomer fraction is given. The single-level fit is written out and its dependence on N tested, but it cannot separate the two couplings. DFT uses one geometry per isomer. Data are available only on request.

## 8. What would settle the open questions

1. Three or more films per molecule, one irradiation protocol to saturation, one ratio definition, between-film spread. This with item 2 addresses I-1, I-2 and I-3; there are no Critical findings.
2. Optical measurement of the cis fraction against photon dose at stated wavelengths.
3. Film thickness in both states, and a change of tip metal or anchor to separate length, product coupling and contact location.
4. DFT over conformers and contact distances, with a level correction.
5. Corrected SI listings, XPS of the monolayers and deposited I-V data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: cis conducts more | established |
| B-03: AZ1, AZ3 cis/trans about 10³ | established in part |
| B-04: AZ2 ratio lower | established in part |
| B-08: AZ2 ratio about 500 | established |
| C-02: AZ1, AZ3 similar kinetics | established in part |
| C-03: AZ2 switches more slowly | established |
| D-01: HOMO level weakly affected | established |
| E-02: DFT qualitatively consistent | established |
| F-01: rise due to top-contact coupling | established in part |
| F-02: flat top ring explains coupling | established in part |
| F-03: triple bond causes irreproducibility | established in part |
| F-06: conductance set by interface coupling | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | characterization data for AZ1-AZ4 | 1 | Partially Supported | Minor | High |
| A-02 | thickness and tilt | 1 | Supported | none | High |
| A-03 | area per molecule formula | 1 | Contradicted | Minor | High |
| A-04 | trace rejection | 2 | Partially Supported | Minor | Medium |
| B-01 | cis conducts more | 2 | Supported | none | High |
| B-02 | reversibility | 2 | Supported | none | High |
| B-03 | AZ1 and AZ3 cis/trans of about 10³ | 2 | Partially Supported | Major | High |
| B-04 | AZ2 ratio lower | 2 | Partially Supported | Major | High |
| B-08 | AZ2 ratio about 500 | 2 | Supported | none | High |
| B-05 | batches behave alike | 2 | Contradicted | Major | High |
| B-06 | same protocol for both batches | 1 | Contradicted | Major | High |
| B-07 | AZ2 not yet switched at 7.6×10¹⁸ photons | 1 | Supported | none | Medium |
| C-01 | ranking by exponent | 2 | Unsupported | Minor | Medium |
| C-02 | AZ1 and AZ3 similar kinetics | 2 | Partially Supported | Major | Medium |
| C-03 | AZ2 slower | 2 | Supported | none | Medium |
| C-04 | power law implies broad time scales | 2 | Unsupported | Minor | Medium |
| C-05 | AZ4 fastest back-switching | 1 | Partially Supported | Minor | Medium |
| C-06 | AZ3 slowest back-switching | 2 | Partially Supported | Minor | High |
| C-07 | AZ2 back only thermally | 2 | Cannot Evaluate | Minor | High |
| D-01 | HOMO level weakly affected | 2 | Supported | none | Medium |
| D-02 | pristine ε0 range | 1 | Contradicted | Minor | High |
| D-03 | coupling up about a decade | 2 | Supported | none | Medium |
| D-04 | both couplings rise together | 2 | Unsupported | Major | High |
| D-05 | sensitivity to N | 1 | Supported | none | High |
| E-01 | calculated HOMO shift | 2 | Supported | none | Medium |
| E-02 | DFT qualitatively consistent | 2 | Supported | none | Medium |
| E-03 | cooperative effects offered as cause | 1 | Supported | none | Medium |
| E-05 | GGA trends correct | 2 | Contradicted | Minor | Medium |
| E-04 | AZ4 calculated ratio about 1 | 1 | Partially Supported | Minor | Medium |
| F-01 | current rise from top-electrode coupling | 2 | Partially Supported | Major | High |
| F-02 | flat top ring explains coupling | 2 | Partially Supported | Major | Medium |
| F-03 | triple bond causes irreproducibility | 2 | Partially Supported | Major | High |
| F-04 | many conformations as cause | 2 | Unsupported | Minor | Medium |
| F-05 | spacer effect little studied | 1 | Supported | none | Low |
| F-06 | conductance controlled by interface coupling | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Feng et al., JACS Au (2025), doi:10.1021/jacsau.4c01128 | full_text | confirmed |
| C-002 | Osella et al., J. Phys. Chem. C (2014), doi:10.1021/jp504582a | abstract | confirmed |
| C-003 | Mativetsky et al., J. Am. Chem. Soc. (2008), doi:10.1021/ja8018093 | abstract | confirmed |
| C-004 | Wu et al., ACS Nano (2024), doi:10.1021/acsnano.4c13010 | abstract | unverified |
| C-005 | Darancet et al., Nano Lett. (2012), doi:10.1021/nl3033137 | full_text | confirmed |
| C-006 | Pace et al., PNAS (2007), doi:10.1073/pnas.0703748104 | abstract | unverified |
| C-007 | Niebel et al., Chem. Commun. (2015), doi:10.1039/c5cc00600g | abstract | confirmed |
| C-008 | Smaali et al., ACS Nano (2010), doi:10.1021/nn100295x | full_text | confirmed |
| C-009 | Reus et al., J. Phys. Chem. C (2012), doi:10.1021/jp210445y | abstract | confirmed |
| C-010 | Bandara and Burdette, Chem. Soc. Rev. (2012), doi:10.1039/c1cs15179g | abstract | confirmed |
| C-011 | Magoga and Joachim, Phys. Rev. B (1999), doi:10.1103/PhysRevB.59.16011 | abstract | confirmed |

## Appendix C: Limits of this review

- Only abstracts were read for [15], [18], [24], [29], [30], Magoga and Joachim [25], Reus et al. and Bandara and Burdette. [28] and [16] were read as arXiv preprints; the Contradicted verdict on E-05 rests on the preprint of [28].
- [30]'s PubMed Central copy could not be retrieved (one link returned an HTML page, one a server error, and two hosts were refused by the session's network settings).
- Background references without identifiers were not checked.
- No raw I-V data or code were available. Values from plots were read by eye from rendered pages.
- The half-rise doses in I-3 are this review's reading of Fig. 4b, not a fitted quantity.
- The text layer of the PDF drops some ligatures; quotations were checked against page images where the automatic match failed.
- Effort level is the one the session reports.
