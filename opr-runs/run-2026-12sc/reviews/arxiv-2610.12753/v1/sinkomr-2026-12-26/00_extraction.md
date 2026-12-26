# Extraction

## 1. Bibliographic header
- Title: Nonlocal Josephson coupling and current redistribution in a large-area graphene multiterminal Josephson junction
- Authors as printed: Luojia Zhang, Kushagra Aggarwal, Jay D. Sau, Ethan G. Arnault, Kenji Watanabe, Takashi Taniguchi, Valla Fatemi
- Server: arXiv:2610.12753v1 [cond-mat.mes-hall], submitted 8 Oct 2026 (PDF dated October 12, 2026). Publicly available, CC BY 4.0.
- Landing page https://arxiv.org/abs/2610.12753v1: no withdrawal, comment, ancillary files or journal reference seen.

## 2. Abstract (verbatim, from the listing; same text as the PDF)
"Multiterminal Josephson junctions (MTJJs) extend conventional two-terminal Josephson physics to devices defined by multiple superconducting phases, where rich phenomena have been predicted. However, in conventional MTJJs, superconducting transport is often dominated by local coupling between neighboring leads, obscuring physics that goes beyond simple connectivity. Here, we realize a multiterminal Josephson network in a graphene Hall bar geometry with micron-scale dimensions, enabling substantial nonlocal coupling between distant terminals. Our key observation is a pronounced negative differential longitudinal resistance (NDLR) in the four-probe response near switching currents, while no such feature appears in two-terminal measurements. We reproduce the NDLR response with a network containing the interplay between two distinct forms of nonlocality: nonlocal Josephson coupling, which determines the switching sequence of the superconducting network, and nonlocal normal-state conductance, which redistributes current after different regions switch. Our results highlight the potential of the emergent NDLR for characterizing superconductor–semiconductor hybrid systems and for nonlinear circuits. Further, this Josephson Hall bar geometry provides a platform for exploring the interplay between mesoscopic superconductivity and many-body ground states in graphene-based heterostructures."

## 3. Figures and equations
Line plots in Figs 1, 3c and 4e are vector graphics, so their values were read from the plot paths (calibrated on the tick marks; uncertainty about 0.005 µA and 0.5 µV). Maps in Figs 2 and 4 are embedded raster images (about 385 x 305 px), read pixel by pixel against their colour bars (about one pixel: 0.007 µA in Fig. 2c,e; 0.006 mT in Fig. 4).

- Fig. 1 (p. 2): (a) stack schematic, Al contacts, Si back gate; (b) optical image (5 µm bar); (c) dV14/dI14, dV23/dI14 vs I14; (d) V14, V23×3; (e) dV12, dV34; (f) V34, V12. Gate density for Fig. 1 is not stated.
  - First switching: V14, V23 and V34 all leave zero at I14 ≈ 0.53–0.54 µA; V12 at ≈ 0.58–0.60 µA.
  - At 0.55 µA: V14 18.1, V23 15.0, V34 3.1, V12 0.1 µV. At 0.59 µA: 22.9, 15.0, 7.3, 0.5 µV. V12+V23+V34 = V14 within 1 µV.
  - dV23/dI14: negative from ≈ 0.575 to ≈ 0.70 µA (below −0.01 kΩ from 0.589), minimum −0.177 kΩ at 0.616 µA. Peaks: dV14 0.610, dV12 0.613 µA.
  - High bias (1.3 µA): dV14 0.059, dV23 0.008, dV12 0.023, dV34 0.026 kΩ.
