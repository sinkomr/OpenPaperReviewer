# Phase 5: Methods deep-dive

## Topic 1: XPS peak fitting

**What the paper does.** One Nb 3d model (metal, NbO, NbO₂, Nb₂O₅ doublets, Shirley background), constraints in Table S1; errors are CasaXPS fit uncertainties (Figs. 1–3, S1, S3, S4).

**What standard practice requires.** Good practice in peak fitting [C-011, abstract]; stated, physically justified constraints and a disclosed model (reviewer's judgement of what that includes).

**Assessment.** Sound for the large contrasts. The model is disclosed. Gap: no component for Cl-bonded Nb or Nb₂O, so small NbO/NbO₂ values may absorb other states; no O 1s or Al 2p used as a check.

**Claims affected.** A-04, A-05.

**What would close it.** O 1s, Al 2p and Cl 2p fits, and a test of the component areas against an extended model.

## Topic 2: Controls

**What the paper does.** Air-exposed and 0-pulse (250 °C, "cool") XPS controls; an untreated film for transport and XRD.

**What standard practice requires.** A comparison in which the claimed effect should be absent, under the same conditions.

**Assessment.** Sound for the 250 °C pulse series. Gap: no NbCl₅-free control for the temperature series, for transport, XRD or depth profiling, and no blank for RGA. Without it, heating and etching cannot be separated in the transport changes.

**Claims affected.** A-08, C-07; note on B-02, F-04.

**What would close it.** 0-pulse films with the "vent" protocol at 180 and 250 °C, measured by XPS, transport and XRD; a sample-free RGA run.

## Topic 3: Electrical transport

**What the paper does.** Tc (50%), ΔTc, RRR and ρ(300 K) for one film per condition (Table S2).

**What standard practice requires.** Stated geometry and thickness for absolute resistivity; consistency with Matthiessen's rule.

**Assessment.** Tc and RRR are sound and agree with each other: at 250 °C the Tc drop (1.9 at.% O equivalent) and the rise in ρ(10 K) (1.8 at.%) match, using 0.93 K and 5.2 µΩ·cm per at.% O [C-002]. ρ(300 K) has a gap: ρ(300)−ρ(10) ranges from 13 to 22 µΩ·cm in pieces of one film, so the absolute values carry an unstated uncertainty. The O estimate is therefore rough for the resistivity route.

**Claims affected.** C-03, D-04.

**What would close it.** Per-coupon thickness and geometry.

## Topic 4: Depth profiling and oxygen

**What the paper does.** 500 eV Ar⁺ XPS profiles of the reference and one 10-pulse, 250 °C film (Fig. 7).

**What standard practice requires.** Stated quantification and detection limit; an independent check for a dissolved impurity (unverified judgement).

**Assessment.** Gap. 3–14 at.% dissolved O would, extrapolating linearly, lower Tc by about 3–13 K [C-002], against 0.95 K observed. An ordinary source of O exists and can be estimated: a 5 nm Nb₂O₅ layer spread through 200 nm of Nb gives about 2 at.%, and with D from [C-001] (D₀ = 0.075 cm²/s, Eₐ = 119.9 kJ/mol) √(Dt) for the about 40 min of the temperature-series protocol is about 140 nm at 250 °C (about 210 nm for the roughly 90 min of the 10-pulse film's protocol) and about 17 nm at 180 °C (the latter below the fitted temperature range).

**Claims affected.** D-03, D-04, C-07.

**What would close it.** SIMS profiles of thermal-only, treated and untreated films.

## Topic 5: XRD

**What the paper does.** Two reflection orders out of plane and in plane; spacings from peak positions (Figs. 5, 6).

**What standard practice requires.** Stated peak fitting and offset correction, and separation of strain from composition (reviewer's judgement); stress analysis by diffraction needs its own measurement strategy and model [C-012, abstract].

**Assessment.** Sound for the out-of-plane shift at 250 °C, visible by eye. Gap: fitting and "angular-offset corrections" are not described; Nb 1̅10 overlaps sapphire 110; rocking curves are quoted but not shown.

**Claims affected.** D-01, D-02.

**What would close it.** Fit details, uncertainties and rocking curves.

## Topic 6: Replication, uncertainty and availability

**What the paper does.** Sample and area counts are printed under Figs. 2, 3, S4; other series have one sample per condition. No data or code statement.

**What standard practice requires.** Named replicate numbers and accessible data.

**Assessment.** The counts are well disclosed. Gap: several conditions, all transport and all XRD rest on one sample; XRR data are absent; no data statement.

**Claims affected.** A-04, B-03, F-02, F-03.

**What would close it.** Replicate films at 180 °C; deposit spectra, R(T) and diffraction data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | uncertainties carried through | departs | Topics 3, 6; C-03 |
| P-3 | NbCl₅-free and blank controls | departs | Topic 2 |
| P-4 | ordinary alternatives tested | departs | A-08, C-07 |
| P-5 | processing steps described | departs | Topics 1, 5 |
| P-6 | conclusions match results | departs | F-02, F-03 |
| P-7 | more than one method | departs | Topic 1; F-04 (chemistry is XPS only) |
| P-8 | internal agreement | departs | C-06; A-10 |
| P-9 | independent samples | departs | Topic 6 |
| P-10 | XPS model constraints | not enough detail to tell | Topic 1 |
| P-11 | depth-profile quantification | departs | D-03 |
| P-12 | Tc/ρ consistent with impurity level | complies | D-04; Topic 3 (departs for Fig. 7 values) |
| P-13 | Matthiessen consistency | departs | C-03 |
| P-14 | XRD fitting | not enough detail to tell | Topic 5 |

## Effect on verdicts

No verdict changed.

## Sources opened or cited by the review

| Id | Source | Identifier and where read | Access | Quotation |
|---|---|---|---|---|
| C-001 | Lechner et al., RF surface resistance tuning of superconducting niobium via thermal diffusion of native oxide (arXiv 2021) | arXiv:2106.06647, https://arxiv.org/pdf/2106.06647 | full_text | "to be 0.075 ± 0.005 cm2/s" |
| C-002 | DeSorbo, Effect of Dissolved Gases on Some Superconducting Properties of Niobium, Phys. Rev. 132, 107 (1963) | doi:10.1103/PhysRev.132.107 (abstract via api.openalex.org) | abstract | "decreasing Tc by 0.93°K per at.%; while increasing the resistivity in the normal state by 5.2 μΩ cm per at.%" |
| C-003 | Koch et al. (paper ref [26]) | doi:10.1103/PhysRevB.9.888 | abstract | "Oxygen in solid solution lowers the Tc of niobium." |
| C-004 | Delheusy et al. (ref [6]) | doi:10.1063/1.2889474 | abstract | "surplus subsurface oxygen gets dissolved into the bulk" |
| C-005 | Prudnikava et al. (ref [22]) | doi:10.1088/1361-6668/ad4825, https://arxiv.org/pdf/2312.06529 | full_text | "the native-oxide layer represents an oxygen source" |
| C-006 | Zheng et al. (ref [13]) | doi:10.1063/5.0082755, https://arxiv.org/pdf/2201.01776 | full_text | "exceeding the performance of unpassivated samples by a factor of four" |
| C-007 | Knapas et al. (ref [20]) | doi:10.1002/cvde.200906795 | abstract | "NbCl5 is found to etch the Nb2O5 film producing volatile NbOCl3." |
| C-008 | Ham et al. (ref [23]) | doi:10.1016/j.apsusc.2021.151282 | metadata | none |
| C-009 | Liu et al. (ref [27]) | doi:10.1088/1674-1056/adb26c | abstract | "by the controllable introduction of interstitial oxygen atoms" |
| C-010 | Verjauw et al. (ref [11]) | doi:10.1103/PhysRevApplied.16.014018, https://arxiv.org/pdf/2012.10761 | full_text | "Nb2O5 is the only surface oxide that grows significantly" |
| C-011 | Major et al., Practical guide for curve fitting in x-ray photoelectron spectroscopy, J. Vac. Sci. Technol. A (2020) | doi:10.1116/6.0000377 | abstract | "describes good practices for peak fitting" |
| C-013 | Ciovati, Appl. Phys. Lett. 89, 022507 (2006) | doi:10.1063/1.2220059 | abstract | "An improved oxygen diffusion model for the niobium-oxide system is proposed" |
| C-012 | Welzel et al. (ref [29]) | doi:10.1107/S0021889804029516 | abstract | "successful diffraction stress analysis is only possible if an appropriate grain-interaction model is applied" |
| C-014 | Corrigendum to ref [22] | doi:10.1088/1361-6668/adbce1 | abstract | "This re-evaluation does not affect the validity of the paper's statements or conclusions." |
| C-015 | Kalboussi et al. (ref [17]) | doi:10.1063/5.0202214, https://arxiv.org/pdf/2402.04137 | full_text | "The partial reduction of the Nb2O5 to sub-oxides is caused by the ALD deposition temperature of 250 °C" |
| C-016 | Ojala et al. (ref [24]) | doi:10.1039/D4TC03488K (abstract via api.openalex.org) | abstract | "NbCl5 was found to be a highly selective vapor phase etchant for Ta2O5" |
| C-017 | Mahuli et al. (ref [18]) | doi:10.1021/acsnano.5c14022, https://arxiv.org/pdf/2506.17474 | full_text | "These improvements were found to be sustained over several months." |
