# Phase 0: Extraction

## 1. Bibliographic header

- Title: Quasi-reversible microprocessor using adiabatic superconducting devices
- Authors as printed: Taiki Yamae, Nobuyuki Yoshikawa, Naoki Takeuchi
- Venue: arXiv preprint; identifier arXiv:2612.32163; version reviewed v1; publicly available: yes
- Landing page (https://arxiv.org/abs/2612.32163v1, opened 2026-12-25): only v1 listed, comment "14 pages, 4 figures"; no correction, withdrawal or retraction notice found; no ancillary files listed.

## 2. Abstract (verbatim)

"Conventional computers dissipate the energy supplied for logic operations due to the nonadiabatic switching of transistors. Reversible computing offers an alternative computing paradigm in which logic operations are performed in a reversible manner to suppress energy dissipation. However, conventional reversible circuit design incurs substantial spatiotemporal overhead associated with preserving and restoring garbage data. Here we report quasi-reversible circuit design as a practical approach to balancing energy efficiency and hardware complexity. In this design, reversible logic gates are used as building blocks to avoid large energy dissipation due to nonadiabatic switching, whereas garbage data are deliberately erased to reduce hardware complexity. We demonstrate an 8-bit quasi-reversible adder and a 1-bit quasi-reversible microprocessor using the adiabatic quantum-flux-parametron, an ultralow-power superconducting logic device. Numerical simulations indicate that the energy dissipation of the quasi-reversible adder can be reduced to 12% of that of a conventional adder at 1 GHz by adopting high-quality Josephson junctions. These results indicate the feasibility of ultralow-power quasi-reversible computing systems."

The arXiv listing abstract begins with the same text.

## 3. Figures and tables

- Fig. 1 (p. 3): concept drawings; potential-energy sketches for nonadiabatic switching (Q >> kBT) and erasure (Q = kBT ln2).
- Fig. 2 (p. 4): RQFP, SPL, MAJ, qr-AND, qr-MAJ diagrams; qr-AND layout 180 um x 150 um; micrograph; panel h: measured waveforms at 100 kHz, 0-100 us, eight input combinations. Read at 300 dpi: VRQFPx 0 0 1 0 1 0 1 1; VRQFPy 0 1 0 0 1 1 0 1; VRQFPz 0 1 1 1 0 0 0 1; VMAJ 0 0 0 1 0 1 1 1; VAND 0 0 0 0 0 1 0 1 (inputs a, b, c counting in binary, a fastest). Pulses match the labels.
- Fig. 3a (p. 6): 8-bit ripple-carry adder of qr-FAs, each two RQFP gates with two erased outputs.
- Fig. 3b (p. 6): simulated energy per cycle, 0.1-10 GHz. Text values at 1 GHz: quasi-reversible 9.21e-20 J (beta_c ~190), 4.41e-20 J (~890); 26% and 12% of irreversible (beta_c ~190). Read from the plot (+-10%): irreversible ~3.5e-19 J (190) and ~3.0e-19 J (890) at 1 GHz; irreversible at 0.1 GHz ~2.4e-19 J; at 10 GHz irreversible ~2.1e-18 (190), ~1.5e-18 (890), quasi ~1.75e-18 (190), ~1.1e-18 (890).
- Fig. 3c (p. 6): micrograph of the adder.
- Fig. 3d (p. 6): adder waveforms, 0-220 us, 100 kHz. Only input B0 shown: 1 0 1 0 1 1 1 0 1 0. Output labels for the ten vectors, read at 600 dpi: S0 1111000101; S1 1111010011; S2 1111000111; S3 1111000011; S4 1111000110; S5 1111000010; S6 1111000011; S7 1111000010; Cout 0000111111. Every label "1" has a pulse except one: the tenth S1 label is "1" and the trace there stays at baseline.
- Fig. 4a-b (p. 7): microprocessor block diagram and micrograph (register file, ALU, NIA buffers).
- Fig. 4c (p. 7): Ix1, Ix2, VB, VA, VNIA[0] over 0-10.65 ms at 100 kHz, stages I-X. Pulse positions read from the embedded image: VB 23 pulses, VA 11, VNIA[0] 14; all on one grid of 120 us (12 excitation periods) and at exactly the instruction numbers where Extended Data Table 1 has B = 1, A = 1 and not-A.B = 1.
- Fig. 4d (p. 7): MIPS-style program by stage; r5-r7 set to 001, finally 100.
- Extended Data Table 1 (pp. 11-12): 88 executed SUBNEG instructions with A, B, A xor B, r2-r7, not-A.B, NIA. Recomputed from initial registers zero: all rows consistent.
- Extended Data Table 2 (pp. 13-14): instruction memory (72 occupied addresses). Executing it reproduces Table 1 row by row.
- Numbered equations: none (inline formulas only: AQFP energy ~2 Ebit x 2 tau x fop; erasure alpha*fop + kBT ln2; beta_c, tau, fmax in Methods).

## 4. Methods

- Process: AIST 10 kA/cm2 Nb HSTP; unshunted junctions 50-75 uA; inductance extraction with InductEx (p. 8).
- Junction parameters (p. 8): HSTP Jc 10 kA/cm2, Cs 0.064 pF/um2, RsgA 100 ohm um2, beta_c ~194, tau ~0.21 ps, fmax ~12 GHz. "High-quality" 15 kA/cm2: Cs 0.0675, RsgA 170 (= 15 RnA), beta_c ~889, tau ~0.081 ps, fmax ~6.9 GHz.
- Simulation (p. 5): JSIM_n at 0 K; 16 kBT ln2 at 4.2 K added to the quasi-reversible result; irreversible taken as at 0 K; average over ten input vectors of ref 40.
- Measurement (p. 8-9): liquid He 4.2 K, shielded dipping probe; AFG3152C excitation; DG2020A or PG3ACAB-B pattern generators; 40 dB amplifiers; oscilloscopes.
- Samples: gates: one RQFP, one qr-MAJ, one qr-AND (Fig. 2g); adder: "an 8-bit quasi-reversible RCA chip" (p. 6); microprocessor: one chip (Fig. 4b). The abstract names the adder and the microprocessor; the conclusions name qr-AND and qr-MAJ gates, the adder and the microprocessor.
- Margins stated: RQFP 4.4/4.6 dB; qr-MAJ 4.9/4.7; qr-AND 5.2/5.4 (p. 5); adder 5.8/4.9 (p. 7); microprocessor 6.9/6.4 (p. 8), for Ix1/Ix2.
- Not stated: how margins are defined or measured; number of chips and repetitions; whether waveforms are averaged or single-shot; the adder's ten input vectors (only B0 shown); the gate set, junction count and netlist of the irreversible adder (stated only to be an 8-bit ripple-carry adder); how 90 erased bits are counted; the instruction period in excitation cycles.

## 5. Supplementary material

None supplied or referred to. Extended Data Tables 1 and 2 are in the PDF.

## 6. Data and code availability

"available from the corresponding authors upon reasonable request"; no code statement.

## 7. Headline claims

1. Quasi-reversible design balances energy efficiency and hardware complexity (abstract) - tier 2.
2. Reversible gates as building blocks avoid large nonadiabatic dissipation (abstract) - tier 2.
3. An 8-bit quasi-reversible adder is demonstrated (abstract; p. 7) - tier 2.
4. A 1-bit quasi-reversible microprocessor is demonstrated (abstract; p. 7-8) - tier 2.
5. Simulated adder energy is 12% of a conventional adder at 1 GHz with high-quality junctions (abstract) - tier 2.
6. Results indicate feasibility of ultralow-power quasi-reversible computing systems (abstract) - tier 2.
7. The approach is scalable (conclusions) - tier 2.

## 8. Open questions

- Q-1 (p. 6): Why does the tenth S1 entry of Fig. 3d read "1" where the trace shows no pulse?
- Q-2 (p. 5-6): What circuit is the "conventional"/irreversible adder, with how many junctions?
- Q-3 (p. 6): How much of the 12% comes from the junction process and how much from the design, compared at equal beta_c?
- Q-4 (p. 7): Which parts of the microprocessor on chip were exercised, given that memory and NIA buffers were emulated and addresses predetermined?
- Q-5 (p. 7): Over how many excitation cycles is one instruction executed?
- Q-6 (p. 8): How are the 90 erased bits counted?
- Q-7 (p. 5): Where does the neglected weak-coupling dissipation (~1e-22 J per case) leave the "ideal minimum" figures?
- Q-8 (p. 4): What simulation gives 33 kBT for the RQFP gate?
- Q-9 (p. 6): Is Rsg/Rn = 15 for ref 43's junctions applicable to a logic process?
- Q-10: No energy measurement is reported; is this stated?
- No text addressed to a reviewer or AI system was found.
