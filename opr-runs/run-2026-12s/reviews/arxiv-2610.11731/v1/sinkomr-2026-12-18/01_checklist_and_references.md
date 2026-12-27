# Phase 1: Checklist and reference triage

Standard review; no user concerns (the request says there are none). Reference numbers [n] are the paper's.

## Part A: Checklist

Techniques the paper uses: (1) DC magnetometry of a plate crystal, FC/ZFC M(T) and M(H), including a CuBe/Daphne-7373 pressure cell in an MPMS; (2) identification of "inflection points" by dM/dT; (3) a thermally activated (blocking) model for domain-wall depinning; (4) DFT total-energy mapping of an interlayer exchange energy (PBE+D3, Quantum ESPRESSO) under pressure; (5) comparison of a calculated energy with a measured temperature via kB T ~ DeltaE; (6) EDX/XRD/STEM characterisation; (7) a thickness series in thin films (supplementary). Ad hoc items were written for (1)+(2), (3), (4)+(5) and for the physics of interlayer ordering in a quasi-2D magnet; none for (6) and (7), which are routine or not supplied.

Core-card items taken in full: all seven cards. Dropped as not applicable: C-STATISTICS 2 (no significance tests are used; the wording applies to effect sizes with uncertainties and is kept as P-6 under C-UNCERTAINTY); C-CONTROLS 2 (randomisation/blinding does not apply to this kind of measurement).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind Figs. 2-9 and the DFT inputs/outputs available, and is there a data and code statement? | C-AVAILABILITY 1 | whole paper (no statement given) |
| P-2 | Is the analysis described well enough to repeat: how dM/dT minima were located (smoothing, window), DFT input (moments, U, spin-orbit, lattice parameters, cell)? | C-AVAILABILITY 2, C-PROCESSING 1 | Figs. 2c, 3, 4a inset, 5; Sec. II; Fig. 8 |
| P-3 | Does each reported quantity (Tinf1, Tinf2, TC, Ms, Mr, DeltaE, composition) carry an uncertainty and a stated way of obtaining it? | C-UNCERTAINTY 1 | Figs. 3, 5, 7; p. 3, 8-10 |
| P-4 | Are uncertainties carried into derived quantities: pressure uncertainty, "36%", "about 40 K" and "about 25 K" changes, and the comparison of DFT to experiment in Fig. 9a? | C-UNCERTAINTY 2 | p. 5, 8, 10 |
| P-5 | Is the pressure calibration described (gauge, room-temperature versus low-temperature pressure, pressure drop on cooling, hydrostaticity of the medium, background of the cell)? | C-UNCERTAINTY 3 | p. 2, Figs. 4, 5, 7 |
| P-6 | Are conclusions stated as sizes with intervals (shift of Tinf per GPa with uncertainty) and not as "pronounced"/"remarkably large"? | C-STATISTICS 2 | p. 5, 8 |
| P-7 | For each headline interpretation (Tinf1 = domain-wall depinning; Tinf2 = interlayer ordering onset; TC = intralayer), is every ordinary alternative excluded by a measurement, not by argument? Alternatives: spin reorientation or anisotropy change, change of domain pattern with temperature (stripe/bubble), demagnetisation-limited response of a plate at 0.05 T, impurity/secondary phase, Fe-vacancy ordering, structural change. | C-CONTROLS 3 | Sec. III A-C |
| P-8 | Is there a control in which the anomaly should be absent and is shown absent (other than the 1 T curve and the unsupplied thin film)? E.g. a sample or condition with no interlayer-order onset, or a non-magnetic background run of the pressure cell. | C-CONTROLS 1 | Figs. 2b, 4; S2 |
| P-9 | Do tier-3 claims (Tinf2 is an interlayer-order onset; DFT predicts it; "predictive framework") rest on stronger evidence than a derivative feature plus one calculation? | C-EVIDENCE 1 | abstract, p. 8-10 |
| P-10 | Is there a second, independent kind of measurement of interlayer order (neutron, muSR, specific heat, critical scaling, domain imaging)? | C-EVIDENCE 2 | Tinf2 claims |
| P-11 | Does each abstract/conclusion sentence trace to a result at the same strength? | C-EVIDENCE 3 | abstract, Sec. IV |
| P-12 | Does any value lie beyond an established limit or best value (DeltaE "among vdW ferromagnets", TC pressure response, Stoner relation)? | C-EVIDENCE 4 | p. 7, 9 |
| P-13 | Are the same samples and values given everywhere (growth methods, composition, TC, Tinf values, pressures, 1.13 versus 1.50 GPa)? Which crystals carry the data? | C-CONSISTENCY 1 | whole paper |
| P-14 | Can quoted numbers be recomputed (36%; 19.6 meV to 227 K; "about 40 K", "about 25 K", "about 5 K", "2.5%")? | C-CONSISTENCY 2 | p. 5, 7, 8, 10 |
| P-15 | Do the figures show what the text says, with readable axes and units (dM/dT in arbitrary units; Fig. 4a inset noisy; Fig. 3 T'inf1)? | C-CONSISTENCY 3 | Figs. 2-5, 9 |
| P-16 | Are separate measurements distinct data (Fig. 2c versus the 0 GPa curve in Fig. 4a, both 0.05 T)? | C-CONSISTENCY 4 | Figs. 2c, 4a |
| P-17 | Is the number of independent crystals, and of pressure runs, stated, and is the unit of replication clear? Is every point in Fig. 5 from one crystal and one cell loading? | C-STATISTICS 1 | Fig. 5 |
| P-18 | Are analysis choices disclosed: how Tinf was assigned at each pressure, which pressures are shown, how the examples were chosen? | C-STATISTICS 3 | Figs. 4, 5 |
| P-19 | Is the scatter of the data in keeping with the noise (the dM/dT traces are noisy, yet Tinf values are given to about 1 K; the DFT energies form a perfectly straight line)? | C-STATISTICS 4 | Figs. 4a inset, 5, 8g |
| P-20 | Which steps lie between raw and plotted magnetisation (cell background subtraction, normalisation by mass, smoothing before differentiation) and are raw data shown? | C-PROCESSING 1, 2 | Figs. 4, 7 |
| P-21 | Do the inflection features survive other smoothing or differentiation choices? | C-PROCESSING 3 | Figs. 2c, 4a |
| P-22 | ad hoc (magnetometry of a plate): Is demagnetisation accounted for, and are M(T) features at 0.05 T along the c-axis of a mm-sized plate with strong PMA interpreted with the demagnetising factor? Benchmark: A. Aharoni, J. Appl. Phys. 83, 3432 (1998). | ad hoc | Figs. 2, 4 |
| P-23 | ad hoc (thermally activated blocking): Does the blocking-temperature picture require a dependence of the feature on measurement time (sweep rate or frequency), a distribution of barriers, and a value of ln(tau_m/tau_0) of order 25-30? Is the sign of the proposed effect of coupling on the barrier argued independently? Benchmark: S. Bedanta and W. Kleemann, J. Phys. D 42, 013001 (2009). | ad hoc | p. 6, Eq. (1)-(2) |
| P-24 | ad hoc (DFT exchange): Is the interlayer exchange extracted by energy mapping from enough configurations and with a stated spin Hamiltonian, normalisation (per interface, per area, per spin pair) and a convergence check; is the calculated compression validated against the measured c-axis? Benchmark: H. J. Xiang et al., Dalton Trans. 42, 823 (2013). | ad hoc | p. 2, 8, Fig. 8, Table I |
| P-25 | ad hoc (quasi-2D ordering): In a layered magnet with strong in-plane exchange (TC about 350 K), how does the 3D ordering temperature depend on the ratio of interlayer to intralayer exchange? Is a 3D transition expected about 100 K below the in-plane transition, and is the proposed kB Tinf2 ~ DeltaE scaling consistent with that dependence? Benchmark: C. Yasuda et al., Phys. Rev. Lett. 94, 217201 (2005). | ad hoc | p. 8, 10 |
| P-26 | Is the claim that experiments on interlayer-order onset temperature are "unexplored" correct, and are the closest prior pressure studies of the same material (the authors' own [43]) described with how this work differs? | C-EVIDENCE 3 (context) | p. 1 |

The four ad hoc benchmark sources are checked in Phase 7 as any other citation; their records were matched against Crossref during Phase 1 (title, first author, year). Whether each supports the item has not been judged yet.

## Part B: Reference triage

Record checks were done with `verify_citations.py` on 20 of the paper's references for which I could build a DOI (the paper gives no DOIs). A "matches" result compares first author, year and title; where the title was "not found in the reference text" the record's title was compared by hand and agrees unless noted. Notices: none of the 20 records carries a correction or retraction in Crossref. Not checked (no DOI built, or a source with no record available): [2], [3], [4]-[12] (except where listed), [15]-[17], [22], [23], [25]-[29], [32]-[38], [41], [43], [50]-[52], [54]-[56].

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [43] (= [41]) Iimori, Hu, Mitsuda, Kimura, Commun. Mater. 5, 235 (2024) | source of a result and a prior claim: pressure responses "consistent with our previous reports ... self-flux"; "we suggested that pressure enhances the interlayer magnetic coupling"; thin-film nucleation field; basis for the "intrinsic" claim | p. 1, 4, 6-7 | not checked (no DOI built); the same record appears twice as [41] and [43] | high |
| [28] (= [56]) M. Wang et al., npj 2D Mater. Appl. 8, 22 (2024) | source of a number and comparison: TC about 240 K monolayer to about 350 K bulk; also cited for inflection anomalies below TC and for interlayer-coupling dependence of TC | p. 1, 4, 9 | not checked (no DOI built); duplicated as [28] and [56] | high |
| [39] C.-K. Tian et al., Phys. Rev. B 99, 184428 (2019) | background: cited among "complex temperature-dependent magnetization ... Fe3XTe2 (X = Ge, Ga)" and for anomalies | p. 1 | mismatch of subject: the record title is "Domain wall pinning and hard magnetic phase in Co-doped bulk single crystalline Fe3GeTe2"; the paper's list prints "Fe3GaTe2" and the year 2019 predates the 2022 report of Fe3GaTe2 [48] | medium (relevant to the domain-wall-pinning interpretation) |
| [48] Zhang et al., Nat. Commun. 13, 5067 (2022) | benchmark: same temperature range of anomalies in crystals from other growth methods | p. 4 | matches | medium |
| [36]-[38] | benchmark: similar anomaly temperature ranges in Fe3GaTe2 from various growth methods | p. 1, 4 | not checked | medium |
| [49] Semwal and Kaul, Phys. Rev. B 68, 024410 (2003) | basis of a method: FC-ZFC irreversibility is associated with domain-wall pinning and spin freezing | p. 4 | matches (title compared by hand: "Irreversibilities in low-field magnetization of site-disordered Ni75Al25") | medium |
| [50]-[52] Stoner; Jung, Koo, Whangbo; Zha et al. | theoretical basis of the Stoner argument for TC and the DOS peak | p. 7-8 | [50], [51], [52] not checked | medium |
| [53]-[55] Yi et al. 2D Mater. 4, 011005; Zhu et al. Intermetallics 131, 107085; Cai et al. Adv. Phys. Res. 2, 2200089 | benchmark: interlayer antiferromagnetic ground state of Fe3GeTe2 | p. 9 | [53] matches; [54], [55] not checked ([55] is titled on spin-phonon interactions in Fe3GeTe2) | medium |
| [30], [31] Gati et al.; Valenta et al. | benchmark: pressure-sensitive anomalies below TC in VI3 | p. 10 | both match (titles compared by hand) | low-medium |
| [42] Kapeghian et al., Phys. Rev. B 109, 014403 (2024) | cited for pressure selectively tuning interlayer coupling while leaving intralayer interactions "relatively unaffected" | p. 1 | matches; the record's subject is NiI2 | medium |
| [44]-[47] Quantum ESPRESSO; Grimme D2 and D3 | basis of the DFT method | p. 2 | [44], [45], [46], [47] match | low |
| [24]-[27], [22], [23], [1], [18]-[21] | background for interlayer effects and layer-number dependence of TC | p. 1 | [1] matches on first author "Gong" (after my own mistaken DOI was corrected), [18]-[21], [24] match; [18] is printed with volume "12" while the record gives 18; [22]-[23], [25]-[27] not checked | low |
| [13], [14] Cao et al. | background (twisted bilayer graphene) | p. 1 | match | low |
| [2], [3] | background | p. 1, 11 | not checked; [2] is printed as "Nature 8, 47-52 (2018)" and [3] "C. Gon" (author misspelt) | low |
| [29], [32]-[35], [40] | background: anomalies in vdW magnets | p. 1 | [40] matches; others not checked | low |
| [4]-[12], [15]-[17] | background | p. 1 | not checked | low |

Priority is by the paper's reliance only.

Incomplete or placeholder citations in the text: none found. The reference list has two duplicated entries ([41] = [43], [28] = [56]), one reference whose printed volume is wrong ([18]), one misspelt author ([3] "C. Gon"), and one whose material in the printed list (Fe3GaTe2) differs from the record ([39], Fe3GeTe2).

Relevant work not cited (only where I can name a specific source and say why a reader would expect it): none that I can name with a verified record; I looked up the benchmark sources above, and they are listed as ad hoc benchmarks for the checks they serve.
