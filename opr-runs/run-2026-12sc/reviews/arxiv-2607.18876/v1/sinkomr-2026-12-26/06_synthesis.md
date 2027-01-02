# Review of "Optical Properties of Iron-Selenide Na0.27K0.27Rb0.27Fe1.7Se2 Single Crystals"

| | |
|---|---|
| Paper | arXiv:2607.18876v1 |
| Notices on the paper | none found (Crossref record of the published version and arXiv listing) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports infrared reflectance and ellipsometry of Na0.27K0.27Rb0.27Fe1.7Se2 crystals from 4 to 300 K and analyses them with a Drude-Lorentz model. The measured spectra, the phonons, a narrow asymmetric line near 1430 cm−1 and a broad band near 80-95 cm−1 are shown and largely stand. The magnetic readings of the last two features do not follow from the evidence. The clearest case is the broad band: its optical strength is more than 100 times what magnetic-dipole absorption by a magnon could give, from an order-of-magnitude estimate made in this review (F-03). The line shape of the 1430 cm−1 feature does not identify a two-magnon continuum, and a product on the air-cleaved surface is not excluded. The optical data therefore add little to the case for coexisting superconductivity and magnetism. Temperature dependences of the Drude parameters depend on a scattering rate held fixed above 100 K, and the resistivity axis is mislabelled by a factor of 10^4.

**In plain language.** The authors shone infrared light on a superconducting iron compound and recorded how much comes back. The measurements themselves look reasonable. The explanations that tie two features in the spectrum to magnetism are not demonstrated. For one of them, the signal is far too strong for the usual way a magnetic wave absorbs light, and the paper names no other way.

## 2. What the paper establishes

