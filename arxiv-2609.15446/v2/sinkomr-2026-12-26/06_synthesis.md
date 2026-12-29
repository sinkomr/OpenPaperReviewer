# Review of "Multigap superconductivity in Ising superconductors: The case of (LaSe)1.14(NbSe2)m misfit layer compounds"

| | |
|---|---|
| Paper | arXiv:2609.15446v2 |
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

The paper compares tunneling spectra of two NbSe2 misfit compounds taken on the cleaved basal surface and on an edge (a fractured face, or a flake glued to the tip), together with resistivity and electron-phonon calculations. The measured contrast is real and interesting, especially in the two-NbSe2-layer compound (1T2H): a filled gap-like feature of about 0.27 meV on the basal surface and a hard gap of about 0.62-0.67 meV on the edge. Three things do not hold as written. The calculated gaps (0.40-0.50 and 0.86-0.96 meV) are not in quantitative agreement with the measured ones. The assignment of the two spectra to the Γ and K pockets is not tested, and the authors' earlier work indicates that the cleaved top layer of the one-layer compound (1T1H) has only half the bulk doping. The evidence for pairing beyond s-wave has ordinary explanations that are not excluded. The single most important reason is that no measurement identifies which electrons, in which layer, give each spectrum.

**In plain language.** The researchers measured how the superconducting energy gap looks from two directions in two layered crystals and found that it looks different. That observation stands. Explaining it as two kinds of electrons, matched by computer calculations, and pointing to an exotic kind of superconductivity goes further than the data show.

## 2. What the paper establishes

- The compounds host strongly doped, weakly coupled NbSe2 layers, on the basis of earlier work (A-01, A-02), and cleavage gives an NbSe2-terminated surface (A-03).
- The resistive transitions are near 4.1 K and 1.2 K (A-05).
- In eight 1T2H samples Tc rises with the resistance ratio; digitizing the inset gives r of about 0.84 (A-06).
- Basal-surface spectra of 1T2H show a gap far narrower than the BCS value (B-01), and the glued-flake spectrum shows a hard gap whose peaks match a 0.62 meV BCS gap (B-07). These are technically attractive measurements: two tunneling geometries on a material that is hard to probe from the side.
- The calculated average gaps convert to 3 K and 6 K in the BCS relation (C-04), and the prediction of a larger K-pocket gap in NbSe2 monolayers is in the literature (D-08). Topological pairing is a reasonable prospect for later work (D-10).

## 3. Main problems

### 3.1 Critical

#### I-1: Calculated and measured gaps do not agree quantitatively (C-07)

The text and abstract say the features are in quantitative agreement with anisotropic Migdal-Eliashberg gaps. Fig. 5 gives 0.40-0.50 meV (1T1H) and 0.86-0.96 meV (1T2H). Fig. 4 gives about 0.62-0.67 meV (1T2H edge) and 0.25-0.3 meV (basal), and about 0.2-0.3 meV for 1T1H. The calculated values exceed the measured ones by factors of about 1.4 to 3, and the calculated Γ-to-K contrast (about 10-20%) is far smaller than the basal-to-edge contrast in 1T2H (a factor of about 2.5). The studied 1T2H samples have a reduced Tc (4.1 K against 5.5-5.7 K in earlier crystals), which could account for part of the 1T2H edge discrepancy, but not for the 1T1H one or for the contrast between geometries. What survives is only a qualitative ordering (C-08). Resolution: simulate dI/dV from the calculated gaps, with temperature and broadening, over the measured spectra, or withdraw "quantitative".

#### I-2: Pairing beyond s-wave is not shown (D-02)

The argument rests on a fragile Γ gap and on sensitivity to non-magnetic disorder. Neither premise is established (I-3, I-4). The paper itself says magnetic impurities in an s-wave superconductor could explain the data (p. 6) and that the experiments cannot discriminate order parameters (p. 7). The edge spectra are BCS-like. Multiband s-wave NbSe2 also loses Tc under non-magnetic disorder (C-012), though by much less (about one third) than the spread of Tc reported here. Resolution: phase-sensitive evidence, such as bound states at identified non-magnetic defects or quasiparticle interference.

