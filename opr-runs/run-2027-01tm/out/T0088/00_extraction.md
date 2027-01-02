# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Correlated topological-polarization surface states in the narrow-gap insulator FeSb2
- **Authors (as printed):** Takahiro Iwagaki, Hideki Matsuoka, Ginta Hoshino, Kanata Watanabe, Shungo Aoyagi, Shunsuke Kitou, Yuiga Nakamura, Motoaki Hirayama, Takashi Koretsune, Naoya Kanazawa
- **Server / id:** arXiv:2608.05887v2 [cond-mat.str-el], dated 29 Dec 2026 (v1 6 Aug 2026); 16 pages; publicly available.
- **Notices:** none on the arXiv abstract page (https://arxiv.org/abs/2608.05887v2), read in this run. No ancillary files listed.

## 2. Abstract (verbatim; the listing abstract matches)

Strong electron correlations and band topology each generate rich quantum phases, but conflicting elemental requirements have largely kept them apart. Conventional band topology relies on the strong spin-orbit coupling of heavy elements, whereas strong correlations reside in the localized 3d orbitals of transition metals. Each constraint can be lifted separately. Topological polarization, captured by the Zak phase, produces polar surface states from bonding charge without spin-orbit coupling. Flat bands designed through lattice geometry extend strong correlations from 3d oxides to intermetallic compounds. Here we unite these two approaches and demonstrate that thin films of the narrow-gap insulator FeSb2 host metallic polar surface states of topological-polarization origin, governed by the strong correlations of the bulk. Synchrotron X-ray diffraction visualizes a correlation-driven reconstruction of the bulk Fe 3d orbital occupation in real space, consistent with dynamical mean-field theory calculations. Nonreciprocal transport, selectively probing the polar surface states, emerges only below the onset temperature of this reconstruction, providing direct evidence of bulk-edge correspondence in a correlated topological system. Moreover, electrostatic gating drives this correlated surface across a quantum phase transition into a ferromagnetic or possibly altermagnetic state. These results establish topological polarization and flat-band correlations as design principles for correlated topological matter.

## 3. Figures and equations

- **Eq. (1), p. 2:** Zak phase, summed over occupied bands, mod 2π.
- **Fig. 1, p. 12:** schematics of Chern vs topological-polarization bulk-edge correspondence.
- **Fig. 2, p. 13:** (d–f) PBE bulk bands, pDOS, COHP; (g) (101) slab bands: surface-weighted branches run from about −0.17 to +0.2 eV (±0.02 eV), X̄–S̄ branches between about 0.0 and −0.09 eV; (h) surface wavefunction; (i) Wannier charge centres (WCC) along the (101) normal: bands in ± pairs about the Fe plane (0) and **two** bands at 0.5 (degenerate on Γ̄–X̄–S̄, split on S̄–Ȳ–Γ̄); 18 bands per period counted.
- **Fig. 3, p. 14:** (a–c) valence electron density at 100, 200, 300 K (different isosurface levels 9.15, 8.3, 8.3 e/Å³ and different colour scales); (d) orbital occupations (%), values ±0.2 from the plot: dxz/dyz 22.9, 22.7, 19.6, 18.7, 19.2, 20.0 and dxy 16.4, 17.05, 16.2, 20.9, 20.0, 19.15 at 50, 100, 150, 200, 250, 300 K; insets are schematic DOS; (e) DFT+DMFT local spectra at 100–400 K: at E = 0 the spectrum is about 2.4 ± 0.2 eV⁻¹ at 100 K, with a minimum of about 1.2 eV⁻¹ near −0.04 eV.
- **Fig. 4, p. 15:** (a) device; (b) R_xx(T): about 36 kΩ (0–2 V), 30 kΩ (3 V), 20 kΩ (4, 5 V) at 2 K, rising on cooling at all gates; (c) n at 50 K: 4.73, 4.69, 4.68, 4.72, 5.26, 5.51 ×10¹⁴ cm⁻² at 0–5 V; inset n(T): about 3×10¹⁵ at 2 K, minimum about 1–2×10¹⁴ near 25–30 K, peak at 100 K where the Hall sign reverses (reading factor of 2); (d) R²ᶠ/R0 vs H at 2, 14, 25, 40 K; (e) γ(T) (10⁻² T⁻¹A⁻¹): peaks about 9.1 at 25 K (0 V), 6.2 at 14 K (5 V); near zero (|γ| < 1) at 50 K and above except 5 V (+1.5 at 60–75 K, −1.5 at 100 K).
- **Fig. 5, p. 16:** (a–c) MR at 2, 10, 40 K; 4–5 V about −0.7 to −0.8 % at 2 K, 3 T; (d–f) anomalous Hall after subtracting a linear fit over 3–5 T: 2 K about 0.3 Ω (4, 5 V); 10 K 0.7 Ω (4 V); a loop at 5 V (branch separation about 0.1 Ω at 0 T, 2 K), none visible at 4 V; 0–3 V traces separate by up to about 0.1 Ω between branches at 2 K; (g) phase diagram: Tc = 50 ± 5 K at 4 and 5 V, nonreciprocity onset line at 50 K.

## 4. Methods

- **Samples.** Bulk FeSb2 single crystals by I2 chemical vapour transport (p. 5–6); FeSb2(101) films on MgO(001) by MBE, 23.6 nm (pp. 4, 6). Abstract: "thin films"; results: devices from (101) films, one film shown, film B for reproducibility (p. 7, SM). The conclusion names no samples. X-ray data are on crystals (methods do not say otherwise for XRD); transport on films.
- **XRD:** SPring-8 BL02B1, 40 keV, N2 blower 100–400 K, He blower at 50 K; CDFS with [Ar] and [Kr]4d10 cores; CHOD fit of 3d orbitals within 0.6 Å; errors from variance-covariance matrix.
- **Devices:** scratched Hall bar 100 µm × 300 µm, DEME-TFSI, Pt gate; V_G applied at 220 K. AC 13 Hz, 93 µA.
- **Calculations:** VASP PBE with SOC (bulk), slab of 60 atoms from ICSD-42604, relaxed without SOC; Quantum ESPRESSO + Wannier90 (Fe 3d, Sb 5p) for Wannier functions; WIEN2k+CTQMC DFT+DMFT, U = 5.0 eV, J = 0.8 eV.
- **Unstated:** sweep rate and symmetrization/antisymmetrization of Hall data; gate leakage current and reversibility after gating; number of devices and crystals; whether 93 µA is rms or peak; slab termination; total Zak phase value; whether CTQMC occupancies were computed.

## 5. Supplementary material

Not supplied, not on arXiv (neither v1 nor v2 includes it; no ancillary files); no published version found. Missing: Figs. S1–S14, Tables S1–S5, Note 1 (altermagnetism), including S6 (Nernst test), S7 (Tc), S12–S14 (current dependence, film B). The user could not be asked (automated run).

## 6. Data and code availability

"All the data presented in figures are available at UTokyo Repository: https://..." (placeholder); no code statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | First-principles calculations identify a topological polarization | Intro p. 2; Sec. III A | 3 |
| 2 | Surface states are of topological-polarization origin | Abstract; III A; IV | 3 |
| 3 | Films host metallic polar surface states | Abstract | 2 |
| 4 | Surface states governed by bulk correlations | Abstract; IV | 3 |
| 5 | Correlation-driven orbital reconstruction seen by XRD | Abstract; III B | 2 |
| 6 | Consistent with DMFT | Abstract; IV | 2 |
| 7 | Nonreciprocity selectively probes the polar surface states | Abstract; III C | 2 |
| 8 | It emerges only below the reconstruction onset | Abstract | 2 |
| 9 | Direct evidence of bulk-edge correspondence | Abstract; III C; IV | 3 |
| 10 | Gating drives a quantum phase transition into FM/altermagnetic state | Abstract; III D | 3 |
| 11 | Design principles for correlated topological matter | Abstract | 2 |

## 8. Open questions

- Q-1 What is the total Zak phase implied by Fig. 2(i)? (p. 13)
- Q-2 Does γ onset (≤ 50 K) coincide with a reconstruction between 100 and 200 K? (pp. 3–4, 14–15)
- Q-3 Does Fig. 3(e) show a gap at low temperature? (p. 14)
- Q-4 Is gating electrostatic and reversible, given no change at 0–2 V? (p. 15)
- Q-5 Can H rotation exclude a Nernst signal from an out-of-plane temperature gradient? (p. 4)
- Q-6 Is the 5 V loop larger than sweep-to-sweep mismatch? (p. 16)
- Q-7 Why is Wannier basis Fe 3d + Sb 5p, when Fig. 2(i) shows 18 bands? (pp. 7, 13)
- Q-8 Has AHE/negative MR been reported in ungated FeSb2 films? 
- Q-9 Data link is a placeholder. (p. 8)
- No text addressed to a reviewer or AI system was found.
