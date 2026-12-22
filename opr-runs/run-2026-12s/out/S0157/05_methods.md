# Phase 5: Methods deep-dive

## Topic 1: Eu M4,5 XMCD detection and sum rules

**What the paper does.** Total fluorescence yield, sum rules with nh = 7 and fixed r (Sec. II, SI Note 1).

**What standard practice requires.** Sum rules are derived for absorption. For fluorescence yield no exact sum rules are established and the decay can be strongly polarization dependent in late rare earths [C-001] (not stated there for Eu2+ specifically). Eu2+ analysed in TEY gave zero orbital moment [C-002].

**Assessment.** Gap. No TEY, transmission or reference check, although TEY was used for Ti, for Eu XLD and in the earlier Eu XMCD study [C-003]. Self-absorption being small (sound, 2 uc) does not address this.

**Claims affected.** A-07, C-01, C-04, C-09, C-10, C-14, E-04.

**What would close it.** TEY/transmission XMCD for both states; an Eu2+ reference in the same TFY setup.

## Topic 2: Background, integration limits and repeatability

**What the paper does.** Linear pre-edge line, varied end points and cut-off; 2σ of the resulting distribution (SI Note 1, Figs. S1, S2).

**What standard practice requires.** The integral q should be flat above the M4 edge, and repeat scans should set the noise on it.

**Assessment.** Gap, with one sound element: the pre-edge variation is shown. The integrals still move between 1165 and 1190 eV; the P↓ result is null only at the upper end. Post-edge baseline, drift and scan repeats are not addressed. The Fig. 5c integrals reproduce the remanent contrast of Fig. 5f but sit 0.02 to 0.04 below its values, a gap the background choice could explain.

**Claims affected.** C-06, C-07, C-08, C-11.

**What would close it.** Alternating helicity and field over several poling cycles, with p and q tabulated per scan.

## Topic 3: In-situ ferroelectric poling and transport

**What the paper does.** Back gate ±80 V, P-V loops during XAS, remanent spectra at 0 V (Fig. 1).

**What standard practice requires.** Loops shown before and after; saturation or a stated minor loop.

**Assessment.** Sound as a capability: hysteretic resistance, an in-situ polarization loop, a loop sense opposite to charge trapping. Gaps: loop unsaturated, one loop shown, no state-resolved carrier density.

**Claims affected.** A-03, A-05, A-06, B-10.

**What would close it.** Overlaid loops; Hall data per state.

## Topic 4: Ti XLD and multiplet fits

**What the paper does.** TEY at 60°, 10 spectra per polarization, two sample types, T and polarization series, D4h fits to integral-normalized XLD (SI Note 2, Table I).

**What standard practice requires.** Fits shown for each tabulated state and errors with a stated origin.

**Assessment.** Mostly sound: two sample types and an earlier independent report agree on remanent eg modulation. Gaps: several parameters vary together, the origin of the error bars is not given, only P↓ and P↑ fits are plotted, and Eq. (1) is misstated.

**Claims affected.** B-02, B-04, B-07.

**What would close it.** Fits with fixed hoppings; all fits plotted.

## Topic 5: Controls and samples

**What the paper does.** LAO/Ca-STO as a non-magnetic comparison for XLD. XMCD only on LAO/ETO/Ca-STO. Number of samples not stated.

**What standard practice requires.** A control in which the effect should be absent.

**Assessment.** Gap for XMCD: no LAO/ETO/STO (non-ferroelectric) under the same gate sequence, which would separate electrostatic and ferroelectric effects. Growth methods referred to the SI are absent.

**Claims affected.** C-14, D-04.

**What would close it.** Gate sequence on LAO/ETO/STO; sample list with identifiers.

## Topic 6: Theory and mechanism

**What the paper does.** Two-layer Eu-O/Ti-O tight binding with mean field, then a two-level configuration-interaction model (Fig. 6, Eqs. 2, 3).

**What standard practice requires.** Expectation values computed from the Hamiltonian, symmetry respected, parameters independently estimated.

**Assessment.** The tight-binding result is reported honestly against experiment (too small; sound). The two-level formula gives no orbital moment by symmetry, and its parameters are free. A carrier-number check also argues against literal moment transfer, though it is not decisive on its own.

**Claims affected.** D-05, D-07, D-09, D-10.

**What would close it.** Multiplet calculation with spin-orbit and exchange reporting ⟨Lz⟩; a moment budget.

## Topic 7: Availability

**What the paper does.** No data or code statement. Supplementary file available as arXiv ancillary; its journal link is a placeholder.

**What standard practice requires.** Data and analysis available.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit raw spectra and the sum-rule script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties match procedure | departs | claims C-09, C-16 |
| P-3 | Control where effect absent | departs | Topic 5; C-14 |
| P-4 | Alternatives tested by measurement | departs | claim D-04 |
| P-5 | Processing described and robust | departs | Topic 2 |
| P-6 | Evidence proportional to claim | departs | claims C-14, E-02 |
| P-7 | Conclusions match results | departs | claims E-02, B-02 |
| P-8 | Internal consistency | departs | claims C-12, D-01, D-05 |
| P-9 | Samples, loops, repeats stated | departs | Topics 2, 5 |
| P-10 | Detection mode valid for sum rules | departs | Topic 1 |
| P-11 | Eu2+ reference gives zero | departs | Topic 1; C-04 |
| P-12 | XLD fit uniqueness | not enough detail to tell | Topic 4 |
| P-13 | Model respects symmetry and magnitude | departs | claims D-07, D-09 |

## Effect on verdicts

No verdict changed.
