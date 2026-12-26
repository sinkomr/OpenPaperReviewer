# Phase 0: Extraction

## 1. Bibliographic header

- Title: Nonplanar qubit with tunable gauge symmetry
- Authors: Muqing Yu, Han Bi, Hengli Lo, Vishvesha Sridhar, Guilherme Delfino, Dmitry Green, Claudio Chamon, Nadya Mason, Andrew P. Higginbotham
- Venue: arXiv preprint (quant-ph); arXiv:2607.14229v1, submitted 15 Jul 2026; publicly available.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2607.14229v1) on 2026-12-26. No published version is linked there. No ancillary files.

## 2. Abstract (verbatim; the paper has no separate abstract heading, the opening paragraph serves as one and matches the arXiv listing)

"Circuit quantum electrodynamics embeds Josephson junction qubits within superconducting cavities, and has emerged as a leading approach to quantum computing and quantum simulation. Despite the many permutations of circuit geometry that have been explored, Josephson connectivities have so far been planar, making them effectively low-dimensional. Here we show that a non-planar qubit – a 3 × 3 crossbar Josephson array – gives rise to flux-tunable Z3 combinatorial gauge symmetry (CGS), potentially enabling spin-liquid behavior when networked into a lattice. The observed excitation spectrum shows excellent agreement with predictions from a neural network trained to generate variational quantum states, demonstrating that we have predictive power over our high-dimensional quantum system. Fine-structure splittings near the CGS point are compatible with weak tunneling or symmetry breaking due to experimental imperfections. We additionally use the superconducting cavity to externally induce symmetry breaking, observing a restoration of symmetry at the CGS point where ground states differ only by a Z3 phase. This work initiates a general program exploring lattice gauge theories using the toolbox of circuit quantum electrodynamics. More broadly, introducing non-planar Josephson connectivities opens a vast space for experimental and theoretical exploration of structures in almost any imaginable dimensionality and geometry."

## 3. Figures, tables, equations

- Fig. 1 (p. 2): (a) SEM of the waffle, 5 µm and 600 nm marked; (b) V at Φ/Φ0 = 1/3 in θ2–θ3, six minima; (c) the six ground states and A = Z1Z2Z3 = e^{±i2π/3}; (d) lattice sketch.
- Eq. 1 (p. 2): V = -EJ Σ [W_ai e^{i(θi-ϕa)} + h.c.]. Eq. 2: H_star = J(A + A†), J = (√3 − 1)EJ.
- Fig. 2 (p. 3): (a) optical micrograph, resonator on θ1; (b) |S21| at 6.87 GHz vs B, dips at about ±16 and ±31 µT.
- Fig. 3 (p. 4): (a) two-tone phase, 3.8–12 GHz, B from −58 to +44 µT. Read off: 10.9 and 11.55 GHz at B = 0; flat branch near 8.65 GHz (B −37 to −52 µT); lowest branch 3.9–4.2 GHz near B = −41 to −46 µT (±0.1); dome upper maximum 7.08 ± 0.03 GHz, lower minimum 5.07 ± 0.03 GHz. (b) NN-VMC, Φ/Φ0 −0.65 to 0.5. (c) zoom; crossing at B ≈ −28.7 µT, lower features 5.55–5.8 GHz there. (d) NN-VMC zoom with harmonic lines; points at CGS at about 5.55, 5.59, 5.67, 5.76 GHz (±0.03, read at 600 dpi). No panel overlays theory on data.
- Fig. 4 (p. 5): power dependence. (a) above CGS: 5.289, 5.311, 5.391, 5.401 GHz (±0.002); (b) below: 4.833, 4.866 GHz; (c) below: 5.536, 5.566 GHz (±0.002).
- Fig. 5 (p. 5): (a) |S21| vs fsignal and B, doublets that merge near −28.7 µT; (b) harmonic resonator frequency; (c) minima families.
- Eqs. S1–S3 (p. S2): W(Φ) with prefactor 1/2; simulated C (S2); symmetrized C (S3): gauge-matter −25.5 fF, matter 208/−50 fF, gauge block kept unsymmetrized.
- Eqs. S37–S48: coordinates and five-dimensional Hamiltonian.
- Table S1 (p. S9): occupations at 50 mK; −0.331: 0.247 ×4, 0.006 ×2; −0.335: 0.48 ×2, 0.01 ×4.
- Fig. S1: resonator fit, Qc = 31293, Qi = 324711. Fig. S2: potential landscapes. Fig. S3: network (D = 20, M = 256). Fig. S4: harmonic (EJ = 63 GHz) vs NN-VMC (68 GHz). Fig. S5: fine structure at and near CGS; (c) blue diamond two lines, (d) orange triangle three lines. Fig. S6: gauge and matter weights of mode 1. Fig. S7: second device dome (B 18–31 µT) and Rabi at B = +16 µT, 8045 MHz.

