# Phase 5: Methods deep-dive

## Topic 1: film growth and structure

**What the paper does.** θ–2θ XRD, XRR, AFM (Fig. 1); growth described in ref. [17].
**What standard practice requires.** Orientation, thickness, roughness; in-plane registry for epitaxy [C-001].
**Assessment.** Sound for the 16 nm film. No structural data for the 30 nm film in this paper.
**Claims affected.** A-01, A-02.
**What would close it.** State thickness determination for the 30 (or 32) nm film.

## Topic 2: ionic gating

**What the paper does.** Side-gated printed hBN/EMIM-TFSI ionogel, Vg from a Keithley 2400, ±0.5 V (p.4–5).
**What the paper adds.** p.5 states "reproducible modulation" within ±0.5 V without showing it.
**What standard practice requires.** Polarity, temperature of gate changes, leakage, reversibility, capacitance, and tests separating electrostatic from electrochemical action [C-009].
**Assessment.** Gap: apart from that sentence, none of these is reported. Without the polarity convention the sign argument cannot be checked. A scale estimate (assumption: all change in Fig. 4c is induced charge) gives C = eΔn/ΔV ≈ 37 µF/cm² (16 nm) and 120 µF/cm² (30 nm), which is not checked against any measured capacitance and rests on densities that are themselves in doubt (Topic 4). The gel covers the central channel but not the contact arms (Fig. 2a), and only the top surface.
**Claims affected.** A-03, A-04, E-01, F-02.
**What would close it.** Gate loops returning to 0 V, leakage current, charging or impedance measurement, stated wiring and temperature.

## Topic 3: Hall conductivity and derived quantities

**What the paper does.** Inverts the resistivity tensor (p.5–6); reads B* and slopes (Fig. 4a,d,e).
**What standard practice requires.** Raw Rxx and Rxy, field antisymmetrization, fit ranges, uncertainties.
**Assessment.** B* and slope signs are readable from the curves and agree with them. Gaps: Rxx is never shown; no uncertainties; antisymmetrization not stated here (the cited growth study does it [C-001]). The formulas give a three-dimensional conductivity (ρ = R·W·t/L) while the axes are labelled per square. The sign convention of ρxy is not given.
**Claims affected.** B-03, B-04, B-05, D-02.
**What would close it.** Show Rxx(B), Rxy(B); state conventions and units.

## Topic 4: two-band analysis

**What the paper does.** Takes en_hμ_h² from a high-field linear fit and en_eμ_e² from the low-field slope, then plots μ_e and n_e (p.8–9, Fig. 4b,c).
**What standard practice requires.** Joint fit to σxx and σxy with stated constraints and an overlay [C-008, C-007].
**Assessment.** Gap: the stated limit is reversed (C-01); the plotted parameters do not reproduce the data (C-02); no σxx fit, overlay or uncertainty. The printed expression carries e twice and assigns s = ± to electrons and holes in an order that conflicts with positive σxy being hole-like.
**Claims affected.** C-01, C-02, C-03, E-04.
**What would close it.** Redo the fit on σxx and σxy together and show it.

## Topic 5: replication and controls

**What the paper does.** One 30 nm and one 16 nm device; 0 V measured before gating.
**What standard practice requires.** Repeated devices or at least repeated cycles; a control for printing and thermal cycling.
**Assessment.** Gap: no repeat is shown (reproducibility is only stated, p.5), no pre-printing measurement, no gel-covered reference without bias. The 0 V state of the 16 nm device differs markedly from the ungated 16 nm film of the cited study [C-001].
**Claims affected.** B-11, F-02, E-01.
**What would close it.** Same device before and after printing, and after gate cycling.

## Topic 6: tight-binding model

**What the paper does.** sp³-type multiorbital slab of 6 bilayers, hybridization off and on (Fig. 3b,c).
**What standard practice requires.** Hamiltonian, parameters, Fermi level, carrier character, thickness matched to experiment.
**Assessment.** Gap: no description or parameters; comparison with experiment is qualitative.
**Claims affected.** E-02, E-03, E-04.
**What would close it.** Methods section and a field-dependent slab calculation.

## Topic 7: availability

**What the paper does.** No data or code statement.
**What standard practice requires.** Data for the main figures with an identifier.
**Assessment.** Gap.
**Claims affected.** none.
**What would close it.** Deposit raw resistances and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topic 4, Topic 6 |
| P-3 | Uncertainties stated | departs | Topic 3 |
| P-4 | Uncertainty propagation in fits | departs | Topic 4 |
| P-5 | Calibration described | not enough detail to tell | Topic 3 |
| P-6 | Control without gate effect | departs | Topic 5 |
| P-7 | Alternatives tested | departs | claim E-01 |
| P-8 | Processing steps described | departs | Topic 3 |
| P-9 | Raw resistances shown | departs | Topic 3 |
| P-10 | Fit robustness | departs | claim C-02 |
| P-11 | Internal consistency | departs | claims B-05, D-02, C-02 |
| P-12 | Panels show different data | complies | claim B-01 |
| P-13 | Evidence for tier-3 claims | departs | claims E-01, E-02 |
| P-14 | Conclusions match results | departs | claims B-09, F-02 |
| P-15 | Values beyond limits | departs | claim C-02 |
| P-16 | Number of devices | departs | Topic 5 |
| P-17 | Effect sizes and scatter | not enough detail to tell | Topic 4 |
| P-18 | Electrostatic against electrochemical | departs | Topic 2 |
| P-19 | Reversibility and leakage | departs | Topic 2 |
| P-20 | Induced charge | departs | Topic 2 |
| P-21 | Joint fit with constraints | departs | Topic 4 |
| P-22 | Fit overlay | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
