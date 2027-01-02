# Phase 0: Extraction

## 1. Bibliographic header

- Title: Observation of Critical Entanglement in Non-Hermitian Topological Phases
- Authors: Jia-Hui Zhang, Jianning Han
- Venue: arXiv preprint (cond-mat.mes-hall), 7 pages, 4 figures
- Identifier: arXiv:2612.29945v1, submitted 18 December 2026 (paper dated 21 December 2026)
- Public: yes
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2612.29945v1), which lists only v1. No published version found on the page.

## 2. Abstract (verbatim)

> Topologically distinct Hermitian critical states can share the same logarithmic scaling of entanglement entropy yet exhibit different entanglement spectra. A fundamental question is whether these signatures of criticality and topology survive the opening of a point gap induced by non-Hermiticity. Here, we experimentally demonstrate that critical entanglement extends beyond Hermitian phase boundaries into non-Hermitian point-gap phases. Using topolectrical circuits, we realize a nonreciprocal Su–Schrieffer–Heeger lattice with tunable long-range hoppings. By reconstructing the time-evolution operator from measured voltage dynamics, we resolve the complex energy spectra and biorthogonal entanglement properties. We find that the point-gap phases with winding numbers W = 1/2 and 3/2 both retain the logarithmic entanglement scaling characteristic of Hermitian critical states, in sharp contrast to the area-law behavior of line-gap phases. Despite their shared logarithmic scaling, only the W = 3/2 phase hosts a pair of midgap entanglement modes, mirroring the topological distinction between their Hermitian critical counterparts. Our findings open new avenues for exploring critical entanglement at the intersection of topology, criticality, and non-Hermiticity.
## 3. Figures, tables, equations

- Fig. 1 (p. 1): schematic correspondence; µ = 0 ↔ W = 1/2, µ = 1 ↔ W = 3/2.
- Fig. 2 (p. 2): (a) lattice; (b) circuit connectivity with 4L nodes; (c) INIC and negative-resistance modules; (d) photograph of a board. On the photograph, the outlined modules number 6 (t1), 6 (t2), 6 (t3) and 3 (negative resistance), the count for 3 unit cells in the connectivity of panel (b).
- Fig. 3 (p. 3), t3 = 0, L = 15: (a) phase diagram, points at t1/t2 = 1/3, 2/3, 2, γ/t2 = 0.5; (b–d) spectra, theory lines and measured points; (e) Re S_A, LA = 3–7: W = 1: about 1.40 to 1.42; W = 1/2 measured 1.15, 1.23, 1.29, 1.32, 1.34 (± 0.01, read from the panel at 300 dpi), theory 1.17 to 1.36; W = 0: about 0.38; (f–h) Re ξ at LA = 7: W = 1 pair near 0.47/0.53; W = 1/2 values near 0.25/0.75; W = 0 none.
- Fig. 4 (p. 4), t1 = t2/3, L = 21: (a) phase diagram, points at t3/t2 = 0.5, 1, 1.5; (b–d) spectra; (e) Re S_A, LA = 3–10: W = 1/2 about 1.10 to 1.39; W = 3/2 about 2.52 to 2.82; W = 2 about 2.81 to 2.76 (± 0.02); (f–h) Re ξ at LA = 10: W = 1/2 values 0.23, 0.77; W = 3/2 values 0.24, 0.50, 0.50, 0.76; W = 2 two pairs near 0.49/0.51.
- Eq. (1) (p. 2): Bloch Hamiltonian, q±(k) = t1 ∓ γ + t2 e^{±ik} + t3 e^{±2ik}.
- Eq. (3) (p. 3): i∂t|ψ⟩ = (H − iκI)|ψ⟩.
- Eq. (4) (p. 3): H_exp = (i/T) Log U_exp(T) + iκI, T = 0.48 ms.
- Eq. (5), (6) (p. 4): biorthogonal projector and entropy. Eq. (7) (p. 4): Re S_A ∼ ln[(L/π) sin(πLA/L)].

## 4. Methods

- Samples: a circuit realization with PBCs, L = 15 (t3 = 0, abstract of p. 3 and Fig. 3) and L = 21 (extended model, p. 5 and Fig. 4). The abstract gives no sizes; the conclusion (p. 5) gives none. Figures show data for all six parameter points.
- Settings: R1 = 1500, 750, 250 Ω for t1/t2 = 1/3, 2/3, 2 (so R2 = 500 Ω); t_i = 1/(C0 R_i), γ = 1/(C0 Rγ).
- Procedure: excite A and B sites of one reference cell, record all node voltages, build U(T) using translation symmetry, take the principal logarithm, remove κ, Fourier transform.
- Filling: line gap: all states with Re E < 0. Point gap: one state per momentum, following the branch from Re E < 0 at k = 0 over [0, 2π).
- Not stated in the main text: C0, κ, grounding, resistor and capacitor tolerances, op-amp part, sampling and instruments, initial amplitudes, number of repeated runs, uncertainties, number of boards, fitted prefactors.

## 5. Supplementary material

None supplied; the arXiv listing has no ancillary files. Referred to and missing: circuit design and parameters, grounding and loss rates, reconstruction procedure (Sec. III), voltage dynamics (Sec. VII), Tables S1 and S2, Fig. S1(c).

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Critical entanglement extends into non-Hermitian point-gap phases, demonstrated experimentally (abstract; p. 5). Tier 2.
2. A nonreciprocal SSH lattice with tunable long-range hopping is realized in circuits (abstract). Tier 1.
3. Spectra and biorthogonal entanglement properties are resolved from measured dynamics (abstract). Tier 2.
4. W = 1/2 and 3/2 point-gap phases retain logarithmic scaling (abstract; p. 4–5). Tier 2.
5. Line-gap phases show area law (abstract; p. 4–5). Tier 1.
6. Only W = 3/2 among the point-gap phases has a midgap pair (abstract; p. 4). Tier 2.
7. This mirrors the Hermitian critical states µ = 0 and 1 (abstract; p. 4). Tier 2.
8. Topologically distinct Hermitian critical states share logarithmic scaling but differ in spectra (abstract). Tier 1.

## 8. Open questions

- Q-1 Does the logarithmic scaling depend on the chosen filling rule or branch-cut position? (p. 4)
- Q-2 What is the fitted prefactor of the purple dashed curve, and of any fit for W = 3/2? (Fig. 3e)
- Q-3 How large are the uncertainties on the reconstructed E, ξ and S_A? (Figs. 3, 4)
- Q-4 What are C0, κ and the component tolerances, and does |Re E| T stay below π? (p. 3)
- Q-5 Is translation symmetry checked, given that only one cell is excited? (p. 3)
- Q-6 How large is Im S_A, which is discarded? (p. 4)
- Q-7 Fig. 2(d) appears to carry 3 unit cells; how are L = 15 and 21 assembled? (p. 2)
- Q-8 Does ref. [72] prove the entanglement-spectrum correspondence for this type of non-Hermiticity? (p. 2)