### 3.2 Major

#### I-3: Assignment of the two spectra to Γ and K pockets (B-04, B-05, B-08, D-01, D-09)

The argument is that c-axis tunneling favors small in-plane momentum (Γ) and edge tunneling favors K. Vacuum decay does favor small momentum, and calculations for monolayer NbSe2 give the Γ sheet the larger Se pz weight on average, with hot spots on the K sheets (C-005); no tunneling weight is calculated for these compounds. Three points weigh against the simple mapping. In 2H-NbSe2 the cited work [19] reports the large gap dominant along c and the small one along a/b, with a Se-derived pocket essential (abstract only read, C-003); the Se pocket is reported absent in the misfit (C-001), so the mapping there needs its own calculation. A closed Γ contour also has states with zero transverse momentum on edge faces, yet the edge spectrum of 1T2H is hard. And the surfaces differ in more than direction. What stands is that the spectrum depends on the face probed. "Multigap" and "unconventional" platform statements (D-01, D-09) inherit this.

#### I-4: The disorder argument (A-07, D-03)

The drop in Tc (onset 5.3 to 1.5 K) among samples of nearly the same XRF composition is large, but a correlation with resistance ratio does not show that the scatterers are non-magnetic (XRF cannot exclude dilute magnetic impurities, as p. 6 concedes) or that pair breaking is the cause: La vacancies can also change doping (shown for 1T1H, C-001; inferred for the 1T2H samples). The statement that conventional superconductors are immune holds for isotropic single-gap pairing at fixed doping; irradiated 2H-NbSe2 loses Tc (by about one third) and was explained with multiband s-wave gaps (C-012). Resolution: Hall density and trace analysis on the same samples.

#### I-5: The 1T1H spectra: size of the gap and surface layer (B-03, B-06)

The paper compares a 0.2 meV basal gap with a BCS value of 0.23 meV. For Tc = 1.2-1.3 K, 1.764 kB Tc is 0.18-0.20 meV. The basal peaks (±0.23 mV) are close to those of the BCS reference curve (±0.25 mV); what differs is the depth. The edge peaks (-0.31, +0.28 mV) are about 1.3 times wider than the basal ones, not "much larger". The authors' earlier papers state that the top NbSe2 layer of cleaved 1T1H gets half the bulk doping (C-001, C-002), so the basal spectrum probes a layer unlike the bulk, an alternative the paper does not raise (half doping alone does not predict the sign of the change in gap). Resolution: fitted gaps for all spectra and a basal measurement on a bulk-like layer.

#### I-6: Agreement of calculated Tc depends on μ* (C-01, C-05)

Allen-Dynes gives 1 K and 5.4 K against 1.2 and 4.1 K on the studied samples (-17% and +32%). With λ = 0.52 and 0.74, moving μ* from 0.15 to 0.10 or 0.20 multiplies Tc by 2.3 or 0.28 (1T1H) and 1.5 or 0.57 (1T2H). The values do agree at μ* = 0.15, and 5.4 K is close to the 5.7 K of earlier crystals, but this is not a parameter-free test. The cited source for a large μ* needed 0.28 for bulk NbSe2 (C-011). The threefold gap between the two methods for 1T1H is attributed to anisotropy, but the computed gap varies by only ±11%; a different effective μ* at the Matsubara cutoff is a more likely cause (hypothesis, testable with an isotropic run at the same settings).

## 4. Minor and cosmetic points