- Fig. 2 (p. 3): (c,d) dV23, dV14 vs I14 and n (−0.5 to 1.75 ×10¹² cm⁻²); (e,f) vs T at n = 1×10¹². (f) carries "long ballistic" and "short ballistic" curves; the short curve reaches zero at T ≈ 0.60 K. dV23 minimum in (e) by colour: −0.16 (0.02 K), −0.05 (0.4 K), −0.02 (0.5 K), −0.003 kΩ (0.6 K). Positive-bias outer dV14 peak in (f): 0.57 (0.2 K), 0.47 (0.4 K), 0.38 (0.5 K), 0.30 µA (0.6 K).
- Fig. 3 (p. 4): (a) conductance network, legend G = 0.74 mS (thin), 8 mS (thick); (b) four-node RSJ network; (c) simulation (solid) and experiment (dashed); (d) circuits by regime. Critical currents (caption): Ic12 = Ic34 = 250, Ic23 = 12, Ic13 = Ic24 = 190, Ic14 = 178 nA. Simulated dV14 at 1.15 µA ≈ 0.080 kΩ (experiment 0.057).
  - Line widths in (a) read as conductances (mS): G14 8.0; G12, G34, G16, G45 ≈ 4.0; G13, G15, G24, G46 ≈ 2.3; G26, G35 ≈ 2.8; G25, G36 ≈ 1.5; G23, G56 ≈ 0.8 (about ±5 %).
- Eq. (1) (p. 3): RSJ link current Iij = Ic,ij sin(ϕi−ϕj) + (Φ0/2πRij)(ϕ̇i−ϕ̇j).
- Fig. 4 (p. 6): (a–c) dV14, dV12, dV23 vs B and I14; arrows in (c) at about ±0.37 and ±0.7 mT; (d) sketch of modes; (e) Ic,14(B)/Ic(0) with fit, w1 = 0.2, w2 = 0.8. In (e) data are ≈ 0 for |B| > 0.34 mT.

## 4. Methods
- Samples: main text data are for one six-terminal monolayer graphene Hall bar, hBN-encapsulated, edge contacts (Al in Fig. 1a), 3 µm wide, 6 µm source–drain (p. 2).
- "six different devices, including examples with monolayer and bilayer graphene ... niobium and aluminum" contacts (pp. 3–4), data in SI. Two control devices (segmented channel; source/drain 4 µm from interior), SI (p. 4). Conclusion names one "large graphene Hall bar".
- Measurement: dilution refrigerator, 10 mK mixing chamber, current bias, ac and dc (p. 2).
- Model: RSJ, no capacitance, mirror reduction of 6 to 4 nodes, Ic "chosen to best reproduce the experimental data (see SI)" (pp. 3–4).
- Not stated in the main text: lock-in amplitude and frequency; sweep direction; filtering; density of Fig. 1 and Fig. 4; how n is calibrated; field offset; Ic extraction rule for Fig. 4e; functional forms of both curves in Fig. 2f and of the Gaussian in Fig. 4e; fit criterion.

## 5. Supplementary material
None supplied and none on arXiv. The text refers to the SI for fabrication, six devices, conductance-matrix extraction, choice of Ic, two control devices.

## 6. Data and code availability
No statement.

## 7. Headline claims
A-03 (NDLR observed, tier 2); A-04 (absent in two-terminal, tier 1); C-04 (nonlocal coupling between all pairs, tier 2); C-05 (network reproduces NDLR, tier 2); C-06 (nonlocal Josephson coupling sets switching sequence, tier 2); C-08 (nonlocal normal conductance redistributes current, tier 2); D-03 (NDLR follows source-side switching, tier 2); D-09 (multiple interference modes, tier 2); E-05 (Hall bar is a coupled multiterminal Josephson network, tier 1).

## 8. Open questions
- Q-1 (p. 2, Fig. 1f): does V34 stay zero above the first switching current, as p. 4–5 say?
- Q-2 (p. 4): does NDLR need non-neighbour Josephson couplings?
- Q-3 (p. 3): does the Fig. 3a matrix reproduce the measured high-bias resistances?
- Q-4 (p. 3, Fig. 2f): which formula and Tc give a short-ballistic curve ending at 0.6 K?
- Q-5 (p. 5, Fig. 4e): is w1 constrained by the data?
- Q-6 (p. 5): "∼8 µV at ∼0.5 µA", yet the device is superconducting at 0.5 µA?
- Q-7 (p. 2): in which direction was current swept, and is there a reverse sweep?
- Q-8 (pp. 3–4): where are the six-device and control data?
