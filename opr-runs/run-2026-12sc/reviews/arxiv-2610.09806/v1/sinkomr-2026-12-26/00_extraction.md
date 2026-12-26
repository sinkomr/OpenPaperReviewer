# Phase 0: Extraction

## 1. Bibliographic header

- Title: Gate-driven Switching Dynamics in a Fully Suspended Superconducting Nanowire
- Authors (as printed): Matthijs Rog, Giacomo Trupiano, Filippo Antola, Mario Cuoco, Giorgio De Simoni, Kaveh Lahabi, Francesco Giazotto
- Server: arXiv, arXiv:2610.09806v1 [cond-mat.mes-hall], submitted 7 Oct 2026; 12 pages, 6 figures. Publicly available.
- Notices: none found on the abstract page (https://arxiv.org/abs/2610.09806v1): no withdrawal, no journal reference, no ancillary files listed.
- Scope check: the paper reports new switching-rate measurements, so it is in scope.

## 2. Abstract (verbatim)

"A gate voltage can suppress the critical current of a superconducting nanowire, and various scenarios have been proposed to describe these observations. The key difficulty is that these scenarios, including both leakage-driven and field-driven mechanisms, are impossible to disentangle in standard experiments. Here, we resolve this issue by studying a fully suspended superconducting nanowire of amorphous MoGe, separated from the gate by vacuum, eliminating all leakage-driven channels. We measure the phase slip escape rate Γ and find a large gate-induced enhancement of Γ, exponential over six orders of magnitude. Fitting various escape-rate models reveals a strong deviation from simple phase slip models, hinting at a complex interaction between the electrostatic field and the phase slip centers. Surprisingly, Γ is not invariant under reversal of the gate-voltage polarity. Our work establishes a clear and nontrivial connection between gate voltage and Γ, guiding future research into the origins of the effect."

The arXiv listing's abstract agrees.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): geometry, false-colour SEM (wire 66 nm wide, 1.2 µm long; 70 nm gap in caption), protocol, R(T) with film Tc = 7.3 K and wire Tc = 2.8 K.
- Fig. 2a (p. 3): Γ(I) at 100 mK, VG = 0, 9, 11, 13, 15, 17 V; current-independent plateaus at 15 V (about 0.02 to 0.06 Hz, 5-10 µA) and 17 V (about 0.3 to 0.7 Hz, 6-10 µA); 17 V data down to 3 µA; points up to about 2 kHz.
- Fig. 2b (p. 3): Γ(VG) at 13.0, 13.5, 14.0, 14.5 µA, 9-17 V, exponential fits.
- Fig. 2c-e (p. 3): Γ(I/Ic) at 100, 500, 1000 mK for 10, 11, 12 V. Fig. 2f: Γ(VG) at 500 mK, 9-12 V, three currents.
- Fig. 3a (p. 4): fit of Eq. (D1) form at VG = 0; data span 15.45-15.71 µA; posterior b about 1.0-1.4. Fig. 3b: 11 V fit; inset Ic ≈ 16.1 µA, b ≈ 0.54. Fig. 3c: global fits 5, 9, 11, 12, 13 V. Fig. 3d: b = 0.20, 0.34, 0.54, 0.62, 0.76 (±0.01, read from the plot) at 5, 9, 11, 12, 13 V.
- Fig. 4 (p. 5): Γ(I) for both signs of I and VG at |VG| = 9, 10, 12 V.
- Fig. 5 (p. 9): fabrication outline. Fig. 6 (p. 10): COMSOL field and displacement; gap against VG (70.00 nm to about 69.76 nm at ±20 V); displacement colour bar to 0.6 nm.
- Eq. (B1) Fowler-Nordheim; (C1)-(C2) Maxwell stress; (D1) escape-rate form; (D2) likelihood; (E1)-(E17) non-local QPS model and polarization mode.

Data were also extracted from the vector graphics of Figs. 2, 3 and 4 (marker centres, axes calibrated on tick marks) for the refits reported in Phases 3 and 5.

## 4. Methods

- Sample: one nanowire (Fig. 1b). "standard electron-beam lithography to define two devices per membrane" (App. A); data are shown for one. Abstract: "a fully suspended superconducting nanowire"; conclusion: "a fully suspended amorphous MoGe superconducting nanowire".
- Fabrication (p. 8): 100 nm SiRN membrane; 30 nm sputtered MoGe, 4 nm Pt cap; e-beam lithography, Ar milling, Ga+ FIB.
- Measurement: Triton 200, 4-wire, preamplifier gain 100, 200 kΩ series resistor, NI USB-6281 at 10 kS/s, rates resolved "up to ∼ 1 kHz".
- Protocol: gate ramped slowly, current ramped quickly, hold, record switching time; N "typically several hundred"; gate cycled to zero periodically; trials switching during the ramp discarded.
- Analysis: maximum-likelihood Poisson rates; MCMC fits of Eq. (D1), a fixed to 5/8, common A and B, b and Ic per curve.
- Left unstated: hold time, ramp time, cooling interval, wire and stage electron temperature during gating, order of measurement of polarities and gate voltages, repeats, fitted A, B and Ic values, fit quality, how Ic for Fig. 2c-e was defined, gate-voltage history.

## 5. Supplementary material

None referred to; appendices A-E are in the PDF.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Suspension with a vacuum gap eliminates all leakage-driven channels (abstract, Sec. II, conclusion); tier 2.
2. A large gate-induced enhancement of Γ (abstract, Fig. 2a); tier 2.
3. The enhancement is exponential in VG over six orders of magnitude (abstract, Fig. 2b); tier 2.
4. Fits show strong deviation from simple phase-slip models (abstract, Fig. 3); tier 3.
5. Γ is not invariant under gate-polarity reversal (abstract, Fig. 4); tier 2.
6. A direct field-driven scenario is the leading candidate (conclusion); tier 3.
7. Field emission remains extremely unlikely (conclusion, App. B); tier 2.
8. The design resolves the difficulty of disentangling mechanisms (abstract); tier 3.
9. A clear connection between gate voltage and Γ is established (abstract); tier 2.

## 8. Open questions

- Q-1: Does the membrane connect wire and gate around the milled slot, and what does that do to phonon and surface-conduction paths? (p. 2, Fig. 1b)
- Q-2: What current resolution does the 15-30 pA wiring-dominated gate current leave for emission to the wire? (p. 8)
- Q-3: What produces the current-independent plateaus at 15 and 17 V? (Fig. 2a, p. 9)
- Q-4: Does the Fowler-Nordheim form with a free voltage scale fit Fig. 2b? (p. 4)
- Q-5: How much do the fitted b(VG) depend on holding A and B common? (p. 11)
- Q-6: Can the 0 V curve be described by the same A and B? (p. 11)
- Q-7: Is the rate axis valid above the stated 1 kHz? (Figs. 2a, 3a, 3c; p. 8)
- Q-8: Were the two gate polarities interleaved and repeated? (p. 6)
- Q-9: Could a contact-potential or trapped-charge offset make V²-type effects look asymmetric? (pp. 6-7)
- Q-10: The Fig. 6 caption says displacement never exceeds 150 pm; the text says about 0.6 nm. Which quantity is meant? (pp. 6, 10)
- Q-11: Why is Ic fitted at 11 V (16.1 µA) above the highest zero-gate switching current (15.71 µA)? (Fig. 3b)
- No text addressed to a reviewer or an AI system was found.