- The 1T2H resistivity (residual about 49 µΩ·m) implies a summed kF·l of about 0.5 per layer and a 300 K mobility near 0.06 cm²/Vs; the unit is probably µΩ·cm (inference; C-013). The resistance ratio is unaffected.
- "Gap filling 50% to 80%" versus 40-70% in Fig. 4 (B-02).
- The side-surface image does not clearly show a single-layer minimum stripe width (A-04).
- Inset Tc span 1.2-5.6 K versus "5.3 K down to 1.5 K" (A-06).
- Chiral order parameters are disfavored, not excluded: no spectrum across an atomically defined step edge is shown, and the side faces are a fractured surface and a glued flake of unverified orientation (D-04).
- The factor of three between the two Tc estimates for 1T1H does not show strong anisotropy: the computed gap varies by only ±11% (C-05).
- The nodal i-wave candidate has nodes through the K pockets, hard to reconcile with a hard K gap (D-05).
- λ/N(EF) "nearly constant" without N(EF) values (C-06).
- Agreement of Tc is weak support for the computed electron-phonon coupling (C-02); Γ-below-K ordering is mixed for the outer Γ sheet of 1T2H (C-03, C-08).
- Refs [5-7] do not report the pairing proposal they are cited for (D-06); neither [7] nor [10] reports collective modes (D-07).
- The SI uses 0.46 e per Nb for 1T2H where the main text quotes 0.6; which was used in Fig. 5 should be said.
- No experimental methods section, sample table, spectrum statistics or data statement.

## 6. References

[11] and [12] support the background on doping and Ising protection, and also contain the half-doping statement about the top layer. [19] supports probing other directions but maps gaps to directions the other way (abstract only). [32] supports the candidate functions. [30] supports weak Coulomb renormalization, not the value 0.15. [8] supports the theory statement; [9] could not be confirmed for it. [5], [6] and [7] do not support the sentences they are attached to; [10] supports the triplet part only.

## 7. Methods

Sound: two tunneling geometries, sub-kelvin spectra, a hard edge gap, and a clearly specified DFT model that ranks the two Tc values correctly. Gaps: no tunneling-weight analysis; surface layer not shown to be bulk-like; spectra not fitted and experimental parameters not given; no sample table; resistivity unit; no μ* or spin-orbit sensitivity study; no experimental methods or data statement.

## 8. What would settle the open questions

