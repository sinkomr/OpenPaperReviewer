# 00 Extraction

## 1. Bibliographic header

- Title: Microwave Loss in Low-Temperature ICPCVD Silicon Nitride: Dependence on Precursor Ratio and RF Substrate Bias
- Authors as printed: H. Athreya, J. Cornelison, M. Mikhailov, R.J.H. van der Kolk, C. Chang, T. Cecil, M. N. Ali, J. A. Zebrowski
- Server: arXiv (astro-ph.IM). Comments line: "6 pages, 4 figures, Conference Manuscript for the ASC 2026 Special Issue of the IEEE Transactions on Applied Superconductivity"
- Identifier: arXiv:2610.10767. Version reviewed: v1 (7 Oct 2026). Publicly available: yes.
- Notices: none found on the listing page https://arxiv.org/abs/2610.10767v1 (no withdrawal, no journal reference, no ancillary files).

## 2. Abstract (verbatim)

"Low-loss dielectric films are an important component of superconducting circuits with applications ranging from quantum information to superconducting detectors for astrophysics. In millimeter-wave detector circuits, dielectric loss can be the limiting factor on efficiency and resonator performance. Some advantageous detector fabrication architectures require dielectric deposition at temperatures substantially lower than those conventionally used to achieve low dielectric loss. In this work, we characterize silicon nitride (SiNx) films deposited by inductively coupled plasma chemical vapor deposition (ICPCVD) at 150 °C for use in temperature-constrained superconducting detector fabrication. We measure the dielectric loss tangent of these films at ∼ 4 − 7 GHz using superconducting niobium microstrip resonators and extract the loss by fitting the temperature-dependent resonant frequency to a two-level-system model. We vary the N2/SiH4 precursor-flow ratio between dielectric depositions and find a clear trend of decreasing loss with decreasing N2/SiH4. We additionally find that applying an RF substrate bias during deposition reduces the loss compared to films deposited without bias. These results identify precursor ratio and substrate bias as practical process parameters for improving low-temperature SiNx for superconducting detector circuits."

The listing-page abstract matches.

## 3. Figures, tables, equation

- Fig. 1 (p. 2): top and cross-section schematics of one resonator, SEM image, packaged chip. No strip width or coupling values given in text or legibly in the schematic.
- Table I (p. 3): deposition and results, one row per recipe.

| Material | N2 (sccm) | SiH4 (sccm) | N2/SiH4 (derived) | stress (MPa) | n (632.8 nm) | tan δ | σ | σ/tan δ (derived) |
|---|---|---|---|---|---|---|---|---|
| SiNx | 30 | 21 | 1.43 | -48 | 1.79 | 3.30e-3 | 3.3e-5 | 1.0% |
| SiNx | 25 | 26 | 0.96 | -283 | 2.10 | 9.14e-4 | 9.5e-6 | 1.0% |
| SiNx+RF | 25 | 26 | 0.96 | -734 | 2.06 | 3.68e-4 | 4.7e-6 | 1.3% |
| SiNx | 21 | 30 | 0.70 | -294 | 2.50 | 4.68e-4 | 6.6e-6 | 1.4% |
| SiNx+RF | 21 | 30 | 0.70 | -638 | 2.40 | 1.04e-4 | 8.2e-6 | 7.9% |
| a-Si:H | 0 | 20 | 0 | -60 | 3.30 | 6.04e-5 | 3.7e-6 | 6.1% |

- Eq. 1 (p. 3): TLS frequency shift, (f(T) − f0)/f0 = (F tan δ/π)[Re Ψ(1/2 − ħf0/(j kB T)) − log(ħf0/(kB T))].
- Fig. 2 (p. 3): Δf0/f0 against T for one resonator; "Best Fit Values: f0 = 5.50 GHz, tan δ = 4.64e-4". Read from the 350 dpi crop (±0.1e-4): green fit ≈ 2.58e-4 at 1.7 K, data ≈ 2.03e-4 at 1.7 K; minimum of fit ≈ -0.30e-4 near 0.12 K. Up (blue) and down (red) sweeps separate by up to ≈ 0.3e-4 near 0.2 to 0.3 K. Points become "excluded" (x) from about 1.25 K.
- Fig. 3 (p. 4): tan δ against N2/SiH4 (left, with a log-space linear fit to the three unbiased SiNx points) and against n (right). Fit intercept at ratio 0 read as ≈ 6.5e-5 (±0.3e-5).
- Fig. 4 (p. 4): tan δ against deposition temperature, this work and nine literature sources. Read (log axis, about ±10%): SiNx PECVD 100 °C ≈ 2e-4 and 1.1e-3 (label 2 = ref. [3]); a-Si:H PECVD 100 °C ≈ 1.0e-5 (label 3 = ref. [17]); a-Ge thermal evaporation 21 °C ≈ 1.1e-5 and 1.3e-5 (label 5 = ref. [19]); SiNx ICPCVD 300 °C ≈ 2.5e-5 to 1.2e-3 (label 9 = ref. [13]). This work: six squares, 6e-5 to 3.3e-3.

