# Review of "Weyl points enabling significant enhancement of thermoelectric performance in an antiferromagnetic van der Waals metal GdTe3"

| | |
|---|---|
| Paper | arXiv:2604.03975v1 |
| Notices on the paper | none found on the arXiv listing or the Crossref record of doi:10.1016/j.scib.2026.04.001; the publisher page could not be read |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a 13.5 T field raises the thermopower of GdTe3 at 20 K from about 3 to 25 µV/K and the power factor from about 1.9 to 18.8 mW m⁻¹K⁻², and attributes this to Weyl points created by the field. The measured enhancement is shown clearly and its numbers agree between figures. The attribution is not established: the calculated Berry-curvature feature sits 0.13 eV from the Fermi level, about 75 kT at 20 K; conventional multiband magnetotransport is not tested; and the plotted fit that separates a "Weyl" part is not consistent with the resistivity implied by the paper's own data. The record claim for metals is contradicted by an earlier report of 34 mW m⁻¹K⁻² in NiAu alloys. The Supplementary material was not available.

**In plain language.** Putting this crystal in a strong magnet at very low temperature makes it turn temperature differences into voltage much better than without the magnet. That is measured. The explanation offered, a special kind of electronic state called Weyl points, has not been shown. It is also not a record among metals.

## 2. What the paper establishes

