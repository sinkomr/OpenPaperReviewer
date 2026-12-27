# Extraction

## 1. Bibliographic header

- Title: Micromagnet engineering for enhanced addressability of donor-cluster arrays in silicon
- Authors as printed: Hao Wang, Bao-Long Zhao, Shi-Hang Zhang, Zi-Liang Jin, Huan Shu, Peihao Huang, Guan-Yong Wang, Ming-Chao Duan, Tian-Luo Pan, Tao Xin, Guang-Chong Hu, Zhen Tian, Da-Peng Yu, Yu He
- Identifier: arXiv:2610.04584v1 [cond-mat.mes-hall], submitted 3 Oct 2026; 12 pages, 4 figures. Public.
- Listing gives journal reference Chinese Physics B, doi:10.1088/1674-1056/ae4b29 (Crossref: vol. 35, issue 12, 120304, print date 2026-12-01). The version reviewed is arXiv v1.
- Notices: none seen on the arXiv abstract page (https://arxiv.org/abs/2610.04584v1); the Crossref record carries no update or retraction. The publisher landing page returned only a generic page, so it was not read.

## 2. Abstract (verbatim, from the paper)

"Phosphorus donors in silicon are one of the promising platforms for fault-tolerant quantum computing, owing to their long coherence times and compatibility with complementary metal-oxide-semiconductor (CMOS) technology. However, a key bottleneck for scaling this platform lies in the independent addressability of individual spin qubits. Here, we present a scalable quantum processor architecture that integrates scanning tunneling microscope (STM)-defined phosphorus donor-cluster arrays with on-chip micromagnets. By generating magnetic field gradients, the micromagnets enable a broader addressable frequency range compared to the addressing scheme based solely on variations in hyperfine (HF) interactions, which arise from the randomness of intra-cluster configurations. Through micromagnetic simulations to optimize micromagnet geometry, we demonstrate that these structures are compatible with customized array designs, facilitating the integration of over 120 atomic spin qubits and enabling frequency multiplexing with a single microwave antenna, which greatly reduces the overhead of fan-out addressing lines. This design is further validated via magnetic measurements, which generally align with our micromagnetic simulations. These results establish a critical foundation for the development of scalable silicon quantum computing with atomic qubits."

The arXiv listing abstract is the same. The Crossref (journal) abstract is reworded ("generally consistent with") with the same content.

## 3. Figures, tables, equations

- Eq. (1), p.3: ESR frequency f = γe B0 + Σ (−1)^mi Ai/2.
- Eq. (2), p.3: crosstalk error = fRabi²/(fRabi² + Δfd²).
- Eq. (3), p.4: N = ΔA/(n Δfd); ΔA = 300 MHz, n = 3, Δfd = 10 MHz, N = 10, 30 qubits (p.4).
- Table 1, p.3: literature HF energies for 2P, 3P, 4P, 5P clusters.
- Fig. 1, p.5: schematic of the stack (Si, STM-patterned clusters, epitaxial Si, Al2O3, antenna, Al2O3, micromagnets) and ten-cluster units.
- Fig. 2, p.6: (a) geometry; (b) simulated By; (c) ∇xBy with 0.45 mT/nm contour. Read from (c): contour spans x ≈ −0.11 to +0.12 µm (±0.02).
- Fig. 3, p.7: effective lateral range vs L, W, T, G. Read values (±0.005 µm): (a) 0.326 at L = 0.3 µm, 0.426 at L ≈ 1.2 µm; (b) 0.379 at W = 0.4, ≈0.424 at W = 0.8, 0.440 at W = 2.0; (c) 0.11 at T = 0.04, ≈0.43 at T = 0.1, 0.59 at T = 0.28; (d) 0.228 at G = 0.05, maximum ≈0.436 at G ≈ 0.32, ≈0.435 at G = 0.3, 0.389 at G = 0.5. Defaults L 1.2, W 0.8, T 0.1, G 0.3 µm.
- Text for Fig. 3, p.7: maximum "at G = 0.2 µm [31]"; optimized geometry (= defaults) gives "approximately 222 nm".
- Conclusion, p.10: "231 nm".
- Fig. 4, p.9: (a) SEM; L = 1.216(1), W = 0.811(13), G = 0.280(7) µm, thickness 100 nm. (b)–(d) simulated and SNVM-measured Bx, By, Bz. Colour-bar end values read from the 300 dpi render (±0.05 mT experiment, ±1 mT simulation): Bx sim −19 to +19, exp −0.63 to +0.46; By sim −22 to +27, exp −0.51 to +1.2; Bz sim −49 to +49, exp −1.0 to +1.4 mT. Simulated Bz is positive at the outer end y ≈ +1.4 µm and negative at y ≈ −1.4 µm; measured Bz has the opposite signs.

## 4. Methods

- Simulation (p.6–7): magnetostatics with Magpylib; two cuboids separated by gap G; sampling plane 40 nm below the magnets (20 nm epitaxial Si + 20 nm dielectric); B0 along −y; Co magnetization 1.4 MA/m; metric = x-extent of the region with ∇xBy ≥ 0.45 mT/nm.
- Fabrication (p.8): e-beam lithography (15 kV, 14 µC/cm²), PMMA-A2 or ZEP bottom / PMMA-A5 top, MIBK:IPA 1:3 60 s, ~100 nm Co e-beam evaporated at 0.3 nm/s on Si, lift-off.
- Magnetization (p.8): PPMS DynaCool, field along y, 10 mT/s, 8 T for 5 min at room temperature.
- Measurement (p.8–9): commercial scanning NV microscope (CIQTEK), ODMR; NV ~350 nm above the Co; "detection range typically <10 mT"; BNV converted to Bx, By, Bz with the method of ref. [40]; bilinear interpolation.
- Samples: one SEM image and one set of field maps; the number of devices is not stated.

Unstated: value of B0 (simulation and measurement); NV axis orientation; NV bias field; remanent or in-field state at measurement; how the 350 nm height was determined; pixel size and acquisition settings; simulation grid; what plane and dimensions were used for the Fig. 4 simulation; uncertainty of any field value; how dimensional uncertainties were obtained.

## 5. Supplementary material

Not supplied. The arXiv source holds only the LaTeX file and four figure files; no ancillary files. The text refers to "Supplementary information" for the negligible y-gradient (p.7) and for fields at other heights (p.8). The publisher page did not return article content.

## 6. Data and code availability

"The datasets generated and/or analyzed during the current study are available from the corresponding author upon reasonable request." No code statement.

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| Micromagnets give a broader addressable frequency range than HF variation alone | abstract | 2 |
| Optimized geometry gives ~222 nm range with ≥0.45 mT/nm | p.7 | 2 |
| Integration of over 120 independently addressable atomic qubits | abstract, p.8, p.10 | 2 |
| Multiplexing with a single antenna | abstract, p.8 | 2 |
| Measurements generally agree with simulations | abstract, p.9 | 2 |
| Design further validated by measurements | abstract, p.10 | 2 |

## 8. Open questions

- Q-1: Do the Fig. 3 ranges (~0.43 µm at defaults) agree with the text's 222 nm and the conclusion's 231 nm? (p.7, p.10)
- Q-2: Which is the optimum gap, 0.2 µm (text) or ~0.32 µm (Fig. 3d)? (p.7)
- Q-3: How do measured fields of ~1 mT agree with simulated fields of tens of mT? (p.9)
- Q-4: Why is measured Bz opposite in sign to simulated Bz? (p.9)
- Q-5: How large is the NMR frequency separation the gradient gives the nuclear data qubits? (p.5–8)
- Q-6: Do clusters in the same column (same x) receive different micromagnet fields? (p.6)
- Q-7: Does N = ΔA/(nΔf) count all ESR lines of a 3P cluster? (p.4)
- Q-8: Does a source for dynamical decoupling [27] concern decoupling? (p.6)
- Q-9: Is 654 MHz a median? (p.6)
- Q-10: What is the supplementary information and where is it? (p.7–8)
