# Phase 0: extraction

## Bibliographic header

- Title: Common decoherence sweet-spots in hole spin qubits with aligned quantization axes
- Authors as printed: Federico Poggiali, Marion Bassi, Cornelius Carlsson, Dario Denora, Lucas E. A. Stehouwer, Davide Costa, Davide Degli Esposti, Menno Veldhorst, Asser Elsayed, Giordano Scappucci
- Server: arXiv cond-mat.mes-hall; arXiv:2612.04055v1, dated 2 Dec 2026; publicly available. 34 pages including Supplementary Information.
- Notices: the abstract page https://arxiv.org/abs/2612.04055v1 shows no withdrawal or correction notice.

## Abstract (verbatim from the paper; the listing's abstract matches apart from math markup)

"The strong spin-orbit interaction of holes enables fast and local qubit control, but also couples spin qubits to charge noise. Decoherence sweet spots can suppress dephasing by rendering qubits first-order insensitive to charge noise at specific magnetic field orientations. Extending this protection to qubit arrays, however, requires aligned quantization axes and a uniform response to electric fields, which can be disrupted by lattice distortions and electrostatic non-uniformity. Here we study the anisotropic coherence enhancement of two hole spin qubits in low-disorder Ge/SiGe heterostructures grown on a Ge wafer. The qubits, 200 nm apart and embedded in a quantum dot crossbar array, have matching g-tensors and retain well-aligned quantization axes for any considered magnetic-field orientation. By mapping the longitudinal spin-electric susceptibility, we identify common decoherence sweet spots and demonstrate that coherence enhancement requires the concurrent suppression of charge and hyperfine noise. Under these conditions and in the low-field regime, we measure an extended Hahn-echo coherence time of 396(5) µs corresponding to a quality factor of 364. These demonstrations provide a basis for extending noise-protected operation from a minimal two-site array to larger spin-qubit devices."

## Figures, tables, equations

- Fig. 1 (p. 4): SEM of nominally identical tile; Rabi chevrons; Larmor maps of Q1 and Q2 vs field angle at |B| = 30 mT.
- Fig. 2 (p. 5): fitted g-tensor cross sections; 2h table: Q1/Q2 gx' 0.325(2)/0.328(1), gy' 0.159(2)/0.170(1), gz' 10.18(3)/10.22(2), phi -53.8(2)/-56.2(1) deg, theta 2.513(8)/2.423(5) deg, zeta 40.7(4)/49.9(3) deg.
- Fig. 3 (p. 6): map of angle gamma between quantization axes (max 6.9 deg at theta_B 91.9, phi_B 265.5) and of |dg*|/g* (colour scale to 0.136).
- Fig. 4 (p. 7): LSES measurement; beta maps for 4 gates x 2 qubits, theta_B 80-100 deg; grey dashed lines beta = 0 (closed loops).
- Eq. (1) (p. 6): xi = sqrt(sum_i (dV_i^rms beta_i)^2).
- Fig. 5 (p. 9): xi maps; cuts I (theta_B 90.25), II (89.75), III (88.5), IV (91.0) with xi, |nz'|, T2*, T2H. Read from 400 dpi crop: T2* peaks I: Q2 21 ± 0.5 us, Q1 16 ± 0.5 us; T2H peaks I: Q2 240 ± 5, Q1 103 ± 5 us; II: Q2 T2* 19 us, T2H 277 ± 5 us; Q1 16 us, 135 ± 5 us. III: T2* 3.1-4.0 us, T2H 3.5-5.0 us (Q1 ~3.2/4.0, Q2 ~3.4/4.7 at phi_B 180). IV: T2* 1.8-3.3 us. xi in III: Q1 0.013-0.022 MHz, Q2 0.009-0.014 MHz; xi at the I maximum: Q1 0.015, Q2 0.008 MHz.
- Fig. 6 (p. 10): Q2 at phi_B 33, theta_B 90.25. 6a T2*(B) = 18.2, 12.4, 16.5, 14.7, 14.0 us (±0.3) at 10-50 mT; 6b T2H(B) = 396, 304, 243, 190, 116 us (±4); 6c f_Rabi 0.96 MHz, label "T2* = 21.3(8)", caption "21.1(6)"; 6d f_Rabi 0.46 MHz, T2H 396(5) us at 10 mT; 6e,f repeated traces (120, 60 min).
- Methods Eqs. (2)-(12) (p. 12-14): g-matrix fit, quantization axis, nz', hyperfine T2* ~ 1/(gz'|nz'|), beta.
- Supp. Fig. 1: stability diagram, PSB. Supp. Fig. 2: Larmor tracking (180 and 178 resonances) and fits.
- Supp. matrices (Sec. 3, 4): G and dG/dV for both qubits. Supp. Table 1: g-tensors of 13 Si-wafer pairs and this pair, gamma_max.
- Supp. Tables 2, 3: modulation rates; |G'xz|/|G'zz| 0.49-5.54 %.
- Supp. Fig. 3: |nz'| maps; T2* vs |nz'|.
- Supp. Eq. (9), Table 4: fit of dV_rms and cap factor C (Q1 1.81, Q2 1.72) to T2*, using measured T2H.