- A large field-induced rise of thermopower and power factor in GdTe3 between about 10 and 50 K: S 25.2 µV/K and PF 18.8 mW m⁻¹K⁻² at 20 K and 13.5 T (B-01), field ratios up to about 875 % and 1075 % at 15 K (B-03), and absolute gains of 22 µV/K and 16,970 µW m⁻¹K⁻² (B-06). No uncertainties or sample count are given.
- The enhancement is modest above 100 K (B-08).
- Thermal conductivity at 20 K falls from about 58 to 40 W m⁻¹K⁻¹ in field (B-09, B-10), and zT reaches about 0.0098 (B-11).
- The Wiedemann-Franz law is not obeyed at 20 K: the paper's zero-field numbers give κ/(σT) of at most 0.6 L0 (F-02).
- The mobility is of order 0.1 m²/Vs (A-05); the magnetic ordering near 12 K agrees with earlier work (A-02); canting of the moments lifts band degeneracy in the calculation (D-02, D-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The enhancement is not shown to come from Weyl points (E-01, E-02, G-01)

- **Energy.** Fig. 2e and 2f evaluate dΩxy/dE at μ = −0.13 eV, and the node marked in Fig. 2d is near −0.11 eV. Thermopower in a metal is set by states within a few kT of the Fermi level, and kT at 20 K is 1.7 meV. At the Fermi level the plotted value is about −20, against 123 at −0.13 eV. No shift of the sample's Fermi level is argued.
- **Link.** S_Weyl ∝ dΩ/dE is not derived in the main text. Berry curvature gives a transverse thermoelectric conductivity [C-006]; it reaches the longitudinal S only through the Hall terms, which the main text does not calculate. The paper refers the model to Note S6, which was not available, so the relation itself cannot be judged (E-02, Major).
- **Conventional explanation.** S(13.5 T)/S(0) falls from about 8.3 at 20 K to 2.4 at 50 K and 1.2 at 100 K as the electron mobility falls from 0.34 to 0.12 and 0.05 m²/Vs, as expected if orbital magnetotransport of mobile carriers matters. This is not the whole story: the ratio at 3 K is only about 2.7 at similar mobility. Neither a multiband calculation, phonon drag nor magnetic scattering is tested.
- **Regime.** The largest effect is above the Néel temperature of 12 K, while the argument is written for a canted antiferromagnet. The abstract of ref. [8] places the trivial-to-Weyl transition above about 20 T [C-002]; the measurements stop at 13.5 T.
- **Novelty.** Thermopower with field-created Weyl nodes was studied in GdPtBi [C-007], where it was suppressed in a longitudinal field; whether an enhancement in a metal had been reported before was not searched.

What would resolve it: S(B) computed at the measured Fermi level with and without the nodes, a multiband fit to ρxx, ρyx and S(B) at 20 K, and the same measurements on a non-magnetic analogue.

#### I-2: The fit that isolates a Weyl term does not follow from the paper's data (E-03, E-05)

The model sets S_normal = α0 ρ(B) with constant α0. Taking ρ = S²/PF from Fig. 1d,e at 20 K, ρ rises 6.8 times from 0 to 13.5 T, but the plotted S_normal (Fig. 2g) rises only 4.1 times; S_normal/ρ falls from 585 to 356 µV/K per µΩ m. With α0 fixed at zero field, where S_Weyl is zero, S_normal at 13.5 T would be about 20 µV/K, leaving about 5 rather than 14.4 µV/K for the Weyl part. The text does not say which ρ(B) was used. The statement that a growing S_Weyl counts a growing number of Weyl points (E-05) has no support beyond the fit.

![S_normal as plotted compared with alpha0 times rho(B)](figures/s_normal_check.png)

*What to look at: the two curves should coincide if the stated formula was used with this sample's resistivity. Redrawn from values read off Fig. 1d, 1e and 2g of Gui et al., arXiv:2604.03975v1; reading uncertainty about ±0.3 µV/K.*

What would resolve it: the ρxx(B) used, the three parameters, and a refit.

#### I-3: The record claims do not hold as written (C-01, C-02, C-04)

Metallic NiAu alloys were reported with power factors up to 34 mW m⁻¹K⁻² at 300 to 1100 K [C-003], above the 18.8 claimed as the highest in metallic systems. The abstract of Bentien et al. reports about 230 mW m⁻¹K⁻² in the semiconductor FeSb2 at 12 K [C-004], so GdTe3 is not second only to TaP among all thermoelectric materials. Neither is in Fig. 2j. The "largest enhancement" among metals rests on 13 selected materials; the absolute gain is the largest of those, but the figure's own Mg3Bi2 bar has a larger ratio (about 20 against 10).

Among the materials the paper itself plots, the power factor exceeds that of every metal in Fig. 2j, and the absolute field-induced gain is the largest in Fig. 2k.

What would resolve it: restrict the claims to a stated temperature range and material class and support them with a survey.

### 3.2 Major

#### I-4: The topological transition is asserted more than shown (D-03, D-05, D-06)

Fig. 2d shows no resolvable crossing, no chirality or Fermi surface is given, and a growing dΩ/dE at one energy does not demonstrate a transition or new nodes. The SdH Berry phase cited from [8] could not be checked and belongs to the field-polarized state. A node table against tilt angle would settle this.

#### I-5: Cooling potential (G-02)

The power factor is large, but zT = 0.0098 at 13.5 T gives a Peltier temperature difference of only about zT·T/2 ≈ 0.1 K at 20 K (single-leg estimate).

## 4. Minor and cosmetic points

- Saturation: the slope of S(B) at 13.5 T is less than a third of its low-field value and S_exp flattens near 13 T; "unsaturated" should be qualified (B-02).
- 873 % is a ratio; the increase is 773 % (B-04). Only PF improves by more than an order of magnitude (B-05).
- Published bulk mobilities in GdTe3 are several to about thirty times larger than here [C-001] (A-06). The paper cites a 2019 review for the mobility statement and not the original report (A-01).
- Positive S does not by itself identify the dominant carrier (B-07). PT symmetry does not by itself imply a trivial state (D-01).
- Electron-electron scattering (F-03): the Lorenz-number violation stands, but its attribution rests on Note S5, which was not available; inelastic electron-phonon scattering can also lower the Lorenz ratio (recalled, not verified here).
- zT at 250 K and 13.5 T reaches about 0.010 in Fig. 1g, so the quoted maximum of 0.0098 is best read as the low-temperature peak (B-11).
- Supplementary-only evidence: crystal quality, RRR, anisotropy (A-03, A-04, F-01).
- The model agreement is a free-parameter fit (E-04). The generalisation to other magnets and the flexible-device outlook are conjectures (G-03, G-04). The statement that field enhancement is uncommon could not be checked (C-05).
- Topological-insulator edge-state enhancement is a theoretical prediction (G-06). Cd3As2 is a Dirac, not a Weyl, semimetal (G-07).
- The abstract gives the power factor in W m⁻¹K⁻¹ rather than K⁻². Fig. 2j writes TbPbBi where ref. [11] has TbPtBi; several entries in Fig. 2k are credited to authors who are not in the reference list. The caption and text of Fig. 2a–d disagree on which panel shows which state.

## 6. References

Ref. [8] supports a field-induced Weyl state only above about 20 T (abstract). Ref. [12] supports TaP being larger, not the ranking. Ref. [19] is theory. Ref. [20] calls Cd3As2 a Dirac semimetal. Ref. [7] could not be read. Lei et al., the report of the high mobility, is not cited.

## 7. Methods

The transport data are internally consistent (zT and resistivity recompute), and field ratios are free of geometric error. No measurement methods, uncertainties, sample count or computational settings are in the main text. The 20 K magnetoresistance needed to check the model is not shown. There is no control without the proposed mechanism, and no data or code statement.

## 8. What would settle the open questions

1. Computed S_xx(B) at 20 K from the bands at the Fermi level, with and without Weyl nodes, against a conventional multiband fit to ρxx, ρyx and S(B). (Smallest set for the Critical findings, with item 2.)
2. The ρ(B) and parameters of the Fig. 2g fit, and a refit. The record claims need only rewording.
3. A non-magnetic rare-earth tritelluride measured the same way.
4. Data to higher field, above the spin-polarization field.
5. Methods, uncertainties, repeat crystals, and the Supplementary.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: S and PF at 20 K, 13.5 T | established |
| B-03: field ratios up to 873 % and 1075 % | established |
| C-01: highest PF in metallic systems | contradicted |
| C-04: largest PF enhancement in metals | established in part |
| E-01: enhancement due to Weyl transition | not established |
| G-01: novel Weyl mechanism in metals | not established |
| G-02: potential for solid-state cooling | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | GdTe3 mobility among layered magnets | 1 | Supported | none | High |
| A-02 | Magnetic order below 12 K | 1 | Supported | none | Medium |
| A-03 | Crystal quality | 1 | Cannot Evaluate | Minor | High |
| A-04 | Metallic resistivity and RRR | 1 | Cannot Evaluate | Minor | High |
| A-05 | Mobility of order 0.1 m2/Vs | 1 | Supported | none | Medium |
| A-06 | Mobility consistent with previous reports | 1 | Partially Supported | Minor | Medium |
| B-01 | S and PF at 20 K and 13.5 T | 3 | Supported | none | Medium |
| B-02 | Unsaturated with field | 2 | Partially Supported | Minor | High |
| B-03 | Field ratios of S and PF | 2 | Supported | none | High |
| B-04 | Ratio called an increase | 1 | Partially Supported | Minor | High |
| B-05 | Order-of-magnitude improvement of both | 1 | Partially Supported | Minor | High |
| B-06 | Absolute enhancements | 1 | Supported | none | High |
| B-07 | Sign and dominant carrier | 1 | Partially Supported | Minor | Medium |
| B-08 | Field enhancement is mainly below 100 K | 1 | Supported | none | High |
| B-09 | Thermal conductivity suppression | 1 | Supported | none | High |
| B-10 | Electrons carry much of the heat | 1 | Supported | none | High |
| B-11 | Maximum zT | 1 | Supported | none | High |
| C-01 | Highest PF in metals | 3 | Contradicted | Critical | High |
| C-02 | Second only to TaP among all TE materials | 3 | Contradicted | Major | Medium |
| C-03 | PF enhancement far exceeds other MTE materials | 2 | Partially Supported | Minor | Medium |
| C-04 | Largest PF enhancement in metals | 3 | Partially Supported | Major | Medium |
| C-05 | Enhancement is rarer than suppression | 1 | Cannot Evaluate | Minor | Low |
| D-01 | PT symmetry and trivial state | 1 | Partially Supported | Minor | Medium |
| D-02 | Canting lifts degeneracy | 1 | Supported | none | High |
| D-03 | Weyl points and Lifshitz transition | 3 | Unsupported | Major | Medium |
| D-04 | Maximum of dOmega_xy/dE | 2 | Supported | none | Medium |
| D-05 | Growth of dOmega/dE reveals transition | 3 | Unsupported | Major | High |
| D-06 | SdH Berry phase confirms curvature | 3 | Cannot Evaluate | Major | Medium |
| E-01 | Enhancement due to field-induced Weyl transition | 3 | Unsupported | Critical | High |
| E-02 | S_Weyl proportional to dOmega/dE | 3 | Cannot Evaluate | Major | Medium |
| E-03 | Model split into normal and Weyl parts | 3 | Contradicted | Critical | High |
| E-04 | Model agrees with experiment | 2 | Partially Supported | Minor | High |
| E-05 | Rising S_Weyl shows more Weyl points | 3 | Unsupported | Major | High |
| F-01 | Anisotropy of resistivity and thermopower | 1 | Cannot Evaluate | Minor | High |
| F-02 | Lorenz number deviates | 2 | Supported | none | Medium |
| F-03 | Electron-electron scattering dominates | 2 | Cannot Evaluate | Minor | Medium |
| G-01 | Novel mechanism in metals | 3 | Unsupported | Critical | High |
| G-02 | Potential for solid-state cooling | 2 | Partially Supported | Major | Medium |
| G-03 | Applicable to other magnetic metals | 2 | Unsupported | Minor | High |
| G-04 | Exfoliation and flexible devices | 2 | Unsupported | Minor | High |
| G-05 | MTE improves performance through magnetism | 1 | Supported | none | Medium |
| G-06 | Topological-insulator edge states | 1 | Partially Supported | Cosmetic | High |
| G-07 | Cd3As2 called a Weyl semimetal | 1 | Contradicted | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lei, S. et al., High mobility in a van der Waals layered antiferromagnetic metal, Science Advances 6, eaay6407 (2020) | full_text | confirmed |
| C-002 | Wan, Y. M. et al., Magnetic field induced Weyl state in the van der Waals-type antiferromagnet GdTe3, Physical Review B 108, 205132 (2023) | abstract | confirmed |
| C-003 | Garmroudi, F. et al., High thermoelectric performance in metallic NiAu alloys via interband scattering, Science Advances 9, eadj1611 (2023) | full_text | confirmed |
| C-004 | Bentien, A. et al., Colossal Seebeck coefficient in strongly correlated semiconductor FeSb2, EPL 80, 17008 (2007) | abstract | confirmed |
| C-005 | Han, F. et al., Quantized thermoelectric Hall effect induces giant power factor in a topological semimetal, Nature Communications 11, 6167 (2020) | full_text | confirmed |
| C-006 | Xiao, D. et al., Berry phase effect in anomalous thermoelectric transport, Physical Review Letters 97, 026603 (2006) | full_text | confirmed |
| C-007 | Hirschberger, M. et al., The chiral anomaly and thermopower of Weyl fermions in the half-Heusler GdPtBi, Nature Materials 15, 1161 (2016) | full_text | confirmed |
| C-008 | Wang, H. H. et al., Large magneto-transverse and longitudinal thermoelectric effects in the magnetic Weyl semimetal TbPtBi, Advanced Materials 35, 2206941 (2023) | abstract | confirmed |
| C-009 | Wang, H. H. et al., Magnetic-field enhanced high-thermoelectric performance in topological Dirac semimetal Cd3As2 crystal, Science Bulletin 63, 411 (2018) | full_text | confirmed |
| C-010 | Xu, Y., Gan, Z., Zhang, S.-C., Enhanced thermoelectric performance and anomalous Seebeck effects in topological insulators, Physical Review Letters 112, 226801 (2014) | full_text | confirmed |
| C-011 | Mak, K. F., Shan, J., Ralph, D. C., Probing and controlling magnetic states in 2D layered magnetic materials, Nature Reviews Physics 1, 646 (2019) | metadata | unverified |
| C-012 | Gui, Z. G. et al., Large improvement of thermoelectric performance by magnetism in Co-based full-Heusler alloys, Advanced Science 10, 2303967 (2023) | abstract | confirmed |
| C-013 | Tsujii, N. et al., Observation of enhanced thermopower due to spin fluctuation in weak itinerant ferromagnet, Science Advances 5, eaat5935 (2019) | abstract | confirmed |
| C-014 | Borup, K. A. et al., Measuring thermoelectric transport properties of materials, Energy & Environmental Science 8, 423 (2015) | abstract | confirmed |

## Appendix C: Limits of this review

- The Supplementary (Figs. S1, S3, S8, S9; Notes S2, S4, S5, S6) was not available: no arXiv ancillary files, and the publisher's file host is blocked for this session.
- The published Science Bulletin version was not read; it may differ.
- Ref. [8], FeSb2 and the TbPtBi paper were read as abstracts only. Ref. [7] was not read; ref. [14] was read as an abstract only. Sources read as preprints are marked in the citations table.
- Comparison values in Figs. 2j and 2k were not checked one by one.
- Values read from figures come from images embedded at 200 dpi; reading uncertainties are given in the extraction.
- Textbook statements marked "recalled" were not verified.