- Broad-range reflectance with in situ aluminium overcoating, with mid-infrared values near 0.4 (B-03), a weak metallic response below 200 K (B-07) and a damped plasma-edge region with phonons (B-06).
- Phonons sharpen and harden on cooling (D-01), and the 40 K mode table reproduces the plotted peaks (D-03).
- A one-Drude model reproduces the spectra (C-01), with a plasma frequency 12-13 times below those of the cited arsenide and Fe(Te,Se) compounds (C-04).
- A narrow temperature-independent line near 1430 cm−1 (E-01) and a broad low-frequency band that grows on cooling (F-01), both present above and below the nominal Tc (G-01).
- A diamagnetic onset near 31.5 K (A-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The broad band is not shown to be a magnon (F-03)

The assignment rests on the acoustic branch of a related compound covering a suitable energy range (C-011). From Fig. 5 at 40 K (peak about 63 Ω−1cm−1, width about 150 cm−1, centre about 90 cm−1), ωpl² = 60γσpeak ≈ 5.7×10^5 cm−2, so ωpl ≈ 750 cm−1 and Δε ≈ 70. Magnetic-dipole absorption is bounded by the static susceptibility. With 0.44×10^-4 emu/g for an antiferromagnetic 245 crystal (C-001) and an assumed density of 4-6 g/cm3, Δμ ≤ 4×10^-3, equivalent to Δε of order 0.4 or less even for |ε| ≈ 100. The estimate does not bound electric-dipole processes involving magnons, such as an electric-dipole-active magnon; the paper proposes none. The body says "We suppose" and that the origin "deserves further study" (Sec. 3, p. 8), but the abstract and conclusions state the assignment without that caveat. Localized carriers, or phonons on an electronic background, are untested alternatives. Resolution: an intensity calculation for a specified electric-dipole mechanism, or the band's dependence on field and composition.

### 3.2 Major

#### I-2: The 1430 cm−1 line does not identify two-magnon coupling (E-03)

A Fano shape shows a narrow state overlapping a continuum, not which state or which continuum. The vacancy-ordered antiferromagnet that carries these magnons is also in the K0.8Fe2-ySe2 and K0.8Fe1.7(SeS)2 crystals of other reports, whose plotted reflectance shows no visible line there (C-002, C-005). The samples were cleaved in air, and carbonates absorb strongly at 1400-1500 cm−1 (C-017). Against that reading, the line is narrow (about 20 cm−1), and the authors' related crystals, cleaved the same way, show no line. Neither side is settled. Resolution: a UHV or glovebox cleave and a second crystal.

#### I-3: The optical spectra do not establish mesoscopic coexistence (G-02)

The argument is that magnetic features survive below Tc. Neither is shown to be magnetic (I-1, I-2), and the 5 K and 40 K spectra show no superconducting signature above 25 cm−1. What stands: the material is microstructured and superconducting, consistent with phase separation reported for this family (C-002, C-003). Resolution: spatially resolved or local magnetic probes plus a superconducting shielding fraction on the same batch.

#### I-4: Temperature dependence of the Drude parameters (C-02)

γ is fixed at about 100 cm−1 from 100 to 300 K, so γ(T) there is not a measurement, and in the fit ρ(T) and the 200 K hump follow from ωpl(T) alone. The paper says that γ is fixed (Sec. 3, p. 9), but its abstract and conclusions list the scattering-rate dependence without that restriction. The Drude term overlaps the broad band, and no uncertainties are given. The zero-frequency value is tied to the data, so ρ(T) may be less affected than γ and ωpl; this is not tested. Resolution: refits with γ free and fixed at other values, with errors, and the measured R(T) overlaid.

## 4. Minor and cosmetic points

- A-01 (Minor, Cannot Evaluate): No EDX values are given and the cited source could not be read.
- A-02 (Minor, Cannot Evaluate): Rests on an unpublished private communication with no local data shown.
- A-04 (Minor, Cannot Evaluate): The evidence is only in an external paper that could not be read.
- A-05 (Minor, Unsupported): A sharp resistive peak does not show homogeneity, and Fig. 1 shows a lower, broad diamagnetic transition.
- A-06 (Cosmetic, Cannot Evaluate): Source not available; the formulas appear to print As for Se.
- B-01 (Minor, Partially Supported): Plotted curves extend below the stated 25 cm−1, with an unexplained rise at 5 K.
- B-02 (Cosmetic, Partially Supported): The choice is reasonable, but the stated reason says the opposite of what is meant.
- B-04 (Minor, Contradicted): Several opened reports show the same low reflectance in other iron-selenide superconductors.
- B-08 (Minor, Partially Supported): R rises on cooling, but Fig. 2 shows no sharp edge forming near Tc.
- B-09 (Minor, Unsupported): No superconducting optical response is resolved, and a non-superconducting surface is not excluded.
- C-03 (Minor, Partially Supported): Internally consistent, but given without uncertainty and dependent on the decomposition.
- C-05 (Minor, Partially Supported): The rise holds below 200 K only; Fig. 6c has a minimum at 200 K.
- C-06 (Minor, Cannot Evaluate): The comparison curve is only in an unavailable paper.
- C-07 (Minor, Contradicted): The labelled unit disagrees with 1/σ1 from the same figure by a factor of 10^4.
- C-08 (Minor, Partially Supported): The shape is that of the fixed-γ fit and lacks an independent check shown here.
- D-02 (Cosmetic, Partially Supported): The physics is right, but the cited paper does not give the mode count.
- D-04 (Minor, Partially Supported): The main mid-infrared bands match; the extension to all listed bands is by position only.
- E-02 (Minor, Partially Supported): Asymmetry is clear, but q = 1.58 comes with no baseline and a digitized refit gives 1.2-1.4.
- E-04 (Minor, Unsupported): 1/q measures asymmetry, not a calibrated electron-magnon coupling.
- E-05 (Cosmetic, Contradicted): The printed prefactor is dimensionally wrong; the square of ωpl is missing.
- E-06 (Minor, Unsupported): Persistence of a narrow infrared line does not contradict the Raman study, which reports a 5-10% loss of two-magnon intensity below Tc, not disappearance (C-006). No conclusion of the paper depends on this dispute.
- F-02 (Minor, Partially Supported): Not a single phonon, but overlapping modes could contribute.
- F-04 (Minor, Unsupported): No evidence that a gap response exists and is merely hidden.
- G-03 (Minor, Partially Supported): Reported by some studies, not settled, and at odds with the paper's mesoscopic picture.
- G-04 (Cosmetic, Partially Supported): The fact is about right but the cited source does not report it.
- G-05 (Cosmetic, Partially Supported): The maximum is at 7-9 GPa in the cited studies, not 6 GPa.
- Reference [38]: the printed DOI lacks its leading 1; reference [25]: the first author is Maiti.

## 6. References

The high-priority references were followed up. [30]-[33] support the mid-infrared band comparison in full or in part. [36] supports its use. [44] is described correctly in outline but does not conflict with the paper's observation. [43] does not give the infrared mode count it is cited for (preprint read). [48] supports the energy range of the magnon branch, not an optical assignment. [16] concerns a different phase. [3], [4] give 7-9 GPa, not 6 GPa. [40], the only source for transport characterization, could not be read.

## 7. Methods

In situ overcoating reflectance with ellipsometry is a sound design, and the low-frequency extrapolation agrees with the data. The weak points are the unverified surface state after an ambient cleave, a fit decomposition without uncertainties and with a fixed scattering rate, magnetic assignments by energy coincidence, and no data statement.

## 8. What would settle the open questions

1. Smallest set for the Critical finding: an intensity and selection-rule calculation for the broad band under a stated mechanism, or its field and composition dependence.
2. Optics on a UHV- or glovebox-cleaved second crystal, followed by a susceptibility check: decides the 1430 cm−1 line and the absent superconducting response.
3. Refits with γ free and fixed at several values, with covariance errors.
4. Measured R(T) overlaid on Fig. 6d, with corrected units.
5. A stated Fano baseline, ω0, γ and errors.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: One-Drude Drude-Lorentz description | established |
| C-02: Temperature dependences of Drude parameters | established in part |
| E-01: Sharp feature at 1430 cm-1 | established |
| E-03: Two-magnon Fano coupling | established in part |
| F-01: Evolution of the broad band | established |
| F-03: Assignment to the acoustic magnon branch | not established |
| G-01: Features persist through Tc | established |
| G-02: Mesoscopic coexistence | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | EDX composition | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Phase assignment of the SEM contrast | 2 | Cannot Evaluate | Minor | High |
| A-03 | Susceptibility onset | 1 | Supported | none | High |
| A-04 | Transport transition | 1 | Cannot Evaluate | Minor | High |
| A-05 | Homogeneity of superconducting properties | 2 | Unsupported | Minor | High |
| A-06 | Comparison compositions | 1 | Cannot Evaluate | Cosmetic | Medium |
| B-01 | Measured range and method | 1 | Partially Supported | Minor | High |
| B-02 | Low-frequency extrapolation | 1 | Partially Supported | Cosmetic | High |
| B-03 | Low overall reflectance | 1 | Supported | none | High |
| B-04 | Difference from all other iron-based superconductors | 2 | Contradicted | Minor | Medium |
| B-05 | Temperature dependence at high frequency | 2 | Supported | none | Medium |
| B-06 | Plasma edge and phonons in the far infrared | 1 | Supported | none | Medium |
| B-07 | Onset of metallic response | 1 | Supported | none | High |
| B-08 | Sharp edge near Tc | 2 | Partially Supported | Minor | High |
| B-09 | Why R does not reach unity | 2 | Unsupported | Minor | Medium |
| C-01 | One-Drude Drude-Lorentz description | 1 | Supported | none | Medium |
| C-02 | Temperature dependences of Drude parameters | 2 | Partially Supported | Major | Medium |
| C-03 | Plasma frequency at 40 K | 2 | Partially Supported | Minor | Medium |
| C-04 | Comparison of plasma frequencies | 1 | Supported | none | High |
| C-05 | Growth of the Drude response on cooling | 1 | Partially Supported | Minor | High |
| C-06 | Agreement with measured resistance | 2 | Cannot Evaluate | Minor | High |
| C-07 | Resistivity units in Fig. 6d | 1 | Contradicted | Minor | High |
| C-08 | Shape of the resistivity curve | 2 | Partially Supported | Minor | Medium |
| C-09 | Phase separation as origin of the hump | 2 | Supported | none | Medium |
| D-01 | Phonon sharpening and hardening | 1 | Supported | none | High |
| D-02 | Mode count and symmetry | 1 | Partially Supported | Cosmetic | High |
| D-03 | Phonon parameters in Table 1 | 1 | Supported | none | Medium |
| D-04 | Origin of the broad high-energy bands | 2 | Partially Supported | Minor | Medium |
| E-01 | Sharp feature at 1430 cm-1 | 2 | Supported | none | High |
| E-02 | Fano line shape and q | 2 | Partially Supported | Minor | Medium |
| E-03 | Two-magnon Fano coupling | 2 | Partially Supported | Major | High |
| E-04 | 1/q as coupling strength | 2 | Unsupported | Minor | High |
| E-05 | Printed Fano prefactor | 1 | Contradicted | Cosmetic | High |
| E-06 | Contradiction of the Raman study | 2 | Unsupported | Minor | High |
| F-01 | Evolution of the broad band | 2 | Supported | none | Medium |
| F-02 | Not a phonon | 1 | Partially Supported | Minor | Medium |
| F-03 | Assignment to the acoustic magnon branch | 2 | Unsupported | Critical | Medium |
| F-04 | What hides the superconducting gap | 2 | Unsupported | Minor | Medium |
| G-01 | Features persist through Tc | 1 | Supported | none | High |
| G-02 | Mesoscopic coexistence | 2 | Partially Supported | Major | Medium |
| G-03 | Microscopic coexistence in the literature | 2 | Partially Supported | Minor | Medium |
| G-04 | Neel temperature citation | 1 | Partially Supported | Cosmetic | High |
| G-05 | FeSe under pressure | 1 | Partially Supported | Cosmetic | High |
| G-06 | First optical study of this composition | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen et al., Infrared spectrum and its implications for the electronic structure of the semiconducting iron selenide K0.83Fe1.53Se2, Phys. Rev. B 83, 220507(R) (2011) | full_text | confirmed |
| C-002 | Homes et al., Optical conductivity of superconducting K0.8Fe2-ySe2 single crystals: evidence for a Josephson-coupled phase, Phys. Rev. B 85, 180510(R) (2012) | full_text | confirmed |
| C-003 | Yuan et al., Nanoscale phase separation of antiferromagnetic order and superconductivity in K0.75Fe1.75Se2, Sci. Rep. 2, 221 (2012) | full_text | confirmed |
| C-004 | Charnukha et al., Optical conductivity of superconducting Rb2Fe4Se5 single crystals, Phys. Rev. B 85, 100504(R) (2012) | full_text | confirmed |
| C-005 | Muratov et al., Optical Properties of Superconducting K0.8Fe1.7(Se0.73S0.27)2 Single Crystals, J. Supercond. Nov. Magn. 38, 236 (2025) | full_text | confirmed |
| C-006 | Zhang et al., Two-magnon Raman scattering in A0.8Fe1.6Se2 systems, Phys. Rev. B 85, 214508 (2012) | full_text | confirmed |
| C-007 | Bao et al., A Novel Large Moment Antiferromagnetic Order in K0.8Fe1.6Se2 Superconductor, Chin. Phys. Lett. 28, 086104 (2011) | full_text | confirmed |
| C-008 | Ye et al., Common Crystalline and Magnetic Structure of superconducting A2Fe4Se5, Phys. Rev. Lett. 107, 137003 (2011) | full_text | confirmed |
| C-009 | Shermadini et al., Coexistence of Magnetism and Superconductivity in the Iron-Based Compound Cs0.8(FeSe0.98)2, Phys. Rev. Lett. 106, 117602 (2011) | full_text | confirmed |
| C-010 | Yan et al., Electronic and magnetic structures of the ternary iron selenides AFe2Se2, Phys. Rev. B 84, 054502 (2011) | full_text | confirmed |
| C-011 | Wang et al., Spin waves and magnetic exchange interactions in insulating Rb0.89Fe1.58Se2, Nat. Commun. 2, 580 (2011) | full_text | confirmed |
| C-012 | Tu et al., Optical properties of the iron arsenic superconductor BaFe1.85Co0.15As2, Phys. Rev. B 82, 174509 (2010) | full_text | confirmed |
| C-013 | Homes et al., Electronic correlations and unusual superconducting response in the optical properties of the iron chalcogenide FeTe0.55Se0.45, Phys. Rev. B 81, 180508(R) (2010) | full_text | confirmed |
| C-014 | Medvedev et al., Electronic and magnetic phase diagram of β-Fe1.01Se with superconductivity at 36.7 K under pressure, Nat. Mater. 8, 630 (2009) | full_text | confirmed |
| C-015 | Margadonna et al., Pressure evolution of the low-temperature crystal structure and bonding of the superconductor FeSe, Phys. Rev. B 80, 064506 (2009) | full_text | confirmed |
| C-016 | Damascelli et al., Infrared spectroscopic study of phonons coupled to charge excitations in FeSi, Phys. Rev. B 55, R4863 (1997) | full_text | confirmed |
| C-017 | Schroeder et al., Lattice Frequencies and Rotational Barriers for Inorganic Carbonates and Nitrates From Low Temperature Infrared Spectroscopy, J. Res. Natl. Bur. Stand. A 66A, 407 (1962) | full_text | confirmed |
| C-019 | Rakhmanov et al., Effect of Na Doping on the Structural, Superconductive and Magnetic Properties of Iron-Based Chalcogenides (Na,K,Rb)xFe2-ySe2, J. Supercond. Nov. Magn. 39, 24 (2026) | metadata | unverified |

## Appendix C: Limits of this review

- The published journal version was not opened (publisher returned 503); arXiv v1 was reviewed.
- [40] could not be read, so transport characterization and the resistance comparison were not judged.
- Sources were read as preprints except the carbonate reference; findings on [43] and [16] rest on preprints.
- Values from figures were read or digitized from the rendered plots; no raw data are available. The Fig. 4 refit uses a polynomial baseline chosen by this review.
- The absence of a 1430 cm−1 line in other reports was judged by eye at reproduced figure resolution.
- The density used in the magnetic-dipole estimate is an assumption, and the estimate is order-of-magnitude.