1. Simulated dI/dV from Δ(k) with tunneling matrix elements for both faces (smallest set for I-1, with I-3).
2. Quasiparticle interference or defect spectroscopy on a surface with bulk-like doping (smallest set for I-2).
3. Basal and edge spectra on the same crystal, with temperature and field dependence and fit parameters.
4. Hall density, magnetic trace analysis and Tc criterion for the eight transport samples.
5. μ* scan and matched isotropic and anisotropic Eliashberg runs, with spin-orbit coupling.
6. Line spectroscopy across defined layer edges.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: decoupled, strongly doped NbSe2 sheets | established |
| B-08: small Γ gap, hard K gap matching Tc | established in part |
| D-01: anisotropic multigap state on Γ and K | established in part |
| C-07: quantitative agreement with calculated gaps | contradicted |
| D-03: strong sensitivity to non-magnetic disorder | established in part |
| D-02: pairing beyond s-wave, possibly topological | not established |
| D-09: platform for multigap unconventional superconductivity | established in part |
| C-01: calculated Tc agrees with experiment | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Decoupled, doped NbSe2 sheets in a 3D crystal | 2 | Supported | none | Medium |
| A-02 | 0.6 e per NbSe2 and 0.3 eV shift | 1 | Supported | none | Medium |
| A-03 | Cleaved surfaces are NbSe2 terminated | 1 | Supported | none | High |
| A-04 | Stripe width equals one structural layer | 1 | Partially Supported | Minor | Medium |
| A-05 | Nominal Tc 4.1 K and 1.2 K | 1 | Supported | none | High |
| A-06 | RRR correlates with Tc | 1 | Supported | none | High |
| A-07 | Correlation unexpected for conventional BCS | 2 | Partially Supported | Major | High |
| B-01 | 1T2H c-axis gap smaller than BCS | 2 | Supported | none | High |
| B-02 | Gap filling 50% to 80% | 1 | Partially Supported | Minor | High |
| B-03 | 1T1H c-axis gap "0.2 meV" against BCS "0.23 meV" | 2 | Partially Supported | Major | High |
| B-04 | c-axis tunneling probes mainly Γ | 2 | Partially Supported | Major | Medium |
| B-05 | Side geometry favors K | 2 | Partially Supported | Major | Medium |
| B-06 | 1T1H side gap "much larger and full" | 2 | Partially Supported | Major | High |
| B-07 | 1T2H hard gap matches BCS 4 K | 2 | Supported | none | Medium |
| B-08 | Small Γ gap, hard K gap (conclusion) | 2 | Partially Supported | Major | Medium |
| C-01 | Allen-Dynes Tc agrees with experiment | 2 | Partially Supported | Major | Medium |
| C-02 | FET model captures the electron-phonon coupling | 2 | Partially Supported | Minor | Medium |
| C-03 | Γ gap lower than K gaps (calculated) | 1 | Partially Supported | Minor | Medium |
| C-04 | ME average gaps imply Tc of 3 K and 6 K | 1 | Supported | none | High |
| C-05 | Factor 3 shows pronounced anisotropy | 2 | Unsupported | Minor | Medium |
| C-06 | λ/N(EF) nearly constant | 2 | Unsupported | Minor | High |
| C-07 | Quantitative agreement with calculated gaps | 2 | Contradicted | Critical | High |
| C-08 | Stronger pairing on K in accordance with observation | 2 | Partially Supported | Minor | Medium |
| D-01 | Anisotropic multigap state with Γ and K gaps (abstract) | 2 | Partially Supported | Major | Medium |
| D-02 | Beyond s-wave, potentially topological | 3 | Unsupported | Critical | Medium |
| D-03 | Strong sensitivity to non-magnetic disorder | 2 | Partially Supported | Major | High |
| D-04 | Chiral order parameters excluded by gapped edges | 3 | Partially Supported | Minor | Medium |
| D-05 | Candidate nodal i-wave singlet | 3 | Partially Supported | Minor | Medium |
| D-06 | Refs [5-7] on Ising-favored unconventional pairing | 1 | Partially Supported | Minor | High |
| D-07 | Prior signatures of triplet channels and collective modes | 1 | Partially Supported | Minor | High |
| D-08 | Theory predicts dominant K gaps | 1 | Supported | none | Medium |
| D-09 | Platform for multigap, unconventional superconductivity | 3 | Partially Supported | Major | Medium |
| D-10 | Route toward topological pairing | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Samuely T. et al., PRB 108, L220501 | full text (preprint) | confirmed |
| C-002 | Samuely P. et al., PRB 104, 224507 | full text (preprint) | confirmed |
| C-003 | Noat et al., PRB 92, 134510 | abstract | confirmed |
| C-004 | Haniš et al., PRB 110, 104502 | full text (preprint) | confirmed |
| C-005 | Das et al., npj Comput. Mater. 9, 66 | full text (preprint) | confirmed |
| C-006 | Wickramaratne et al., PRX 10, 041003 | full text (preprint) | unverified for the gap-distribution statement |
| C-007 | Ugeda et al., Nat. Phys. 12, 92 | full text (preprint) | confirmed |
| C-008 | Kuzmanović et al., PRB 106, 184514 | full text (preprint) | confirmed |
| C-009 | Qian et al., Science 346, 1344 | full text (preprint) | confirmed |
| C-010 | Fei et al., Nat. Phys. 13, 677 | full text (preprint) | confirmed |
| C-011 | Sanna et al., npj Quantum Mater. 7, 6 | full text | confirmed |
| C-012 | Cho et al., Nat. Commun. 9, 2796 | full text (preprint) | confirmed |
| C-013 | Gunnarsson, Calandra, Han, Rev. Mod. Phys. 75, 1085 | full text (preprint) | confirmed |

## Appendix C: Limits of this review

- Ref. [19] was read only as an abstract; the repository copies are blocked by this environment's network policy.
- Most sources were read as arXiv preprints, not published versions.
- No raw data are available; values from figures were read by eye (about ±0.03 mV on spectra) or digitized (inset).
- Experimental parameters (broadening, lock-in amplitude, electron temperature) are not given, so no independent Dynes fit was made.
- The Dynes and Allen-Dynes estimates here are this review's own simplified calculations.
- The core checklist benchmark sources are not relied on for any finding and were not opened.
