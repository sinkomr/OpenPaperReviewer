# Phase 0: Extraction

## 1. Bibliographic header

- Title: Eigenmode and field imaging of a compact superconducting resonator array
- Authors (as printed): Benedek Gaál, Vincent Jouanny, Simone Frasca, Christophe Galland, Pasquale Scarlino, Valentin Goblot
- Server: arXiv:2611.13791v1 [quant-ph], submitted 10 Nov 2026 (PDF dated 11 Nov 2026), CC BY 4.0, 13 pages. Publicly available.
- Landing page (https://arxiv.org/abs/2611.13791v1, fetched 2026-12-26): only v1; no withdrawal or correction notice seen; no ancillary files seen.

## 2. Abstract (verbatim, from the arXiv listing; it matches the PDF)

"Superconducting resonator arrays can tailor the photonic environment for quantum information processing, but conventional port-based microwave spectroscopy alone does not resolve the rich spatial structure of their modes. Here, we apply laser scanning microscopy (LSM) and nitrogen-vacancy (NV) center magnetometry to a two-dimensional superconducting resonator array consisting of 33 lumped-element resonators arranged in a honeycomb lattice hosting topological edge states. We demonstrate the complementarity of the two techniques: LSM images the eigenmodes, while NV magnetometry maps the local microwave magnetic field amplitude. Using this spatial information, we experimentally validate that the realized lattice matches the design, we image the topological edge state and measure its sublattice polarization, and place an upper bound of ≈0.3% on the relative on-site frequency disorder in the lattice. Our work establishes a combined spatial characterization approach for compact superconducting resonator arrays with applications in hybrid spin–superconducting quantum systems."

## 3. Figures, tables, equations

- Fig. 1 (p. 2): device sketch, micrographs, spectrum (f), circuit (g), couplings (h). 1f read at 300 dpi: measured peaks near 3.24, 3.265, 3.33, 3.39, 3.455, 3.515, 3.57, 3.625, 3.685 GHz; calculated near 3.24, 3.27, 3.335, 3.39, 3.45, 3.505, 3.57, 3.635, 3.68 GHz (reading ±0.005).
- Eqs. 1–5 (p. 3): circuit Hamiltonian, tight binding, non-Hermitian H, S = iKGK^T − 1 (Eq. 4), Green's function.
- Fig. 2 (p. 3): LSM without diamond. Spectra (a), differential signal (b; the green trace sits at a baseline ≈0.28×10⁻⁴, the orange near 0.05×10⁻⁴), measured maps c–e labelled 3.228, 3.375, 3.665 GHz, simulated f–h. Arrows in a, b sit at ≈3.239, 3.388, 3.687 GHz (±0.003).
- Eq. 6–7 (p. 4): LSM response; sublattice polarization. Measured P ≈ 0.28; simulation with η: ≈0.26.
- Fig. 3 (p. 4): asymmetry A (Eq. 8) and mean participation ratio PR (Eq. 9) against σ and η. Measured lines A ≈ 0.0054 ± 0.0002, PR ≈ 26.8 ± 0.1 (read off the plot).
- Fig. 4 (p. 5): pulse scheme; ODMR (b); contrast against √P at τ = 600 ns (c); NV maps d (800 ns, 5.45 K, 2.875 GHz), e (400 ns, 5.95 K, 2.875 GHz), f (2.724 GHz, B ≠ 0, 5.45 K); simulated g–i. Pin = −8 dBm. Edge-mode P: 0.75 measured, 0.77 simulated, "maximal value of ≈0.9".
- Fig. 5 (p. 7): single resonator at 20 mK: QL = 747.2 ± 1.9, Qc = 756.5 ± 1.4, Qi = 5.9×10⁴ ± 8.9×10³.
- Table I (p. 8): L = 20 nH, CΣ = 109 fF (165 fF with diamond), f0 = 3.405 (2.77) GHz, Z = 427 (350) Ω, J′/J = 0.13, J″/J = 0.045, Q ≈ 300 (5 K), ≈10⁴ (20 mK), linewidth ≈10 MHz.
- Fig. 6 (p. 9): three more LSM maps (measured b–d at 3.254, 3.282, 3.305 GHz; simulated e–g) and eigenmodes h–j.
- Fig. 7 (p. 10): LSM with diamond, measured c–e (2.591, 2.703, 2.966 GHz), simulated f–h.
- Fig. 8 (p. 10): A and PR against coupling disorder σJ with 0.3% on-site disorder; σJ ≲ 2.5 MHz.
- Fig. 9 (p. 11): spectrum of one mode after a 0.5 mW, 1 ms pulse; delays 0 to 16 ms.
- Fig. 10 (p. 11): T1 decay, six points from ≈20 ms to 2×10⁴ ms, fit T1 ≈ 183 ms.

## 4. Methods

- Sample: one device, 33 resonators, NbTiN 25 nm on 200 nm SiO2 on Si, Tc ≈ 12 K, Lk = 7 pH/□; one single-resonator chip (App. A); one diamond on the array (~200 µm thick, few-µm NV layer, 12C-enriched, 2–3 ppm); an "identical diamond sample" for T1.
- Lists of samples: abstract "a two-dimensional superconducting resonator array consisting of 33 lumped-element resonators"; main text the same device with and without diamond; App. A "a single resonator side-coupled to a coplanar waveguide"; App. K "an identical diamond sample". Data shown: the array (Figs. 1, 2, 4, 6, 7, 9), single resonator (Fig. 5), second diamond (Fig. 10).
- LSM: 520 nm, 1.2 µW, ≈30 µm spot; |S21,on − S21,off| integrated over 16.5 MHz around each of 14 peaks. σ and η from comparison of A and PR with simulations.
- NV: pulsed ODMR with fixed MW length, 20 ms dead time, 90 µs readout; contrast maps normalized to Σ|Cj|² = 1.
- Diamond–device distance 250 nm to 1 µm by white-light interferometry; 2.5% gradient of on-site and coupling energies.
- Left unstated: baseline or noise-floor treatment of the LSM differential signal; the list of 14 peak frequencies and per-mode A and PR; whether the mean A is of |A|; meaning of the bands in Figs. 3 and 8 and number of realizations; confidence level of the bounds; integration times and repeat scans; how the gradient value and direction were obtained; τMW for Fig. 4f; a measurement of the LSM non-locality.

## 5. Supplementary material

None supplied; the main text refers only to its own appendices A–K, all present.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. 33-resonator honeycomb array hosting topological edge states (Abstract; Sec. II). Tier 1.
2. LSM images the eigenmodes (Abstract; Sec. III). Tier 2.
3. NV magnetometry maps the local microwave field amplitude (Abstract; Sec. IV). Tier 2.
4. Realized lattice matches the design (Abstract; Sec. V). Tier 2.
5. The topological edge state is imaged and its sublattice polarization measured (Abstract; Sec. IV). Tier 2.
6. Upper bound ≈0.3% on on-site frequency disorder (Abstract; Sec. V). Tier 2.
7. A combined characterization approach is established (Abstract; Sec. V). Tier 2.

## 8. Open questions

- Q-1: Does the mean asymmetry 0.0054 (Fig. 3) agree with the asymmetry of the maps shown in Figs. 2 and 6? (pp. 3, 4, 9)
- Q-2: Is ≈0.3% an estimate (Sec. III) or an upper bound (Abstract, Sec. V), and at what confidence? (pp. 1, 5, 7)
- Q-3: Is there a background or noise floor in the integrated |ΔS21|, and how much of η and of P = 0.28 does it account for? (p. 4)
- Q-4: Why do the frequencies printed on Fig. 2c–e differ by 11–22 MHz from the arrows in Fig. 2a,b, against a 16.5 MHz window? (p. 3)
- Q-5: Does Eq. 4 give |S| ≤ 1 in reflection? (p. 3)
- Q-6: Does the Fig. 4c calibration (600 ns, one hyperfine line) apply to maps taken with 800 and 400 ns at B = 0? (p. 5)
- Q-7: Is the Rabi frequency gµB B⊥/ħ right for a linearly polarized drive on a spin-1 transition? (p. 6)
- Q-8: Do the two techniques ever image the same mode under the same conditions? (pp. 3–6)
- Q-9: Is the green trace of Fig. 2b offset for display, or is that its baseline? (p. 3)
