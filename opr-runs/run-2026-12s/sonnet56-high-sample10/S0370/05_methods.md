# Methods deep-dive

## Topic 1: preparation, composition and sample history

**What the paper does.** Arc melting with 5% extra Mn, anneals at 1073 K "for three and five days", ice-water quench, EDX (§II; Fig. 1(b-d)).

**What standard practice requires.** A stated heat treatment for each measured specimen and a composition with a defined uncertainty.

**Assessment.** Gap. It is not said which data come from which anneal, and disorder, the paper's control variable, depends on thermal history. The EDX error column has no unit, and no number of areas is given.

**Claims affected.** A-05, E-01.

**What would close it.** One specimen identified per data set; several-area EDX or ICP.

## Topic 2: powder XRD and Rietveld analysis

**What the paper does.** Cu Kα pattern, FULLPROF refinement, and simulated patterns for 25% and 50% exchange (Fig. 1(a)).

**What standard practice requires.** Agreement factors and refined occupancies, with competing disorder models compared; neutron data where scattering contrast is weak, as was done for the sister compound [C-001].

**Assessment.** Sound: simulating the superlattice lines against disorder level is a clear demonstration that (111) vanishes near 50% mixing. Gap: no agreement factors, occupancies or model comparison.

**Claims affected.** A-01, A-02, A-04, F-01.

**What would close it.** A table of R factors and occupancies; neutron diffraction.

## Topic 3: DFT and exchange couplings

**What the paper does.** VASP with PBE, ordered orderings compared by total energy, disorder by exchanging atoms in a small cell, Jij from TB2J (§II, §III.B).

**What standard practice requires.** A random-alloy representation (special quasirandom structures or a coherent-potential method) or several arrangements [C-004], and couplings summed with their multiplicities before statements about which sign dominates.

**Assessment.** Sound: three ordered site arrangements compared (Table S1), and the ordered moment agrees with the Slater-Pauling count. Gap: one periodic arrangement per disorder level; no J0 sums or ordering temperature; no Fe-Mn panel although the text singles out Fe-Mn; the main text studies Fe-Ru with Mn-Ge exchange while the Supplement also discusses Fe-Ru and Fe-Mn; an ordered Fe moment differs in sign between Fig. 7(a) and Table S2; the promised spin-dynamics results are absent.

**Claims affected.** B-03, B-06 to B-13, F-04, F-08.

**What would close it.** SQS or several cells; tabulated shell-resolved Jij and their sums; Monte Carlo TC.

## Topic 4: dc magnetometry and agreement between data sets

**What the paper does.** VSM, 2 to 300 K, up to 5 T: χ(T), M(H), Arrott plots (Figs. 4, 7).

**What standard practice requires.** One unit system, the same magnetisation from M(T) and M(H) at equal field and temperature, and disclosed offsets and fit windows.

**Assessment.** Gap, and the most serious one. M(H) reads 0.61 emu/g at 5 T (0.031 µB/f.u.), the text says 1.64 µB/f.u. (32 emu/g), χ(1 T) implies 1.79 µB/f.u. at 1 T, and the relaxation data read about 10 emu/g at 10 Oe. The 1 T inverse susceptibility is drawn about 5 units high without saying so. Fig. 4's y-axis labels and caption do not match its panels.

**Claims affected.** E-01, E-04, E-05, E-06, C-07, D-12.

**What would close it.** Raw moments and masses, and all panels replotted in one unit.

## Topic 5: ac susceptibility and its fits

**What the paper does.** Several frequencies, 50 to 85 K; Mydosh parameter, Arrhenius, critical slowing down, Vogel-Fulcher, Tholence (§III.D, Fig. 5).

**What standard practice requires.** A stated rule for Tf, χ′ as well as χ″, frequencies over several decades, fits with the correct variables, and uncertainties that include Tg and ν0 [C-002].

**Assessment.** Sound: several complementary analyses were attempted and the Arrhenius law is correctly rejected. Gap: Tf extraction unstated; six points over 1.8 decades; the critical plot corresponds to Tg = 72.4 K, not the stated 71.7 K; the Vogel-Fulcher abscissa is inverted, so Ea/kB, T0, the ratio and the Tholence value are wrong. χ′ shows no cusp, and no dc-field, memory or aging test separates glass from domain dynamics.