## 4. Methods

- Resonators: half-wave Nb microstrip, four per 1 cm × 1 cm chip, coupled to a CPW feedline; lengths 7 to 8.5 mm; frequencies "4.5 GHz to 6.5 GHz" spaced ∼0.3 GHz (p. 2); design after ref. [10]; F ≈ 1 by design (p. 2, p. 3).
- Stack (p. 2): high-resistivity Si, BOE strip; sputtered Nb 170 nm + reactively sputtered NbTiN 30 nm; e-beam lithography, SF6/O2 RIE; dielectric 300 nm; top Nb 400 nm, e-beam evaporated, lift-off, no intentional heating.
- Dielectric (p. 2): Oxford PlasmaPro100 ICPCVD, 150 °C. SiNx: SiH4 + N2, 2 mTorr, ICP 500 W. a-Si:H: SiH4 + Ar, 5 mTorr, ICP 1000 W. RF bias 5 W for "a second set of samples".
- Film characterisation (p. 2): n at 632.8 nm; stress by wafer curvature.
- Measurement (p. 2, p. 3): light-tight box, ADR base 0.1 K; VNA |S21| over 4 to 7 GHz; up and down ramps 0.1 to 1.5 K, 15 min each; some ∼1 h sweeps, difference in tan δ < 3%; points dominated by pair breaking excluded.
- Statistics (p. 3): mean and 1σ sample standard deviation over resonators; recipes measured on more than one sample pooled; "Between three and four resonators contributed to each value".
- Sample lists: abstract (SiNx at several ratios, with and without bias); Table I (six recipes: three unbiased SiNx, two biased SiNx, one a-Si:H); Fig. 3 and Fig. 4 show all six; conclusion (unbiased and biased SiNx; a-Si:H not mentioned).
- Not stated: number of chips and deposition runs per recipe; which recipes were measured on more than one sample; resonator count per recipe; strip width; computed F per film; VNA power; quality factors; Tc of either Nb film; criterion for excluding high-temperature points; fit free parameters; a-Si:H flow of Ar; film thickness as measured; dates or order of depositions.

## 5. Supplementary material

None supplied, none referred to, no ancillary files.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. tan δ is measured at about 4 to 7 GHz by a TLS fit to the temperature-dependent frequency (abstract, p. 1). Tier 1.
2. Loss of SiNx decreases with decreasing N2/SiH4 at 150 °C (abstract, p. 1). Tier 2.
3. The unbiased loss is log-linear in N2/SiH4 (conclusion, p. 5). Tier 2.
4. No sharp drop, unlike ref. [13] at 300 °C (p. 4, p. 5). Tier 2.
5. RF substrate bias reduces the loss (abstract, conclusion). Tier 2.
6. Biased films reach tan δ = 1.04e-4 (conclusion, p. 5). Tier 2.
7. The values are among the lowest reported for SiNx deposited at or below 150 °C (conclusion, p. 5). Tier 2.
8. Ratio and bias are practical process parameters for low-temperature SiNx (abstract). Tier 1.

## 8. Open questions

- Q-1 (p. 4): The text says n increases from 1.79 to 2.50 "as the N2/SiH4 ratio increases"; does Table I not show the opposite?
- Q-2 (p. 3): Are the quoted σ (about 1%) smaller than the "< 3%" sweep-rate effect and than chip-to-chip variation?
- Q-3 (p. 3): How many chips and depositions stand behind each recipe?
- Q-4 (p. 5): Does Fig. 4 itself show dielectrics at or below 150 °C with much lower loss than this work?
- Q-5 (p. 4): Is the a-Si:H point, grown with a different gas, pressure and ICP power, a fair continuation of the SiNx series?
- Q-6 (p. 3): How are pair-breaking points chosen, and how much does the choice move tan δ for the low-loss films?
- Q-7 (p. 3): How large is F for this geometry?
- Q-8 (p. 4): Does n alone show that bias leaves composition unchanged (bias also changes density and H content)?
- Q-9 (p. 4): Do the Paik and Osborn details (ratios, fixed SiH4, 4 W RF, loss values) match the source?
- Q-10 (p. 1): Do refs. [3], [4], [5], [11], [12] say what they are cited for?
- Q-11 (p. 1, p. 2): Abstract says ∼4–7 GHz; resonators span 4.5 to 6.5 GHz (the sweep range is 4–7 GHz).
- Q-12 (p. 3): The "resonant absorption by TLS" statement: is it what a frequency-shift measurement probes, and is it shown to dominate?
