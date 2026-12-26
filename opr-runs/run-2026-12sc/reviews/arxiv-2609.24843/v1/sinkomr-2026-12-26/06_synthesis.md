# Review of "Electronic Reconstruction Towards Topological Superconductivity in FeTe"

| | |
|---|---|
| Paper | arXiv:2609.24843v1 |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper follows one 20-unit-cell FeTe film by ARPES through seven Te anneals, adds transport on companion films, laser and circular-dichroism ARPES on annealed films, and DFT/eDMFT calculations. The annealing-induced sharpening of the spectra, the changes near Γ̅ and M̄, the Hall sign change and the superconducting transition are shown. The stronger readings are only partly supported: the Fermi surface given as that of stoichiometric FeTe does not compensate by the paper's own counting (about +0.11 electrons/Fe), the paper's M-point fits do not resolve the stated steepening, and the topological transition and topological surface state are not established by the data shown. No finding was rated Critical: each headline claim survives in a narrower form.

**In plain language.** The authors heat an iron-tellurium film in tellurium vapour and watch its electrons change as it becomes a superconductor. That change is clearly visible. Whether the final film is chemically ideal, and whether it has the special "topological" surface electrons of interest for quantum devices, is not yet settled.

## 2. What the paper establishes

- Te annealing takes an antiferromagnetic film to a superconducting one with Tc,0 ≈ 12.2 K (A-01, A-02), consistent with two earlier studies.
- The Hall sign changes from electron to hole (A-05).
- An in situ cycle-by-cycle ARPES sequence on one film (A-03) shows the B4 feature contracting (C-01), M1, M2 and incoherent weight appearing (D-01), and quasiparticle peaks growing and sharpening (D-04).
- DFT with spin-orbit coupling predicts a surface state for stoichiometric FeTe (E-01), and laser CD-ARPES shows a dichroism sign pattern (E-05).
- As hedged possibilities, a shallow incipient band and s± pairing are consistent with what is seen (F-01, F-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The "intrinsic stoichiometric" Fermi surface does not compensate (B-02)

Using the paper's own Luttinger method: two M pockets with kF = 0.272 Å⁻¹ minus the B1 hole pocket (kF ≈ 0.24 Å⁻¹, read from Figs. 1i and 2c) over a zone area of 2.647 Å⁻² gives +0.11 electrons/Fe (+0.08 to +0.13 for B1 kF from 0.28 to 0.20). Stoichiometric FeTe should give zero. The count assumes two M pockets, as the paper states but does not resolve; with one it would be about +0.02. With two, closing the gap needs another hole pocket of kF ≈ 0.30 Å⁻¹. Possible explanations are a missed or kz-dependent hole band, residual excess Fe, surface or interface charge, or unresolved M pockets; the data do not distinguish them. Fe1+xTe was earlier reported nearly compensated [C-008]. The data are at one He I photon energy and above Tc.

#### I-2: The mass reduction at M̄ is not resolved in the plotted fits (D-02, D-05)

The parabolas of Fig. 3b have bottoms of -14.3, -14.3, -12.6, -12.6 and -13.3 meV (±1) for cycles #4-#8. With the kF of Fig. 3e (0.291, then 0.272 Å⁻¹) this gives m* ≈ 23, 20, 22, 22, 21 mₑ; with the parabolas as drawn, 23, 23, 24, 22, 21 mₑ. Neither shows a steady rise in slope, and the roughly 10% difference between #4 and #8 is within the reading uncertainty. Fig. S12, cited for the trend, was not available, so the trend is not shown here rather than ruled out. The broader "reduced correlations" then rests mainly on a B4 band that leaves the occupied side and on a qualitative B1 change; prior work does report a lighter dxy band after annealing [C-002].

![Fig. 3b of the paper](figures/fig3b_M_fits.png)

*What to look at: the depth of the dotted parabolas from panel four onward. From Fig. 3b of Rong et al., arXiv:2609.24843v1; cropped and rescaled.*

#### I-3: Lifshitz transition and B4-to-S1 change rest on unobserved features (C-04, C-05)

B4 above EF is never measured; the B1 crossing is an extrapolation from data ending near -6 meV; the B4 bottom would have to rise more than 20 meV between #4 and #5; and the #4 B4 branch and #5 S1 streak look alike in Fig. 2b, with the #5 Fermi momentum of Fig. 2d (presumably S1) continuing the B4 values. Spectral change at Γ̅ is clear; the change of pocket topology is likely but not demonstrated.

#### I-4: The "≈2 meV" incipient-band depth has no uncertainty (C-02)

It comes from a parabolic fit (in unavailable Fig. S10) to 30 K, 10 meV data. The paper's own second derivative (Fig. 2c) puts the ridge near Γ̅ at about -10 meV. The supported statement is that B2 tops out within about 10 meV of EF.

#### I-5: Topological surface state and topological transition (E-03, E-04, F-04, F-05)

Linear-polarization data show one dispersing branch. The CD pattern is compatible with a helical state, but in Bi2Se3 bulk states show CD of equal size [C-004], the geometry is in unavailable Fig. S22, there is one photon energy, and the DFT overlay is rescaled about threefold in momentum and shifted 74 meV. A study of Te-annealed bulk FeTe1-xSex finds no Dirac state at x = 0.04 and a trivial regime toward the Te end [C-003]; films near FeTe showed none either [C-010]. These differ in sample form, so they are a tension the paper should address, not a refutation. No as-grown laser data are shown. Superconductivity and the surface feature are measured on different specimens (F-04).

#### I-6: "Favor inter-pocket scattering" is not quantified (B-07)

The dxy character of both pockets comes from calculation; no susceptibility or orbital-resolved measurement is given. Pages 12-13 hedge the scattering as possible, with different pocket sizes and imperfect nesting; the abstract's "favor" should be read that way.

## 4. Minor and cosmetic points

- A-04: reproducibility asserted without data.
- A-06: n2D is an inverse Hall coefficient, not a carrier density (0.13 to 0.67 per Fe between 30 and 15 K at #8).
- A-08: the Zenodo DOI returned 404 on 2026-12-26.
- B-01: two M pockets not resolved.
- B-03: the 0.24 e/Fe count recomputes to 0.26 from the plotted kF, using a cycle the paper calls unfittable.
- B-04, B-05: eDMFT agreement is qualitative; panels k, m use half the energy range of j, l; the as-grown calculation is paramagnetic.
- B-06: absence of weight at X̄ at 21.2 eV does not test the orbital-selective Mott report [C-005].
- C-03: B1 crossing extrapolated.
- D-03: kF given for cycles #1-#3 though fits are called unreliable.
- E-02: evidence only in Fig. S19; B-band orbital labels differ between pp. 6 and 11.
- F-05: the Fig. 4 title, "Topological superconductivity", has no superconducting measurement behind it; the text claims only a platform for exploring it.
- F-02: nesting of unresolved M pockets stated as fact.
- F-06: ref. 34 already reported ARPES of Te-annealed FeTe films [C-002]; the paper cites it only for superconductivity.

## 6. References

Refs. 1, 34, 47, 52, 45, 29 support their use; 23, 39, 44, 22, 58 support in part. Ref. 23 and ref. 34 contain results bearing on the paper's claims that it does not discuss. Ref. 32 has an Author Correction (record only, not opened [C-015]). All deep-dive sources were read as arXiv versions, not the published ones.

## 7. Methods

The single-film in situ sequence and polarization-resolved laser ARPES are real strengths, and calculation settings and energy shifts are disclosed. Gaps: one photon energy per setup, unstated fit and uncertainty procedures, separate transport films, no film count, and unavailable SI and data.

## 8. What would settle the open questions

1. (Smallest set for I-1 and I-5) Photon-energy-dependent ARPES of the annealed film: full Fermi-surface Luttinger count and surface character of S1.
2. Composition measurement of the final film.
3. CD with varied geometry and photon energy, or spin-ARPES; the same on the as-grown film.
4. Gap on S1 below Tc on a verified superconducting specimen.
5. Tabulated fit parameters and uncertainties (B4, B1, B2, M3/4); Fermi-divided spectra.
6. Publication of the SI and the Zenodo record.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: annealing gives a superconductor | established |
| B-02: intrinsic low-energy structure established | established in part |
| B-07: dxy pockets favor scattering | established in part |
| C-02: band 2 meV below EF | established in part |
| C-04: Lifshitz transition | established in part |
| D-04: coherence recovers | established |
| D-05: correlations reduce | established in part |
| E-03: topological phase transition | established in part |
| E-04: topological surface state | established in part |
| F-01: possible incipient-band pairing | established |
| F-04: platform for topological superconductivity | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Annealing turns an antiferromagnetic metal into a superconductor | 1 | Supported | none | High |
| A-02 | Transition temperatures | 1 | Supported | none | High |
| A-03 | Same film tracked through annealing | 1 | Supported | none | High |
| A-04 | Reproducibility | 1 | Unsupported | Minor | High |
| A-05 | Hall sign change | 1 | Supported | none | Medium |
| A-06 | Carrier densities from Hall data | 2 | Partially Supported | Minor | High |
| A-07 | Excitation current | 1 | Supported | none | High |
| A-08 | Data availability | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Fermi surface of the annealed film | 2 | Partially Supported | Minor | Medium |
| B-02 | Intrinsic low-energy structure established | 2 | Partially Supported | Major | Medium |
| B-03 | Doping of the as-grown film | 2 | Partially Supported | Minor | Medium |
| B-04 | eDMFT reproduces as-grown data | 2 | Partially Supported | Minor | Medium |
| B-05 | eDMFT matches stoichiometric data | 2 | Partially Supported | Minor | High |
| B-06 | No orbital-selective Mott phase | 2 | Unsupported | Minor | Medium |
| B-07 | dxy pockets favor inter-pocket scattering | 2 | Partially Supported | Major | Medium |
| C-01 | B4 evolution over cycles #1-#4 | 2 | Supported | none | Medium |
| C-02 | Hole band 2 meV below EF | 2 | Partially Supported | Major | Medium |
| C-03 | B1 crosses EF from cycle #6 | 2 | Partially Supported | Minor | Medium |
| C-04 | Lifshitz transition at Γ | 2 | Partially Supported | Major | Medium |
| C-05 | B4 moves above EF, S1 emerges | 2 | Unsupported | Major | Medium |
| D-01 | M1, M2 and ISW appear | 1 | Supported | none | Medium |
| D-02 | M3/4 masses fall from cycle #4 | 2 | Unsupported | Major | Medium |
| D-03 | M-point kF evolution | 2 | Partially Supported | Minor | Medium |
| D-04 | Quasiparticle coherence recovers | 2 | Supported | none | Medium |
| D-05 | Correlations reduce | 2 | Partially Supported | Major | Medium |
| E-01 | DFT topology of stoichiometric FeTe | 2 | Supported | none | Medium |
| E-02 | Band ordering in as-grown FeTe | 2 | Cannot Evaluate | Minor | High |
| E-03 | Topological phase transition | 3 | Partially Supported | Major | Medium |
| E-04 | Topological surface state observed | 3 | Partially Supported | Major | Medium |
| E-05 | CD sign pattern | 2 | Supported | none | Medium |
| F-01 | Incipient band may provide pairing | 2 | Supported | none | Medium |
| F-02 | M pockets well nested | 2 | Unsupported | Minor | Medium |
| F-03 | s± pairing may be favoured | 2 | Supported | none | Medium |
| F-04 | Platform for topological superconductivity | 3 | Partially Supported | Major | Medium |
| F-05 | Caption: topological superconductivity | 3 | Unsupported | Minor | High |
| F-06 | Intrinsic structure was unresolved | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yan et al., Nature 652, 342 (2026) | full_text | confirmed |
| C-002 | Xu et al., ACS Nano 20, 16426 (2026) | full_text | confirmed |
| C-003 | Kim et al., Phys. Rev. Lett. 136, 196502 (2026) | full_text | confirmed |
| C-004 | Sidilkover et al., Phys. Rev. Res. 7, 033027 (2025) | full_text | confirmed |
| C-005 | Huang et al., Commun. Phys. 5, 29 (2022) | full_text | confirmed |
| C-006 | Watson et al., Phys. Rev. Lett. 115, 027006 (2015) | full_text | confirmed |
| C-007 | Yoshikawa et al., Phys. Rev. B 100, 035110 (2019) | full_text | confirmed |
| C-008 | Xia et al., Phys. Rev. Lett. 103, 037002 (2009) | full_text | confirmed |
| C-009 | Kim et al., Phys. Rev. Lett. 132, 136504 (2024) | full_text | confirmed |
| C-010 | Lin et al., Nat. Commun. 17, 1188 (2025) | full_text | confirmed |
| C-011 | Li et al., arXiv:2609.08116 (2026) | full_text | confirmed |
| C-012 | Liu et al., Phys. Rev. Lett. 110, 037003 (2013) | full_text | confirmed |
| C-013 | Chen et al., Phys. Rev. B 92, 224514 (2015) | full_text | confirmed |
| C-014 | Hua et al., arXiv:2608.23467 (2026) | full_text | confirmed |
| C-015 | Author Correction to ref. 32 | metadata | unverified |

## Appendix C: Limits of this review

- Figs. S1-S22 were not supplied, not in arXiv ancillary files and not found; the Zenodo data could not be reached. Verdicts depending on them are Cannot Evaluate or carry Medium confidence.
- Values were read from figures; uncertainties given are reading estimates. I-1 depends on the B1 kF, which is extrapolated.
- Sources were read as preprints, by passage. Pairing-theory references 36, 38, 53-57 and 59 were not opened and no verdict rests on them; other background references were checked at most for their record. The Author Correction to ref. 32 is unverified, so citation verification is partial.
