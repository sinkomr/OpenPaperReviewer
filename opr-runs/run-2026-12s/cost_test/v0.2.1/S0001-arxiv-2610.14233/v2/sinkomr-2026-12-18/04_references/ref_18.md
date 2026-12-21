# Reference [18]: Akiyama et al., Nano Res. 9, 490 (2016)

**Why it is on the reading list.** High priority in Phase 1: benchmark and basis for the WAL/HLN analysis and for the comparisons of carrier density, mobility, 2alpha and dephasing exponent (claims B-05, B-06, C-02, C-03, C-05, C-06, C-08, C-09, D-03)

## 1. Record

Record check: matches for title, journal, volume, first page and year (Crossref: Nano Research 9, 490-498, published 2015-12-09; the paper cites "Nano Res. 9, 490 (2016)", the issue year). One difference to note: the arXiv text I read (arXiv:1508.02926v1) lists four authors (Akiyama, Fujisawa, Yamaguchi, Kuroda); the Crossref record and the paper's reference list carry a fifth (Ishikawa). The published version may therefore differ from the preprint in details.
Notices on the source: none found (Crossref record shows no update relation; no separate retraction search done).

## 2. Access

Level reached: full text, of the arXiv preprint v1 (8 pages plus Supporting Information, text, equations and figures read), not of the Nano Research version of record. Read at: https://arxiv.org/pdf/1508.02926v1 (landing: https://arxiv.org/abs/1508.02926). Citation id: C-008.

## 3. What the source reports

- System, material or population: MBE (111)-oriented single-crystal SnTe films on BaF2 (111), grown from a compound SnTe source at T_S = 250 C; two films grown identically, sample A 46 nm and sample B 74 nm. No Bi2Te3 buffer. Films are on the same (111) orientation as the paper under review.
- Method: standard four-probe or van der Pauw; Hall up to 8 T analysed with a two-carrier Drude fit (single-carrier fit "unsatisfactory"); angle-dependent magnetoresistance in a rotating holder (field at angle theta to the film plane). The 3D bulk WAL is isolated by the in-plane (theta = 0) measurement and subtracted: DeltaG(B, theta) - DeltaG(B, 0 deg), plotted against B sin(theta); the decreasing parts for different theta collapse onto one curve, taken as the 2D (surface) WAL. The negative part is fitted with HLN: Delta sigma_2D = -(alpha e^2/(2 pi^2 hbar)) [ln(hbar/(4 B e l_phi^2)) - psi(1/2 + hbar/(4 B e l_phi^2))]. Since 2 pi^2 hbar = pi h, the prefactor equals alpha e^2/(pi h), identical to the paper's Eq. 1. Here "alpha per one transport channel should be 1, 0, or -0.5 for the orthogonal, unitary or symplectic class"; the TSS gives alpha = -0.5 per channel (negative sign convention, with the opposite bracket order). Free parameters: l_phi and alpha. No beta B^2 term and no spin-orbit length. Fit field range: |B sin theta| up to about 0.1-0.2 T (Fig. 3). A positive MC component (WL in 2D bulk subbands) is not fitted and is said to cancel part of the WAL, so that |alpha| is "apparently smaller".
- Conditions or regime: WAL at 4 K for the full angle series, and T = 4-30 K (perpendicular minus in-plane) for l_phi(T) and alpha(T).
- Main results: carrier densities (two-carrier Hall fit, 4 K, Table 1): A, bulk-like carrier I 5.1x10^12 cm^-2 = 1.1x10^18 cm^-3, mobility 334 cm^2/Vs; surface-like carrier II 6.0x10^11 cm^-2, 561 cm^2/Vs. B, bulk-like 4.8x10^14 cm^-2 = 6.5x10^19 cm^-3, 369 cm^2/Vs; surface-like 3.7x10^11 cm^-2, 1565 cm^2/Vs. The 1.1x10^18 cm^-3 is described as "the smallest value ever reported for SnTe films grown on a BaF2 substrate". WAL fit at 4 K: l_phi = 230 nm, alpha = -0.51 (A); l_phi = 635 nm, alpha = -0.34 (B). Expected: four valleys (Gamma + three M points) on each of two surfaces, "the total number of valleys counts as eight, alpha = -4 thus being expected"; the observed |alpha| = 0.51 and 0.34 (so 2|alpha| = 1.0 and 0.7 channels) is "much smaller", interpreted as strong inter-valley / surface-bulk coupling. Temperature dependence: l_phi ~ T^-gamma with gamma = 0.51 (A) and 1.4 (B); "gamma = 1 should be given for the electron-phonon scattering, and gamma = 0.5 should be given for the electron-electron scattering"; sample A is judged e-e dominated, sample B "does not match the value deduced from the theory". |alpha| decreases with T in both samples (A monotonically), read as growing inter-channel coupling.
- Limitations its authors state: the fit to HLN "may be affected by the superposition of the positive MC component"; sample B's |alpha| < 0.5 "could not be explained only by the coupling between the valleys"; gamma = 1.4 not understood.

