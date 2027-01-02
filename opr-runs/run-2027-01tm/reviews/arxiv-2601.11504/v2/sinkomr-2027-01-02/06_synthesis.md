# Review of "Visualization of Tunable Electronic Structure of Monolayer TaIrTe4"

| | |
|---|---|
| Paper | arXiv:2601.11504v2 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports gated and Cs-dosed micro-ARPES on a graphene-capped monolayer TaIrTe4, with HSE calculations. The measurements, and an occupied band structure that agrees qualitatively with HSE, stand. The claim that the work identifies the mechanism by which added charge reshapes the band topology is not established: in the paper's own charged-cell calculations the gap shrinks only from 0.24 to 0.21 eV up to 1e13 added electrons per cm2, closure is shown only at 5.2e13 (the next density computed), above what the gate can supply, and no topological quantity is computed for any charged state. The gate data show small, band-dependent shifts of similar size for both polarities. The HSE gap of 0.237 eV is not measured here and is about ten times the transport gap reported in the paper's own ref. 31.

**In plain language.** The authors took pictures of how electrons move in a one-atom-layer-thick crystal while adding or removing charge. The pictures themselves are a useful new measurement. The explanation of what added charge does to the material goes further than the pictures or the calculations show.

## 2. What the paper establishes

- A micro-ARPES measurement of a graphene-capped, gated device identified as monolayer TaIrTe4, with sharp bands through the cap (A-01, A-02, A-03, B-01).
- HSE with spin-orbit coupling agrees qualitatively with the occupied bands (B-02), better than PBE (B-03), with unreported offsets of about 60 meV; spin-orbit coupling opens the calculated gap, as earlier work found (B-06); the calculated valence singularity near -0.05 eV (B-08) matches a later independent measurement at -52 meV (C-002).
- The graphene takes much less charge than the gate geometry supplies, consistent with sharing (C-01). The Cs pocket density recomputes correctly (D-03). The charged-cell calculations do show the gap shrinking with added electrons and closing at large filling (E-01), and also on hole charging (E-02).
- Methods done well: in operando gating on a 2 um spot, graphene measured on the same spot as a monitor, core-level confirmation of Cs, and both monolayer and bilayer calculations compared with the data.

## 3. Main problems

### 3.1 Critical

#### I-1: The mechanism for reshaping band topology is not shown (F-01)

At gate-accessible densities the paper's calculation gives a gap change of about 0.03 eV with valence shapes essentially unchanged; the data show no conduction band and no fitted change of dispersion (I-3); the link between them is an asserted pinning of the chemical potential (I-4); and no invariant, parity or edge-state calculation is made for a charged system. What survives is the calculated gap closure at large uniform charging (E-01), which is not a mechanism for a change of topology. The correlated state that ref. 31 reports on electron doping is attributed there to a superlattice instability (C-001), which a uniform-charge unit cell cannot describe. Resolution: data and calculation at a measured, matched density that show a dispersion change, and the invariant across it.

### 3.2 Major

#### I-2: The ground-state gap and weak correlation are not established by these data (B-04)

The HSE overlays match the number and ordering of occupied bands, with offsets of about 50-60 meV at Gamma and Y (Fig. S3a against the Fig. 2 EDCs; resolution quoted as 20 meV) that the paper does not discuss; this does not affect the qualitative agreement (B-02). ARPES sees no conduction state at neutrality, so no gap is measured. Ref. 31 reports an activation gap of 20-30 meV at neutrality (C-001), which the paper does not mention, against its HSE 0.237 eV; PBE gives 0.046 eV. Later DFT and DFT+U work gives 33-49 meV and weak correlations (C-002). The narrower statement that stands: the occupied bands are consistent with a gapped one-particle picture and show no gross correlation-driven reconstruction.

#### I-3: The gate data do not separate electron from hole response, or demonstrate renormalization (C-02, C-03, C-04)

Read from the Fig. 2 EDCs (about 0.02 eV), relative to 0 V:

| Band, cut | -7.8 V (eV) | +8 V (eV) |
|---|---|---|
| dagger, Gamma | +0.03 | -0.02 |
| dagger, Y | +0.01 | -0.01 |
| star, Y | +0.015 | -0.02 to -0.04 |

Positive values are toward E_F. The electron-side changes are not clearly smaller than the hole-side ones, the +8 V shift has the sign a rigid filling would give, and p. 9 itself says both polarities renormalize the bands. The quoted 1e13 holes (C-02, a caveat only) rests on one band in one cut and on a rigid shift through the HSE DOS; the measured DOS of C-002 suggests that conversion may overstate the density. At +8 V the spectra change in weight and line shape, but a rigid movement of E_F inside the calculated gap, matrix elements, field effects and broadening are not excluded. Resolution: fitted positions of all bands at several voltages of both signs, with E_F referenced at each and a return to 0 V.

