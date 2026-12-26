# Phase 0: Intake and extraction

## Bibliographic header

- Title: Collapse and Inversion of the Josephson Potential in a Strongly Driven Superconducting Circuit
- Authors: Sercan Deve and Marius Villiers (equal contribution), Marijn A. Morssink, Robin C. Dekker, Gary A. Steele
- Affiliation: Kavli Institute of Nanoscience, Delft University of Technology
- Identifier: arXiv:2607.14344 [quant-ph]
- Version reviewed: v3, dated 4 December 2026 (v1 15 July 2026, v2 28 September 2026)
- Length: 29 pages: main text, Appendices A to G, reference list. No separate supplementary file and no arXiv ancillary files.
- Data and code: Zenodo, doi:10.5281/zenodo.24761968 (open, CC-BY 4.0, about 2.3 GB; data and figure notebooks)
- Competing interests: the paper declares none.
- Notices on the paper: no withdrawal, correction or replacement notice on the arXiv listing as of 2026-12-26.
- Text addressed to automated or AI reviewers: none found.

## Abstract (verbatim; the arXiv listing gives the same text)

"Superconducting circuits embedding Josephson junctions leverage microwave drives for control and measurement of quantum states. Although increasing the drive power is desirable for improving the efficiency of these operations, it eventually triggers unwanted transitions to uncontrolled states. While careful choice of circuit symmetries and parameters can mitigate these effects, the presence of spurious circuit modes spoils the resilience to high power. In this work, we engineer a transmon-resonator system free of any detrimental unwanted transitions. This resilience enables us to access drive powers at which we uncover a remarkable physical phenomenon: the collapse and inversion of the Josephson potential. Through spectroscopy and readout experiments, we confirm that the driven potential goes to zero and inverts as the power increases. The inversion corresponds to the stabilization of the transmon at its unstable equilibrium point, directly analogous to an inverted pendulum. This result reveals a new limitation of strongly driven superconducting circuits beyond drive-induced transitions. In addition, the dynamical renormalization of the Josephson potential opens up novel avenues for the control of superconducting circuits, and the autonomous stabilization of noise-resilient quantum states."

## Figures, tables and equations

| Item | Content |
|---|---|
| Fig. 1 | Concept: circuit, averaged potential and spectrum, diagonal matrix elements of cos φ against drive amplitude |
| Fig. 2 | Device SEM; Floquet spectrum against resonator photon number |
| Fig. 3 | Two-tone spectroscopy of the qubit transition against photon number, with fitted lines |
| Fig. 4 | Readout pulse sequence; measured I quadrature against photon number; semiclassical simulation |
| Figs. 5 to 19 | Wiring; Bessel functions; parity; circuit zoo and model; resonator; Floquet spectra; Landau-Zener probability; RWA check; IQ analysis; readout simulation; readout optimisation; power calibration; anharmonicity; drive-induced transitions over two cooldowns |
| Table I | Measured device parameters |
| Table II | Coupling parameters of circuit designs |
| Eq. (1) | Averaged Hamiltonian, E_J replaced by E_J J0(θac) |
| Eq. (2) | Conditional resonator displacement, proportional to J1(θac) <cos φ> |
| Eqs. (B1–B13), (C1–C21) | Averaging, circuit model, Floquet and readout theory |

## Methods

- One device: a grounded flux-tunable transmon with a symmetric SQUID, longitudinally (cosine-cosine) coupled to a quarter-wave resonator by a shared meander inductor. Aluminium on silicon, one lithography step, double-angle evaporation.
- Dilution refrigerator, SNAIL parametric amplifier, HEMT, Quantum Machines OPX+ and Octave.
- Two-tone spectroscopy against resonator drive power (Fig. 3); pulsed readout with post-selection, 600 ns integration at the end of the pulse (Fig. 4); drive-induced transition measurements (Fig. 19); readout fidelity optimisation (Fig. 16).
- Power calibration: AC Stark shift and a rescaling for resonator frequency shift and electronics compression (Appendix E 2, Fig. 17).
- Theory: averaged Hamiltonian, Floquet analysis, semiclassical resonator simulation.

## Samples and runs

One device, two cooldowns (CD1: all data in the main text and appendices; CD2: earlier cooldown, Fig. 19e,f). Fig. 19 uses 4 × 10⁴ shots per power in CD1 and 2.5 × 10⁴ in CD2.

## Key stated parameters

ω_a/2π = 8.054 GHz; κ/2π = 3.1 MHz; ω01/2π = 1.972 GHz; E_C/h = 103 MHz; E_J/2h = 2.6 GHz; χz/2π = −122 kHz; p_I = p_L = 0.49; φ_zpf = 0.09; collapse at about 12.3 × 10³ photons (θac = 2.405); T1 = 71 µs, T2R = 56 µs, T2E = 61 µs, T_eff = 35 mK.

## Headline claims

| # | Claim in brief | Where | Tier |
|---|---|---|---|
| 1 | The system is free of any detrimental unwanted transitions | Abstract | 2 |
| 2 | Spectroscopy and readout confirm the driven potential goes to zero and inverts | Abstract | 3 |
| 3 | The inversion corresponds to stabilisation at the unstable equilibrium | Abstract, conclusion | 3 |
| 4 | The readout sign reversal is unequivocal evidence of the inverted-pendulum state | Results | 3 |
| 5 | The result reveals a new limitation beyond drive-induced transitions | Abstract | 2 |
| 6 | The experiment gives the first evidence of the phenomenon | Concept section | 2 |

## Open questions

- Q-1: How was χz = −122 kHz obtained? It sets the photon-number axis.
- Q-2: Table II and Appendix C give a coupling that differs from the pφ_zpf used; which holds for the measured device?
- Q-3: How large are the drive-induced population losses, and which of them matter for the claim of no detrimental transitions?
- Q-4: Does the released data follow |J0| beyond the range of Fig. 3?
- Q-5: Is E_J2/h = 17 MHz consistent with Eq. (C12)?
- Q-6: Is prior work on drive renormalisation of the Josephson energy cited?