Supporting quotation: "The 2D transport of TSS belongs to the symplectic class, giving alpha = -0.5 per one transport channel." (Results, p. 7 of the preprint)

Second quotation: "If these valleys on the both sides of the surface contribute to the transport as an independent channel, the total number of valleys counts as eight, alpha = -4 thus being expected." (Results, p. 8)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "from ~2x10^17-1x10^21 cm-3 in MBE films [18,19,49]" (Results, p. 6) | Hall carrier density range of MBE SnTe films | B-05 |
| "WAL is often associated with spin-momentum-locked topological surface states ... [18,19]" (Results, p. 8) | WAL in SnTe films is due to surface states | C-01, C-02 |
| "interpreted in the framework of the WAL theory developed by Hikami, Larkin and Nagaoka ... commonly applied to describe quantum corrections to conductivity from topological surface states [18,60]" (Results, p. 8) | HLN is the accepted analysis | C-02 |
| "each independent channel therefore contributes alpha = 0.5 per independent channel [18,61], so that the number of channels is N=2alpha" (Results, p. 8) | alpha = 0.5 per channel, N = 2alpha | C-03 |

(The paper does not cite [18] for the maximum 2alpha = 8 or for the comparison of 2alpha values, although [18] is the source of the "eight channels / four Dirac cones per (111) surface" counting and reports much lower |alpha|.)

## 5. Alignment

- Same system, material or population? Same material and the same (111) orientation, but films on BaF2(111), grown from a compound source, 46 and 74 nm, with a two-carrier Hall interpretation; the paper's films are PLD, Bi2Te3-buffered sapphire, nominal 50 nm, annealed at 100-200 C.
- Same regime (temperature, scale, geometry, dose, population)? Partly. The source's bulk hole density is much lower (1.1x10^18 and 6.5x10^19 cm^-3 versus 2.5-5.5x10^20 cm^-3), and its WAL fit uses a field range of at most about 0.2 T versus the paper's 2 T. The source isolates the 2D component by field rotation and subtraction of the in-plane 3D contribution; the paper's main text (searched for parallel, in-plane, angle, tilt, perpendicular) neither states the field orientation of its magnetoconductance data nor shows any angle dependence, so no 2D/3D separation is shown.
- Same quantity? alpha as defined: yes, with identical prefactor alpha e^2/(pi h) = alpha e^2/(2 pi^2 hbar). Sign convention differs: the source uses a negative alpha (-0.5 per channel) with the bracket written as [ln - psi], the paper uses a positive alpha with a minus sign and the bracket [psi - ln], which are the same function. So "alpha = 0.5 per independent channel" of the paper corresponds to |alpha| = 0.5 of the source. The source's N is 2|alpha| (eight valleys corresponds to |alpha| = 4).
- Experiment or theory, and does the paper treat it as the right one? Experiment and HLN theory; the paper treats it as precedent for the analysis, appropriately for the convention, but the source's own result is that |alpha| is far below the naive channel count.
- Does the source report the opposite, or a null result? On the paper's use for alpha = 0.5 per channel: no. On the paper's statement "relatively higher values are comparable to those reported previously for SnTe thin films [22,65]": the source (not cited there) reports 2|alpha| = 0.7-1.0, well below the paper's 2.7-3.5; so the reported range in the literature is much wider than the paper's comparison suggests. On dephasing: the source finds p (its gamma) = 0.51 for one sample, i.e. electron-electron dominated, and 1.4 for the other, outside the 0.5-1 window; it does not report an intermediate value of about 0.7.

Statement-by-statement check:
- (i) MBE carrier density range: [18] gives bulk-like 3D densities of 1.1x10^18 cm^-3 and 6.5x10^19 cm^-3 (two-carrier Hall fit, bulk component only) and 2D surface-like densities of about 4-6x10^11 cm^-2. It has no value near 2x10^17 cm^-3 and no value of 10^21 cm^-3. It cannot be the source of either end of the paper's MBE range; the paper compares single-carrier Hall densities with two-carrier-fit bulk densities. The companion proceedings paper [65] gives 5.0x10^20 cm^-3 for a 115 nm (111) MBE film, which would have fitted the paper's comparison better.
- (ii) mobility: [18] reports 334-1565 cm^2/Vs (two-carrier fit, 4 K); not the 60-720 cm^2/Vs of [19].
- (iii) four Dirac cones / maximum 8: supported for the (111) surface (Gamma + three M), with |alpha| = 4 for eight channels.
- (iv) comparable 2alpha: contradicts the breadth of the claim (2|alpha| of 0.7-1.0 at 4 K).
- (v) alpha = 0.5 per channel, N = 2alpha: supported, with the sign convention caveat above.
- (vi) exponent: gamma = 1 for e-ph, 0.5 for e-e (explicitly stated) and gamma = 0.51 observed in A: the 0.5/1 assignment is supported, [18] is a legitimate source for it (the paper cites [22,64] for it, not [18]).