#### I-4: The link between the charged calculations and the data is not shown (E-03, E-04)

In Fig. S7 the indirect gap is about 0.24 eV at neutrality and 0.23, 0.22 and 0.21 eV at +0.015, +0.03 and +0.05 electrons per cell (up to 1.0e13 /cm2; reading about 0.01 eV). The valence bands move to about -0.23 eV mainly because E_F is referenced to the highest occupied state, now at the conduction-band bottom. The gap is closed at +0.25 per cell (5.2e13 /cm2). The paper says this last density agrees with the gated and dosed data, but 8 V across 8-10 nm of hBN supplies at most about 2.2e13 /cm2 in total (permittivity up to 4 assumed), and the charge Cs puts into TaIrTe4 is not measured. To reconcile calculation and data the paper asserts that the chemical potential is pinned, without a calculation that includes graphene. The handling of the compensating background and vacuum is not discussed (C-009).

![Three panels of computed bands: the gap is nearly the same in the first two and closed in the third](figures/figS7_ceg.png)

*What to look at. From Fig. S7 of Ekahana et al., arXiv:2601.11504v2; panels c (neutral), e (+0.03 electrons per cell) and g (+0.25) cropped and placed side by side without axis labels. Energy runs from -1.5 to 1 eV. The gap in c and e is nearly the same size (0.24 and 0.22 eV); mainly the zero of energy has moved. It is closed in g.*

#### I-5: The correlated regime was not reached, so the phase diagram is not updated (F-02)

The conduction band and its singularity, where ref. 31 places the correlated state near 6.5e12 /cm2, were not observed (stated on p. 16), so the data cannot update that phase diagram; the stated limitation does not remove the problem, because the same paragraph of the conclusions draws the update anyway. Resolution: a measured carrier density in TaIrTe4 under positive gate, and spectra at the relevant filling.

## 4. Minor and cosmetic points

- B-05: the 237 meV calculated gap is not validated as the material's gap.
- C-02: the hole density needs an uncertainty and a stated model.
- F-03: graphene screening is evident for Cs dosing; under the gate graphene takes only 1.4e12 /cm2, so why the conduction band was not filled is not identified.
- B-07: the statement about ref. 37 could not be checked.
- D-01: the Cs shift is approximate and differs between features.
- D-02: the graphene Fermi crossings in Fig. 3b (about 0.42 /A apart) imply about 1.4e14 /cm2, against the quoted 0.8e14.
- D-04: the source for no Cs intercalation could not be read.
- D-05: Cs on graphene is a plausible origin of the pocket; the ordered 2x2 model is not established (its M pocket is not seen, as the paper says).
- D-06: the conclusions state a new superstructure; p. 12 says the Cs is random and no order is shown.
- D-07: the "U"-shaped conduction onset is not demonstrated.
- F-04: the Zenodo record was "restricted" on 2027-01-02 (C-008).
- Reference 45, cited for Cs- or Rb-induced pockets, is by its abstract a calculation for Li-decorated graphene (C-010). The AFM step uncertainties of 0.01 nm are small against the visible noise.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Refs. 36 and 40 support their use (C-003, C-004). Ref. 31 supports it in part: its CDW is a proposal, and the paper leaves out its measured neutral gap (C-001). Refs. 37 and 42 could not be read (C-006, C-007). Ref. 45 supports an analogy for Li, not Cs or Rb (C-010). An independent laser micro-ARPES study of the same monolayer that cites this paper (C-002) supports the valence singularity position and weak correlation, and needs U = 2.5 eV on PBE to place the valence bands; it does not test HSE.

## 7. Methods

Sound: in operando micro-ARPES with an internal graphene monitor, layer identification, documented DFT settings, core-level check of Cs. Gaps: no EDC/MDC fits or uncertainties for gate shifts; no E_F procedure; one device and spot; no charge budget; one Cs dose; charged-cell convergence not shown; data not openly accessible.

## 8. What would settle the open questions

The first two form the smallest set that addresses the Critical finding.

