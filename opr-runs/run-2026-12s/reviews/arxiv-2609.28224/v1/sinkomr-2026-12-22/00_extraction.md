# Extraction

## 1. Bibliographic header

- Title: Active control of THz plasmon propagation in a one-dimensional electronic waveguide
- Authors (as printed): Thomas Vasselon, Uzer Ahmad, Clément Geffroy, Lucas Mazzella, Matteo Aluffi, Seddik Ouacel, Jashwanth Shaju, Kevin Bredillet, Nathan Roussel, Jean-François Roux, Pierre-Baptiste Vigneron, Arne Ludwig, Andreas D. Wieck, Matias Urdampilleta, Hermann Sellier, Giorgos Georgiou, Christopher Bäuerle
- Preprint server: arXiv:2609.28224v1 [cond-mat.mes-hall], 23 Sep 2026; public.
- Notices: the abstract page (https://arxiv.org/abs/2609.28224v1) shows no withdrawal, correction or comment, and lists no ancillary files.
- The paper has 23 PDF pages: main text pp. 1-7, references pp. 7-9, supplementary material pp. 9-23 (PDF page numbers; used below).

## 2. Abstract (verbatim)

"Quantum nanoelectronics is pushing towards ever higher operating frequencies in order to realise quantum technologies capable of processing information at unprecedented speeds. A particularly promising direction is the development of flying electron qubits, which offer the prospect of quantum operations on picosecond timescales. Achieving in-flight quantum control in this regime would establish a fundamentally new paradigm for studying quantum entanglement and enable a novel form of quantum information processing based on propagating electronic wavepackets. Here we report a first step towards this goal by injecting ultrashort electron wavepackets into an engineered quantum nanoelectronic device. We demonstrate active control over the propagation speed of an electron wavepacket with a temporal duration as short as 4 ps in a quasi-one-dimensional electron waveguide with a length ranging from 10 µm to 40 µm. This advance provides a key building block for ultrafast quantum operations using flying electrons. Beyond its technological implications, our approach offers a platform for exploring the intrinsic dynamical processes that govern quantum transport and coherence in nanoscale electronic systems."

The listing abstract matches.

## 3. Figures, tables, equations

- Fig. 1 (p.3): chip, 10 µm and 30 µm split-gate segments, CPW, PCS1-4.
- Fig. 2a (p.4): schematic of generated (i), reflected/injected (ii; labels ≈90% reflected, ≈10% injected) and transmitted (iii) pulses.
- Fig. 2b: 300 K sliding-contact pulses: incident FWHM 3.4 ps, reflected peak 0.76 of incident (read ±0.02).
- Fig. 2c: G(V_L) of the 30 µm wire: ≈1.7 G0 at -4.4 V, ≈5 G0 at -3.6 V (±1 G0).
- Fig. 2d: transmitted I(τ) for several V_L; gate-dependent part is a few percent of the background (inset 140-175 pA near 75 ps).
- Fig. 3a-c (p.5): SEM; maps of dI/dV_S and dI/dV_L with side panels G(V); dashed guide curves and δ arrows; cuts at -4.19, -4.26, -4.33 V. Left side panel: G ≈ 6 G0 at V_S = -4.4 V and ≈ 11 G0 at -3.7 V (±1.5 G0).
- Eq. (main, p.4): v1D = sqrt(eWG/(m* C µ)).
- Fig. 4 (p.6): 16 points v1D(G), G = 1.55-10.25 G0 (digitized ±0.05 G0), v = 0.73-1.65 ×10^6 m/s (±0.01), error bars ±7-12% (not defined); dashed ∝√G. Inset: v/vF 6.3 at 1/t_FWHM ≈ 300 GHz (this work, G=10); 3.85 at 14 GHz ("Ref. 12", G=20); 3.15 at 19 GHz ("Ref. 16", G>20).
- Fig. S1-S5 (pp.9-12): heterostructure, mesa, CPW design, simulation (first reflection 80 ps), cold finger.
- Fig. S6 (p.13): pinch-off curves dark/light. Fig. S7-S8 (p.14): PCS I-V; resistance ~200 GΩ dark, 2-30 MΩ lit.
- Fig. S9 (p.15): transmitted I(τ) vs pump bias -4.5 to 4.5 V. Fig. S10 (p.16): sliding contact; FWHM 3.5 ps (position 2), 4.8 ps (position 3 and pulse 4); ⟨v_g⟩ 102 µm/ps; 4.3 ps extrapolated to 1600 µm.
- Fig. S11 (p.17): even/odd mode excitation with depletion gate. Eqs. (1), (2). Fig. S12 (p.18): dI/dV_D cavity; FFT; calculation with d = 100 nm, n = 4.3×10^11 cm^-2.
- Fig. S13 (p.19): dI/dV_L with V_D = 0 and -2.5 V; fringes vanish. Fig. S14: pump 2.2, 1.6, 1.2 mW.
- Fig. S15 and Eqs. (3)-(7) (pp.20-21): four-region transit model. Fig. S16: maps and smooth δ(V) curves: (i) ≈15.4 ps flat; (ii) 16.0 ps at -3.7 V to 19.1 ps at -4.4 V (±0.1). Table I: L_A 25, L_B 10, L_C 30, L_D 35, L_mesa 100 µm; v_p2D 1.3×10^7 m/s; v_bulk 9.1×10^7 m/s.
- Fig. S17 and Eqs. (8)-(9) (p.22): v from τ (Eq. 6, green) and from δ (Eq. 7, blue), config (ii), G = 4.7-11 G0; at 11 G0 green 1.73, blue 1.64 ×10^6 m/s.

## 4. Methods (as stated)

- Heterostructure: 2DEG 100 nm deep; n = 1.86 (dark) / 3.66 (illuminated) ×10^11 cm^-2; µ = 5.2×10^5 / 1.24×10^6 cm^2/Vs; LT-GaAs 1 µm at 610 nm depth (pp.6-7, 9).
- Gates: Ti/Au, lithographic width 500 nm, effective ≈300 nm (p.7). Depletion gate 5 µm.
- Optics: 780 nm, 100 fs, 250 MHz; chopper 329 Hz on probe; ~2 mW, PCS bias 12 V; 4 K; dilution refrigerator (pp.2, 7, 12).
- Analysis: derivative of I(τ) with respect to gate voltage; transit-time model (SI IV).
- Samples: one transport/THz device at 4 K (abstract and main text: one device, two segments); a second "identical" sample for 300 K sliding-contact (SI D, p.15); a test chip for Fig. S4.
- Unstated: how fringe positions and δ were extracted and their uncertainty; definition and origin of Fig. 4 and S17 error bars; uncertainty of v_p2D and v_bulk; how G was assigned at each gate voltage (series resistance correction); number of cooldowns; whether dI/dV is by numerical differentiation of separate traces (stated for V_D only) or lock-in.

## 5. Supplementary material

Included in the PDF (sections I-IV, Figs. S1-S17, Table I). "Supplementary Note"-type items referred to are all present. SI "see section III ... slotline mode" present.

## 6. Data and code availability

"deposited in the Zenodo database under accession code XXXXXXXX" (placeholder). No code statement.

## 7. Headline claims

1. Active control of propagation speed of the plasmon wavepacket in the quasi-1D waveguide (abstract, p.1) - tier 2.
2. The wavepacket has a temporal duration as short as 4 ps in the waveguide (abstract) - tier 2.
3. Ultrashort wavepackets injected into the quantum device (abstract; conclusion) - tier 2.
4. Platform generating, guiding and detecting plasmons in a 1D waveguide (conclusion, p.5) - tier 2.
5. Clear signatures of 1D plasmon propagation (conclusion) - tier 2.

## 8. Open questions

- Q-1 (p.20-21): Why is v_p2D taken as 1.3×10^7 m/s, and how sensitive are the results to it?
- Q-2 (p.2, p.4 SI): Does the 4.3 ps duration measured in the CPW at 300 K persist inside the waveguide at 4 K?
- Q-3 (p.4, p.22): Does Eq. (9) with the paper's numbers reproduce the plotted velocities?
- Q-4 (p.4, p.20): Are the fringes a cavity "within the short waveguide" or between the B/C interface and the left contact?
- Q-5 (p.21): What reflects at the B/C interface when both segments have equal conductance?
- Q-6 (p.6, p.22): Why do Fig. 4 points differ in G and value from Fig. S17, and lack G = 11?
- Q-7 (p.4): Does the gated dispersion support a higher velocity at higher frequency?
- Q-8 (p.6): Does the inset use 3.4 ps or 4.3 ps?
- Q-9 (p.22): Is λF ≈ 13 nm consistent with the stated density?
- Q-10 (p.7): Where is the deposited data?
- Q-11 (pp.7-9): Why are reference numbers such as [1], [11], [17] used twice?
