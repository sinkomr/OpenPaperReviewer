# Methods deep-dive

## Topic 1: ARPES acquisition and identification of critical points

**What the paper does.** 15 meV, 0.2°, about 10 K, (001) cleaves, two beamlines (p. 2).

**What standard practice requires.** Peak positions from EDC or MDC analysis to fix dispersions [C-004]; dispersion in two directions for a saddle point (reviewer's judgement).

**Assessment.** Sound: measurement above TC with stated resolution. Gap: no EDC or MDC fits; photon energies of Figs. 1(c), 2(b)–(e) and polarization not stated.

**Claims affected.** C-01, C-02, C-03.

**What would close it.** Fitted dispersions with uncertainties and the photon energy of every panel.

## Topic 2: kz mapping

**What the paper does.** 65–148 eV, free-electron final state, V0 = 13 eV (p. 3).

**What standard practice requires.** k⊥ is not conserved and needs a final-state assumption, which must be stated [C-004].

**Assessment.** Sound: the assumption is stated and the photon energies recompute. Gap: no kz dependence of the band top at M or of the proposed surface states.

**Claims affected.** C-02, C-04, D-01, D-02.

**What would close it.** Peak positions against hν.

## Topic 3: data processing

**What the paper does.** Second derivatives in Fig. 2(d,e), raw maps beside them.

**What standard practice requires.** Derivative direction and smoothing parameters stated [C-004 shows derivative use; the requirement is reviewer's judgement, card C-PROCESSING].

**Assessment.** Gap: neither is stated. Raw data are shown, which is good.

**Claims affected.** C-07, D-01, D-02.

**What would close it.** Parameters, and MDC peak positions from the raw data.

## Topic 4: DFT, surface spectra and topology

**What the paper does.** PBE, PAW, 520 eV, 16³ mesh, relaxation, SOC, WannierTools (p. 2); parity table (Fig. 3(b)).

**What standard practice requires.** Parity invariants and the matching surface connectivity [C-006].

**Assessment.** Sound: settings and parity table are given and the index recomputes. Gap: valence configuration, Wannier basis and surface model are not stated; surface states are not traced across the 48–50 gap.

**Claims affected.** E-04, E-06, E-07.

**What would close it.** Input files, Wannier fit, and branch tracing along Γ̄–M̄ and Γ̄–X̄.

## Topic 5: samples and surface condition

**What the paper does.** Self-flux crystals, cleaved in situ (p. 1–2).

**What standard practice requires.** Statement of number of cleaves and of surface contamination (reviewer's judgement).

**Assessment.** Gap: neither is given; an oxygen band is reported and a −22 eV shoulder is unassigned.

**Claims affected.** A-02, B-04, D-03.

**What would close it.** Core-level analysis and cleave statistics.

## Topic 6: prior data and availability

**What the paper does.** No data or code statement. Ref. 16 contains ARPES of La3In with a similar kz map (correlation about 0.8 in smooth structure after coarse registration; about 0.1 after high-pass filtering, so identity of data cannot be decided).

**What standard practice requires.** Say when data have appeared before; state availability (card C-AVAILABILITY).

**Assessment.** Gap.

**Claims affected.** C-04, F-03.

**What would close it.** A statement of what is new relative to ref. 16, and deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topic 3 |
| P-3 | Uncertainties on energies, momenta | departs | C-03, Topic 1 |
| P-4 | Uncertainties propagated | departs | A-03, C-03 |
| P-5 | Calibrations described | not enough detail to tell | Topic 1 |
| P-6 | Control where effect absent | departs | D-01 |
| P-7 | Alternatives tested | departs | D-03, C-08 |
| P-8 | Processing described | departs | Topic 3 |
| P-9 | Raw data for headline features | complies | Topic 3; C-01 |
| P-10 | Robust to processing | not enough detail to tell | Topic 3 |
| P-11 | Independent evidence | departs | B-01, C-01 |
| P-12 | Conclusions match results | departs | F-01 to F-04 |
| P-13 | Values beyond limits | departs | B-03, F-01 |
| P-14 | Same samples and values | not enough detail to tell | A-01, Topic 5 |
| P-15 | Numbers recompute | complies | A-03, E-04 |
| P-16 | Figures show what text says | departs | C-01, D-02, E-06 |
| P-17 | Separate data | not enough detail to tell | Topic 6 |
| P-18 | Number of crystals | departs | Topic 5 |
| P-19 | Effect sizes | not applicable | — |
| P-20 | Selection disclosed | departs | Topic 1 |
| P-21 | Scatter consistent | complies | Figs. 1, 2 |
| P-22 | SP along two directions | departs | C-01 |
| P-23 | Surface state hν independence | departs | D-01, D-02 |
| P-24 | kz assignment stated | complies | A-03 |
| P-25 | 3D critical point character | departs | C-02, B-03 |
| P-26 | Connectivity of surface states | departs | E-06 |

## Effect on verdicts

No verdict changed.