## 4. Methods

- Fabrication (p. S1): Manhattan Al/AlOx/Al on Si; photolithographic resonator.
- Samples: one main device; "a second device" (discussion, p. 6) / "a second waffle device of identical design" (Fig. S7). All main-text figures are the main device.
- Parameters: fR,bare = 6.872 GHz; Ccouple ≈ 7.5 fF; Qc ≈ 30 000; C from Ansys Q3D, matter symmetry "within 6%"; EJ = 68 GHz (NN-VMC, fitted to B = 0 data), 63 GHz (harmonic, fitted to dome and anticrossings).
- Measurement: single-tone and two-tone spectroscopy, contrast adjusted per flux (Fig. 3a); peaks extracted (method not stated).
- Theory: harmonic approximation; NN-VMC with natural excited states [16]; block jackknife; "uncertainties ... on the order of 0.01 GHz".
- Unstated: refrigerator temperature (50 mK is assumed in Table S1); measured EJ or normal-state resistances; junction areas and spread; EC; number of NN states K_st, sampling and optimizer settings; peak-extraction procedure; pump and probe powers for Fig. 3; flux offset calibration.

## 5. Supplementary material

Supplied within the PDF (Secs. SI–SV, Figs. S1–S7, Table S1). Nothing referred to is missing.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. The 3×3 crossbar gives flux-tunable Z3 CGS (abstract) — tier 2.
2. It potentially enables spin-liquid behavior when networked (abstract) — tier 2.
3. NN-VMC reproduces the major features (Results) — tier 2.
4. Excellent agreement, demonstrating predictive power (abstract) — tier 2.
5. Desired V with symmetrized capacitance realized (Results) — tier 2.
6. Fine structure compatible with weak tunneling or symmetry breaking (abstract) — tier 1.
7. Multiplet convergence confirms six minima at CGS (Results) — tier 2.
8. Restoration of symmetry at the CGS point observed (abstract) — tier 2.
9. CGS can be faithfully realized (introduction, discussion) — tier 2.
10. Spectrum gives direct evidence for the predicted landscape (summary) — tier 2.

## 8. Open questions

- Q-1 (p. 2): Do ref [30] and [29] arrays already have non-planar Josephson connectivity?
- Q-2 (p. 2): A takes two values in the ground space; what does that imply for the lattice (ref [15])?
- Q-3 (p. S7): EJ is fitted to the data; how large are data–theory differences where not fitted?
- Q-4 (p. S8): Is the stated 0.01 GHz the total error of NN-VMC? Can the 5D problem be diagonalised directly?
- Q-5 (p. S8): Is the 10 kHz tunneling estimate consistent with the splittings?
- Q-6 (p. 3): How large is junction non-uniformity, and what does it do to the six-fold degeneracy?
- Q-7 (p. 5): Does line multiplicity equal the number of minima when tunneling is included?
- Q-8 (p. S10): Text assigns three lines to Fig. S5c and doublet to S5d; the caption and markers read the other way.
- Q-9 (p. S9): Do the Table S1 occupations follow from the stated potential and temperature?
- Q-10 (p. 3): 86 µT vs 80 µT period: what sets the 7 % difference?