**Claims affected.** D-01 to D-13, F-07.

**What would close it.** Refit with 1/ln(ν0/ν), Tg fixed independently; wider frequency range.

## Topic 6: relaxation protocol

**What the paper does.** Zero-field cooling, wait of 10^6 s, 10 Oe applied, stretched-exponential fit at 10 and 40 K (§III.E, Fig. 6).

**What standard practice requires.** A protocol whose expected direction and size match the data.

**Assessment.** Gap. The protocol predicts a rise; the data fall; the size exceeds the demagnetisation bound at 10 Oe for any ordinary sample shape.

**Claims affected.** D-12, D-13.

**What would close it.** The sequence file, and repeated runs with the units checked against M(H).

## Topic 7: heat capacity

**What the paper does.** Zero-field Cp, 2 to 300 K, Debye fit with a linear term (§III.C, Fig. 4(d), Supplement §3).

**What standard practice requires.** A lattice model that respects its own limit, a low-temperature Cp/T against T^2 plot, and a lattice reference or in-field data to isolate magnetic entropy.

**Assessment.** Gap. Data and fit pass 3nR, which the stated Debye model cannot; γ is quoted without a plot; the null result at the two temperatures is read in opposite ways for TC and Tf, and the Supplement contradicts the main text.

**Claims affected.** C-09 to C-13.

**What would close it.** Replotted data with units checked, the full fit expression, magnetic Cp after subtraction.

## Topic 8: uncertainties, availability and reporting

**What the paper does.** Errors on zν, Ea, T0 and β; none on Tf, Tg, µeff, θ or moments. No data or code availability statement was found.

**What standard practice requires.** Propagated uncertainties and a statement of where data and structures can be obtained.

**Assessment.** Gap. The quoted small errors on fit parameters exclude the dominant sources.

**Claims affected.** C-05, C-07, C-12, D-06, D-09.

**What would close it.** Data and input files deposited; errors with their sources.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability stated | departs | Topic 8 |
| P-2 | analysis repeatable as described | departs | Topics 3, 5 |
| P-3 | uncertainties carried and propagated | departs | Topic 8; D-06 |
| P-4 | calibration and sample mass | departs | Topic 4 |
| P-5 | control where effect is absent | departs | F-08, F-09 |
| P-6 | ordinary alternatives tested | departs | C-04, D-13 |
| P-7 | processing steps visible | departs | Topic 4; C-07 |
| P-8 | evidence proportionate, multiple methods | departs | D-13, C-04 |
| P-9 | abstract traces to results | departs | C-10, F-08, F-09 |
| P-10 | values within physical limits | departs | C-11, D-12 |
| P-11 | same samples and values throughout | departs | B-13, Topics 1, 3 |
| P-12 | derived numbers recomputable | departs | D-09, D-11, E-01 |
| P-13 | figures match text, units | departs | C-01, E-01, B-08 |
| P-14 | separate panels, different data | complies | by eye; no duplicate seen, no pixel comparison |
| P-15 | sample and repeat counts | departs | Topic 1 |
| P-16 | effect sizes and scatter | departs | D-01, D-02 |
| P-17 | analysis choices disclosed | departs | D-01, D-06 |
| P-18 | χ′ cusp at freezing | departs | D-03 |
| P-19 | fit forms and ranges | departs | D-06, D-09 |
| P-20 | domain dynamics excluded | departs | D-03, D-13 |
| P-21 | relaxation protocol consistent | departs | D-12 |
| P-22 | magnetisation scale and TC agree | departs | E-01, E-07 |
| P-23 | agreement factors and occupancies | departs | A-02; Topic 2 |
| P-24 | random occupation modelled | departs | B-11; Topic 3 |
| P-25 | Slater-Pauling consistency | complies | B-02 |
| P-26 | lattice fit admissible | departs | C-11 |

## Effect on verdicts

No verdict changed.