## Methods (as stated)

- Sample: one tile of a QARPET crossbar; one double dot (Q1, Q2), 200 nm plunger pitch; Ge/SiGe on Ge(001), 16 nm Ge well, 55 nm barrier (p. 3, 11-12).
- Mixing chamber ~100 mK; 3-axis vector magnet up to 50 mT; RF reflectometry; PSB readout (p. 12).
- g fit: least squares on g*(b) at 30 mT. LSES: square pulse, linear fit of resonance shift, then fit of six components of G' (p. 14).
- Coherence: Ramsey and Hahn echo; Fig. 5 points average 10 min of repeated traces; Fig. 6a,b 30 min averages; error bars = fit uncertainty.
- Unstated: decay-fit functions and exponents; echo time convention (tau_wait); detuning/phase protocol; how field alignment and magnet offsets/hysteresis were calibrated; uncertainties on Fig. 4 and Fig. 5 data; how many devices/pairs were screened; order in which dV_i fit and region selection were done.

## Supplementary material

Supplementary Sections 1-5 are included in the PDF. Nothing referred to is missing.

## Data and code availability

"will be openly available in the Zenodo repository 10.5281/zenodo.24743531 at the time of publication" (p. 14).

## Headline claims

1. Matching g-tensors (abstract) - tier 2
2. Well-aligned quantization axes for any field orientation (abstract) - tier 2
3. LSES mapping identifies common decoherence sweet spots (abstract, conclusions) - tier 2
4. Coherence enhancement requires concurrent suppression of charge and hyperfine noise (abstract, conclusions) - tier 2
5. Electrical noise remains limiting under hyperfine protection (conclusions) - tier 2
6. T2H = 396(5) us (abstract) - tier 2
7. Quality factor 364 (abstract) - tier 2
8. Basis for extending noise-protected operation to larger devices (abstract) - tier 2

## Open questions

- Q-1: Is region III a charge-noise hotspot according to the paper's own xi curves (Fig. 5e)? (p. 9)
- Q-2: Do the beta = 0 rings enclose high or low |beta|? (p. 6-7)
- Q-3: Main text attributes field-independent T2* to 73Ge; Supp. 5.1 says hyperfine is no longer dominant for |nz'| <= 0.3. Which? (p. 8, 31)
- Q-4: Does T2H(B) follow 1/|B|? (p. 8-9)
- Q-5: Q_H = 364 is stated "At B = 30 mT" but uses 10 mT values. (p. 9)
- Q-6: Fig. 6c gives T2* = 21.3(8) us, caption 21.1(6) us. (p. 10)
- Q-7: Are xi maps and region selection independent of the coherence data used to fit dV_i? (p. 7, 32)
- Q-8: Refs. [22] and [35] are the same work. (p. 17-19)
- No text addressed to a reviewer or AI system was found.