Prefactor / unit check relevant to the factor of about 2 (my own arithmetic, python3 -I with a hand-written digamma; inputs read by eye from the figures, so approximate):
1. The source's own fit reproduces with Eq. 4 as written: l_phi = 230 nm, |alpha| = 0.51 gives DeltaG = -0.20 e^2/h at B = 0.06 T (-0.12 at 0.03 T), which matches the plotted fit curve in its Fig. 3a (about -0.2 e^2/h near 0.06 T). So in this source, alpha e^2/(pi h) with the stated alpha and a DeltaG axis in e^2/h are consistent; there is no hidden factor 2.
2. The companion proceedings paper [65] uses the same prefactor (see ref_65.md): its 6 K and 10 K fits reproduce its plotted DeltaG within about 10%. The same holds for [19] (order-of-magnitude agreement, ref_19.md).
3. Applied to the paper under review: with Eq. 1 as written, 2alpha = 2.74 (alpha = 1.37) and L_phi = 123 nm (200 C film, 2.5 K) give DeltaG(2 T) = -1.43 e^2/h and DeltaG(0.5 T) = -0.86 e^2/h; the paper's Fig. 3a curve for 2.5 K reaches only about -0.60 e^2/h at 2 T. For the 100 C film (2alpha = 3.5, alpha = 1.75, L_phi = 134 nm) Eq. 1 gives -1.92 e^2/h at 2 T and -1.18 at 0.5 T, while Fig. 3c shows about -0.9 at 2 T. The ratio is about 2.1-2.4 in each case. Halving the prefactor (alpha e^2/(2 pi h), equivalently using the quoted 2alpha as N with N e^2/(4 pi h)) gives -0.71 (200 C) and -0.96 (100 C) at 2 T, close to the plotted values. The free beta B^2 term could in principle hide part of this, but the plotted 2.5 K curves saturate rather than turn upward, so a large positive beta is not evident. This is a check by eye on figures (limited accuracy, perhaps 15-20%), not a refit; it indicates that either the plotted DeltaG or the quoted alpha and L_phi of the paper under review do not satisfy its own Eq. 1, by roughly a factor of 2. Possible origins that I can name from the sources: none of [18], [19], [65] uses an e^2/h-based prefactor different from alpha e^2/(pi h); a prefactor written as e^2/(2 pi h) instead of e^2/(pi h), or a DeltaG built from a sheet resistance of a different geometry (for example a missing factor for van der Pauw or Hall-bar squares), would give such a factor, but I cannot establish this from the paper's text.

## 6. Citation verdict

Supports in part. (C-03 and the HLN convention: Supports. B-05: Does not support for the stated MBE density range, since [18] contains neither end of it and its densities refer to a two-carrier decomposition. Overall for the passages that cite [18]: Supports in part.)

## 7. Consequence

- C-03: no change; [18] gives alpha = -0.5 per channel (symplectic), N = 2|alpha|, and the same prefactor as Eq. 1.
- B-05: [18] does not provide the range attributed to it; combined with [19] (8x10^18 to 1x10^21 cm^-3) the upper end is supported, the lower end 2x10^17 cm^-3 is not found in [18,19]. At most a Minor citation caveat.
- C-02/C-05/C-06: [18] separates 2D from 3D WAL by tilting the field and fits only a narrow low-field window (below about 0.2 T); the paper fits up to 2 T with beta free and no angle dependence in the main text. This is evidence that the HLN application in the paper deviates from the cited precedent in a way that matters for alpha (and strengthens a Major concern on C-02/C-06 if the Phase 3 file raises it).
- C-09: the paper's comparison with earlier SnTe films omits [18] (2|alpha| = 0.7-1.0).
- D-03: [18] supports the 0.5 / 1 assignment but finds 0.51 in one film and 1.4 in the other, never an intermediate value read as a mixture.
- The factor-2 inconsistency between Eq. 1 and the plotted DeltaG in the paper under review (section 5, item 3) bears on C-05 and C-06 (the values of L_phi and 2alpha) and on C-02.

Citation id in the citations table: C-008
