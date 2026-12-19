# 00 Extraction

## 1. Bibliographic header

- **Title:** Bulk Superconductivity in Rocksalt LaN1−x
- **Authors (as printed):** Caeli Benyacko, Lin-Ding Yuan, Josiah A. Turner, Laila Reimanis, Siyuan Ji, Cheng Li, Erick A. Lawrence, Hanna Z. Porter, James M. Rondinelli, Stephen D. Wilson
- **Affiliations (as printed):** (1) Materials Department, University of California Santa Barbara; (2) Department of Materials Science and Engineering, Northwestern University; (3) Neutron Scattering Division, Spallation Neutron Source, Chemical Sciences Division, Oak Ridge National Laboratory
- **Venue:** arXiv preprint, cond-mat.supr-con
- **Identifier:** arXiv:2609.23213
- **Version reviewed:** v1 (submitted 19 Sep 2026; PDF dated September 22, 2026), 8 pages, 5 figures, 1 table
- **Public:** yes (arXiv, CC BY 4.0)
- **Notices:** the arXiv landing page (https://arxiv.org/abs/2609.23213, opened 2026-12-13) shows a single version, no withdrawal notice, no journal reference, and no ancillary files.

## 2. Abstract (verbatim)

"We report the synthesis and characterization of lanthanum nitride by direct reaction of lanthanum metal with high pressure nitrogen gas in a laser floating-zone furnace. Combined synchrotron X-ray and neutron diffraction measurement verifies a rocksalt structure with stoichiometry LaN0.94 , consistent with first principles prediction that LaN is dynamically unstable in the stoichiometric limit. Electrical transport, heat capacity, and magnetization measurements show that LaN0.94 is metallic with a superconducting transition at Tc = 5.95 K. Our data establish LaN as the first bulk superconducting member of the rare earth mononitride family and motivates future exploration of the series using the unique processing space afforded by high-pressure optical reactors."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| I. Introduction | pp. 1–2 | Rare-earth mononitrides background; SmN film SC; LaN electronic-structure debate; earlier partial SC below ~1.3 K [21]; d-spacing near-coincidence with FCC La; motivation for floating-zone synthesis; summary of results. |
| II.A Synthesis | p. 2 | HPLFZ procedure (Ar purges, hot purge, 3000 psi N2, 840 W melt, ~30 min hold, quench); Ar-melted La control rod. |
| II.B Heat capacity, transport, magnetization | pp. 2–3 | PPMS and MPMS-VSM; sample handling and air exposure; 10 Oe ZFC/FC protocol; transport excitation 2.6 mA, 33.5 Hz. |
| (II.C header missing) / "D. Computational Methods" | p. 3 | VASP/PBE, PAW, 520 eV, 9×9×9 k-mesh; phonopy finite displacement 2×2×2; DFPT Born charges / dielectric tensor for non-analytic correction; convergence tests. |
| "X-ray and Neutron Powder Diffraction" (printed after the computational subsection, labelled III in the extracted text) | p. 3 | I11 Diamond, 25 keV, 0.1 mm quartz capillary; POWGEN SNS, 0.479 g in V can, 0.8 Å centre wavelength. |
| III. Results | pp. 3–6 | Diffraction refinements; DFT bands and phonons (stoichiometric unstable; La27N26 SQS stable); ρ(T); Cp; magnetization with paramagnetic Meissner effect; Hc2(T). |
| IV. Discussion | p. 6 | Synthesis advantages; Ar-melted La control (Tc ≈ 4.9 K); comparison with α-La, β-(FCC) La, LaO, La monochalcogenides; hypothesis of FCC-La-sublattice phonon role; prior failures to detect SC; weak Cp anomaly; N vacancies. |
| V. Conclusion | p. 6 | Summary; type-II SC below 5.95 K; first bulk SC in LnN series. |
| Acknowledgments, References [1]–[45] | pp. 7–8 | |

## 4. Figures, tables and numbered equations

- **Fig. 1** (p. 2): crystal structures of refined LaN0.94 and FCC La with La–La distances (3.747/5.299 Å vs 3.750/5.304 Å). Supports the argument that the two phases share nearly identical La sublattices.
- **Fig. 2** (p. 2): (a) synchrotron XRD with Rietveld fit, LaN + ≈1 wt.% "La (HCP)", reduced χ² = 5.99 (wR = 4.032); (b) neutron diffraction with single-phase LaN fit, χ² = 3.35 (wR = 4.935). Supports phase purity and the N occupancy. In (b), only all-even reflections are visibly present; the all-odd positions (e.g. (111) near Q ≈ 2.05 Å⁻¹) carry tick marks but no visible peak.
- **Table I** (p. 4): neutron-refined parameters, a = 5.2990(2) Å, La occupancy fixed 1.000, N occupancy 0.943(2), U values; caption gives χ² = 3.27, wR = 4.935. Supports the stoichiometry LaN0.94.
- **Fig. 3** (p. 4): DFT (a) bands of stoichiometric LaN, (b) bands of FCC La, (c) phonons of stoichiometric LaN with an imaginary branch down to about −6 THz at Γ, (d) unfolded phonon spectral function of "LaN0.963" (La27N26 SQS). Supports the dynamical-instability argument.
- **Fig. 4** (p. 5): (a) ρ(T), 2–300 K, ~270 µΩ cm at 300 K, ~115 µΩ cm just above Tc, sharp drop to zero, inset "Tc = 5.95 K" (caption says 5.9 K); (b) Cp/T vs T² with fit line above Tc (fit drawn from T² ≈ 36 to 100 K²) and an anomaly peaking near T² ≈ 30 K²; (c) 4πχ ZFC reaching ≈ −1.15 and FC ≈ +0.05 at 10 Oe. Supports metallicity, SC, and the "bulk" claim.
- **Fig. 5** (p. 5): (a) ρ(T) at fields 0–0.8 T; (b) Tc(H) (zero-resistance onset) with GL fit, Hc2 = 1.15 T, fit Tc = 5.71 K. Supports type-II character and the distinction from FCC La.
- **Equation (unnumbered, p. 6):** Hc2(T) = Hc2(0)(1 − (T/Tc)²)/(1 + (T/Tc)²).
- **Fit form (unnumbered, p. 4):** Cp(T)/T = γe + βT², γe = 3.86 ± 0.05 mJ mol⁻¹ K⁻², β = 0.29 ± 0.01 mJ mol⁻¹ K⁻⁴.

## 5. Methods summary

- **Samples:** polycrystalline LaN from La rods (Thermofisher 99.9%, 0.25 in diameter) melted under 3000 psi N2 in a high-pressure laser floating-zone furnace at 840 W for ~30 min, then quenched; handled in Ar glovebox. Control: identical La rod melted under 3000 psi Ar (melts at 98 W).
- **Diffraction:** synchrotron XRD at Diamond I11, 25 keV, capillary; neutron powder diffraction at POWGEN, 0.479 g, 300 K. Rietveld refinement (software not stated). Refinement details (refined parameters, absorption correction, constraints, correlations between N occupancy, scale and U) not stated. Detection limit for an FCC-La or other secondary phase in the neutron data not stated.
- **Transport:** PPMS AC transport, 2.6 mA at 33.5 Hz, silver-paint contacts; contact geometry (4-probe?), sample dimensions and geometric-factor uncertainty not stated. Tc criterion for "5.95 K" not stated in Fig. 4; Fig. 5 uses onset of zero resistance.
- **Heat capacity:** PPMS, N-grease; "Air exposure was maximum for this measurement"; sample mass, addenda subtraction and fit range not stated (fit line drawn above Tc only). "Multiple samples were measured" but only one curve shown.
- **Magnetization:** MPMS VSM, 10 Oe ZFC/FC, 2–10 K, sample in GE varnish; sample mass/volume, density used, and demagnetization correction not stated. M(H) at 2 K "to confirm the presence of diamagnetic behavior" is described but not shown.
- **Sample identity across measurements:** pieces "cut from the HPLFZ melts" for transport/Cp/magnetization; powder for diffraction. Whether the same melt was used for each measurement is not stated; number of melts not stated.
- **DFT:** VASP 6, PAW, PBE, 520 eV, 9×9×9 k-mesh; phonons by finite differences (2×2×2 supercell, 0.015 Å) and DFPT for Born charges and ε∞ used as non-analytic correction; La27N26 SQS unfolded; convergence tests listed. Treatment of the non-analytic correction for a (semi)metal not discussed. Electron–phonon coupling not calculated.
- **Statistics:** fit uncertainties given for γ, β, lattice parameter and N occupancy; no uncertainty on Tc or Hc2(0).

## 6. Supplementary material

None supplied; the arXiv page lists no ancillary files, and the main text refers to no supplementary item. Data mentioned but not shown: M(H) at 2 K; Ar-melted La control (Tc ≈ 4.9 K) data; the FCC-La-free "trial runs"; repeated Cp measurements on multiple samples; PME dependence on exposure time; the FCC-La refinement of the XRD data (χ² = 22.85 quoted, not shown).

## 7. Data and code availability

No data or code availability statement.

## 8. Headline claims

| ID | Claim (short) | Location | Tier |
|---|---|---|---|
| H-1 | LaN synthesised by direct reaction of La with high-pressure N2 in a laser floating-zone furnace | Abstract; §II.A; §IV | 1 |
| H-2 | Diffraction verifies rocksalt structure with stoichiometry LaN0.94 | Abstract; §III; Table I | 2 |
| H-3 | Samples are phase-pure (no FCC La) | §I; §III; §V | 2 |
| H-4 | Stoichiometric rocksalt LaN is dynamically unstable and dilute N vacancies stabilize it, consistent with the refined stoichiometry | Abstract; §III; Fig. 3; §V | 2 |
| H-5 | LaN0.94 is metallic / a semimetal | Abstract; §I; §III | 1 (metallic) / 2 (semimetal) |
| H-6 | LaN0.94 becomes superconducting at Tc = 5.95 K | Abstract; §III; §V | 2 |
| H-7 | The superconductivity is bulk (Cp anomaly, full volume fraction) | Title; Abstract; §III; Fig. 4 | 2 |
| H-8 | Type-II SC with Hc2 = 1.15 T, an order of magnitude above FCC La, distinguishing it from FCC-La inclusions | §III; §IV; §V | 2 |
| H-9 | LaN is the first bulk superconducting member of the rare-earth mononitride family | Abstract; §V | 2 |
| H-10 | A lattice mode of the FCC La sublattice plays a key role in pairing (conventional BCS) | §IV | 2 |

## 9. Open questions

- Q-1: Which sample(s) were used for each measurement, and were diffraction, transport, Cp and magnetization performed on the same melt?
- Q-2: What is the detection limit of the neutron data for FCC La or other La-bearing secondary phases (La2O3, La(OH)3, LaO), and was a two-phase refinement attempted?
- Q-3: How was the N occupancy separated from scale factor, absorption and U in the neutron refinement, and how robust is 0.943(2) to those choices?
- Q-4: Why does Table I give χ² = 3.27 while Fig. 2 caption gives χ² = 3.35 for the same refinement?
- Q-5: What Tc criterion gives 5.95 K (inset Fig. 4a) versus 5.9 K (Fig. 4 caption) versus 5.71 K (GL fit) versus the Cp anomaly near T ≈ 5.5 K (T² ≈ 30 K²)?
- Q-6: Is the Cp data below Tc consistent with entropy balance given γe = 3.86 mJ mol⁻¹ K⁻²? Below the anomaly Cp/T stays well above the extrapolated normal-state line down to the lowest point (T² ≈ 8 K²).
- Q-7: What is ΔC/γTc, and is it compatible with a full superconducting volume?
- Q-8: Was the ZFC susceptibility corrected for demagnetization, and how was sample volume determined? 4πχ ≈ −1.15 exceeds −1.
- Q-9: The FC curve shows no flux expulsion (positive signal); what supports the caption's "Meissner state"?
- Q-10: Is the FCC-La critical field cited (Hc ≈ 0.11 T, type-I) the right comparator for possible dirty or strained FCC-La inclusions, whose Hc2 could be larger?
- Q-11: How can transport alone "confirm" a semimetal (§I) rather than a metal (abstract)?
- Q-12: How were Born effective charges and ε∞ defined for a semimetal in the non-analytic correction, and does the instability survive without it?
- Q-13: Is the stoichiometric 27-La supercell (La27N27) unstable with the same settings, as a control for the SQS result?
- Q-14: Are there earlier reports of bulk SC in any rare-earth (including Sc, Y) mononitride that would bear on the "first" claim?
- Q-15: Methods subsection lettering is broken (C missing; "D. Computational Methods"; diffraction methods placed under "III"); "FZ" for field-cooled; "Ginzburg-Landua"; "La (HCP)" vs "dhcp".
- Q-16: No text addressed to a reviewer or AI system was found.

## 10. Summary

The authors melt lanthanum metal under 3000 psi nitrogen in a laser floating-zone furnace and obtain polycrystalline lanthanum nitride. Synchrotron X-ray and neutron powder diffraction show a rocksalt phase; the neutron refinement gives a nitrogen occupancy of 0.943, i.e. LaN0.94, with no visible secondary phase. DFT calculations find stoichiometric rocksalt LaN dynamically unstable and a 4% nitrogen-deficient structure stable. Resistivity is metallic and drops to zero below about 5.95 K; heat capacity shows a small anomaly near Tc; low-field ZFC magnetization shows full diamagnetic shielding, while field-cooled data show a paramagnetic Meissner effect. Field-dependent resistivity gives Hc2(0) ≈ 1.15 T, about ten times the critical field of FCC lanthanum, which the authors use to argue the superconductivity is not from La metal. They conclude LaN is the first bulk superconductor among rare-earth mononitrides and suggest an FCC-La-sublattice phonon drives pairing.