1. Fitted band positions against gate voltage, both signs, with E_F re-referenced and a measured TaIrTe4 density.
2. A charged calculation in gate geometry, with graphene, at that density, with the topological invariant and vacuum convergence.
3. A gap measurement on the device (transport, tunnelling or pump-probe) set beside the HSE value.
4. A Cs dose series with Luttinger counting for graphene and the pocket.
5. Open access to the deposited data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Band structure measured | established |
| B-02: Agreement with HSE | established |
| B-04: Insulating ground state without strong correlations | established in part |
| C-03: Electron-hole asymmetry | established in part |
| C-04: Renormalization before filling | established in part |
| E-01: Calculated gap shrinkage and renormalization | established |
| F-01: Mechanism reshaping topology | not established |
| F-02: Non-correlated under all doping | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Graphene cap | 1 | Supported | none | High |
| A-02 | Monolayer assignment | 1 | Supported | none | Medium |
| A-03 | Core levels | 1 | Supported | none | High |
| B-01 | Band structure measured | 2 | Supported | none | High |
| B-02 | Agreement with HSE | 2 | Supported | none | Medium |
| B-03 | HSE against PBE | 1 | Supported | none | Medium |
| B-04 | Insulating ground state without strong correlations | 2 | Partially Supported | Major | High |
| B-05 | Calculated gaps | 2 | Partially Supported | Minor | High |
| B-06 | SOC opens the gap | 1 | Supported | none | Medium |
| B-07 | Earlier SOC omission | 1 | Cannot Evaluate | Minor | Low |
| B-08 | Valence van Hove singularity | 1 | Supported | none | High |
| C-01 | Charge sharing | 2 | Supported | none | Medium |
| C-02 | Hole shift and density | 2 | Partially Supported | Minor | Medium |
| C-03 | Electron-hole asymmetry | 3 | Partially Supported | Major | Medium |
| C-04 | Renormalization before filling | 3 | Partially Supported | Major | Medium |
| D-01 | Shift after Cs | 2 | Partially Supported | Minor | Medium |
| D-02 | Graphene electron density | 1 | Partially Supported | Minor | Medium |
| D-03 | Pocket density | 1 | Supported | none | High |
| D-04 | No Cs intercalation | 1 | Cannot Evaluate | Minor | Low |
| D-05 | Pocket from Cs on graphene | 2 | Partially Supported | Minor | Medium |
| D-06 | New superstructure | 2 | Unsupported | Minor | High |
| D-07 | Onset of conduction filling | 2 | Unsupported | Minor | Medium |
| E-01 | Calculated gap shrinkage and renormalization | 2 | Supported | none | Medium |
| E-02 | Hole charging | 1 | Supported | none | Medium |
| E-03 | 0.52e14 agrees with data | 2 | Unsupported | Major | High |
| E-04 | Chemical-potential pinning | 3 | Unsupported | Major | Medium |
| F-01 | Mechanism reshaping topology | 3 | Unsupported | Critical | Medium |
| F-02 | Non-correlated under all doping | 3 | Partially Supported | Major | High |
| F-03 | Screening limit | 2 | Partially Supported | Minor | Medium |
| F-04 | Data availability | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Tang et al., Dual quantum spin Hall insulator by density-tuned correlations in TaIrTe4, Nature 628, 515 (2024) | full_text | confirmed |
| C-002 | H. Boban et al., Quasi-one-dimensional topological band structure and van Hove singularities in monolayer TaIrTe4 from laser micro-ARPES (2026) | full_text | confirmed |
| C-003 | P.-J. Guo et al., Quantum spin Hall effect in monolayer and bilayer TaIrTe4, Phys. Rev. B 102, 041109 (2020) | full_text | confirmed |
| C-004 | R. Muzzio et al., Momentum-resolved view of highly tunable many-body effects in a graphene/hBN field-effect device, Phys. Rev. B 101, 201409 (2020) | full_text | confirmed |
| C-005 | J. Li et al., Interaction-driven topological transitions in monolayer TaIrTe4 (2025) | full_text | confirmed |
| C-006 | S. Watcharinyanon, C. Virojanadara, L. I. Johansson, Rb and Cs deposition on epitaxial graphene grown on 6H-SiC(0001), Surface Science 605, 1918 (2011) | metadata | unverified |
| C-007 | L. Zhao, G. Yu, X. Huang, W. Chen, TaIrTe4 monolayer with topological insulator characteristic, J. Phys. Chem. C 126, 19685 (2022) | abstract | unverified |
| C-008 | Dataset record, Figures for Visualization of Tunable Electronic Structure of Monolayer TaIrTe4, Zenodo 22714433 (2026) | abstract | confirmed |
| C-010 | K. Kaasbjerg and A.-P. Jauho, Signatures of adatom effects in the quasiparticle spectrum of Li-doped graphene, Phys. Rev. B 100, 241405 (2019) | abstract | confirmed |
| C-011 | W. J. Shin et al., Electron-phonon coupling in the ordered phase of Rb on monolayer graphene, Curr. Appl. Phys. 20, 484 (2020) | metadata | unverified |
| C-009 | T. Brumme, M. Calandra, F. Mauri, Electrochemical doping of few-layer ZrNCl from first principles, Phys. Rev. B 89, 245406 (2014) | full_text | confirmed |

## Appendix C: Limits of this review

- Values from figures were read from rendered panels; EDC shifts carry about 0.02 eV and computed gaps about 0.01 eV.
- Refs. 42, 37 and 44 were not read; of ref. 45 only the abstract was read. Published versions of refs. 31, 36 and 40 were not opened (arXiv copies read). Only passages relevant to the claims were read in the longer sources.
- Raw data were not available.
- The hBN permittivity (3-4) is an assumption of this review.
