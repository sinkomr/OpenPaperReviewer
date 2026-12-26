# Phase 5: Methods deep-dive

## Topic 1: Composition (EPMA, SCXRD)

**What the paper does.** WDS-EPMA with standards on the measured crystals; xc(rf) from an unpublished refinement (Sec. 3.1, Tables 1-6).

**What standard practice requires.** Totals that close on the formula and per-point scatter (P-18, unverified judgement); refined occupancies with standard uncertainties.

**Assessment.** Gap. Independent microanalysis on the same crystals is a sound design, and x=0 closes on the formula. The mixed crystals do not (halogen 9-49% of expected), xc(rf) has no uncertainty, and published XRD values differ [C-001].

**Claims affected.** A-01 to A-04, E-02, E-04.

**What would close it.** Per-spot data, totals, occupancies with uncertainties, a reconciliation with [18].

## Topic 2: Magnetometry and demagnetization

**What the paper does.** SQUID, degaussed magnet, remanent field recorded, Heff = Hact − 4πNM with N from a prolate spheroid (Sec. 2.2).

**What standard practice requires.** N for the real shape and field direction [C-011].

**Assessment.** Sound: field zeroing, quoting Hact, ZFC and FC, M(H) at several temperatures. Gap: N assumes b = c although b/c = 1.8-3.6; field direction is stated as b but the Fig. 6 caption names Nc; sample volume not given.

**Claims affected.** B-04, B-05, B-06, C-01.

**What would close it.** Prism demagnetizing factors, verified orientation, volume.

## Topic 3: Hc1 extraction and fits

**What the paper does.** √Δ(4πM) linear extrapolation, then Hc1(0)[1−(T/Tc)²] (Figs. 5, 6).

**What standard practice requires.** Stated window, sensitivity to it, barrier check [C-013].

**Assessment.** Gap. The method is established and raw M(H) is shown, but windows are unstated and fitted Tc values (not reported) lie 0.8-2.1 K below measured Tc.

**Claims affected.** C-01 to C-04.

**What would close it.** One rule for all crystals, spread over windows, M(H) loops.

## Topic 4: Magnetoresistance and Hc2

**What the paper does.** ρ(T) at fixed fields, H∥a; 0.1%, 50%, 90% criteria; parabolic fits (Figs. 7, 8).

**What standard practice requires.** A stated normal-state line, all fields used, contact geometry and current.

**Assessment.** Sound: several criteria shown side by side, and Fig. 8a agrees with Fig. 7a. Gap: Fig. 8b disagrees with Fig. 7b at 5 T and omits 7 and 11 T; the methods section does not describe the measurement. Alignment of the field with the plane is not stated, although Hc2 of λ-(BETS)2GaCl4 changes strongly with 0.5° tilt [C-016].

**Claims affected.** D-02, D-03, D-05.

**What would close it.** Rebuild Fig. 8b from the data; state alignment.

## Topic 5: Sample number and replication

**What the paper does.** One crystal per composition.

**Assessment.** Gap: composition trends and a two-crystal phase boundary rest on single crystals, two of them nominally identical.

**Claims affected.** C-03, C-04, E-03, E-04, E-05.

**What would close it.** At least two or three crystals per composition.

## Topic 6: Phase-diagram construction and availability

**What the paper does.** Combines own data with published transport and NMR points; pressure scales for Br and for λ-STF (Figs. 9, 10). No data-availability statement.

**Assessment.** Gap: plotted compositions differ from Table 6, the bulk modulus is not given, the STF axis is set by resemblance, different Tc criteria and sources are mixed.

**Claims affected.** E-02, E-05, E-09, E-10.

**What would close it.** A table of every plotted point with source, criterion, x, V, P.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis repeatable | departs | Topic 6 |
| P-2 | Uncertainties carried through | departs | A-03, B-06 |
| P-3 | Instruments and calibration | not enough detail to tell | Topic 4 |
| P-4 | End-member comparison | departs | C-03, E-05 |
| P-5 | Alternatives tested | departs | E-08 |
| P-6 | Processing described and robust | departs | C-01, D-02 |
| P-7 | Evidence proportional | departs | E-06, E-09 |
| P-8 | Abstract matches results | departs | D-02, E-07 |
| P-9 | Values beyond limits explained | complies | B-05, D-06 |
| P-10 | Same values everywhere | departs | A-04, B-03, B-06 |
| P-11 | Derived numbers recompute | departs | A-02, B-04 |
| P-12 | Figures match text | departs | C-02, D-02, E-02 |
| P-13 | Panels show different data | complies | B-01 |
| P-14 | Number of crystals | departs | Topic 5 |
| P-15 | Scatter and disclosed choices | departs | Topic 3 |
| P-16 | Demagnetizing factor | departs | B-04 |
| P-17 | Hc1 window and barriers | departs | C-01, C-03 |
| P-18 | Composition closure | departs | A-01 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
