# Phase 0: Extraction

## 1. Bibliographic header

- Title: Release-free phononic crystal with strong microwave coupling
- Authors (as printed): Joey Frey, Paul Burger, Trond Hjerpekjøn Haug, Johan Kolvik, Raphaël Van Laer
- Server: arXiv (quant-ph), arXiv:2607.29666v1, submitted 31 Jul 2026 (PDF dated August 3, 2026). Publicly available.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2607.29666v1) shows no withdrawal or correction and lists no ancillary files. 19 pages, 16 figures, 2 tables.

## 2. Abstract (verbatim)

"Phonons hold promise for storing and transferring quantum information, including in mechanically-mediated quantum interconnects between superconducting qubits and light. Phononic crystal cavities confine gigahertz sound to micron-scale volumes well matched to near-infrared light. So far, these devices have typically been suspended to suppress phononic radiation loss into the substrate, but suspension limits thermal anchoring leading to excess noise. Release-free phononic crystals have emerged as a way to address this challenge – but had yet to be shown compatible with strong electromechanical interactions. Here, we demonstrate a release-free phononic crystal cavity strongly coupled to a high-impedance microwave resonator, with an electromechanical coupling rate gem/(2π) ≈ 30 MHz that exceeds both the mechanical and microwave loss rates, leading to a cooperativity up to C ≈ 180 on resonance. In addition, our lithium niobate phononic crystals reach quality factors above 10^4 at millikelvin temperature on both silicon and sapphire substrates. Our results establish release-free phononic crystals as compact, scalable interfaces between microwaves and gigahertz sound for emerging sensing, communication, and computing systems."

The listing abstract matches.

## 3. Figures, tables and equations

- Fig. 1 (p. 2): design, band diagram, FEM mode, SEM images.
- Fig. 2 (p. 3): standalone EMC (feedline) and EMC with NbTiN resonator.
- Fig. 3 (p. 4): room-temperature |S11| (b LNOS, c LiSa; dips −0.075 and −0.10 dB) and geometry sweeps (d, e) of fm, γc/2π, internal Q. The internal-Q colour scales end near 540.
- Fig. 4 (p. 5): 10 mK |S11| (b, c) and Qi against phonon number (d, e). LNOS Qi ≈ (7.0–10.3) × 10^3, LiSa (8.5–10.0) × 10^3, reading uncertainty ±0.1 × 10^3. LNOS inset dip ≈ −6.1 ± 0.2 dB; LiSa inset ≈ −25.5 ± 1 dB.
- Fig. 5 (p. 6): |S21| against coil current; avoided crossing. Dashed lines: bare microwave (red) and mechanical (green, 5.199 GHz).
- Fig. 6, 7 (pp. 9, 10): process flows. Fig. 8 (p. 11): coupon offsets. Fig. 9 (p. 12): simulated modes.
- Fig. 10, 11 (pp. 12–13): circuit model; SONNET simulation; Fig. 11d simulated loaded Q.
- Fig. 12 (p. 14): measured and model |S21|. Table I (p. 14): fµ 5.27 GHz, fm 5.20 GHz, Qµ,i 1.2e3, Qm 1.2e3, Qµ,c 1.4e4, Zµ 2.5 kΩ, Zµ,tot 2.2 kΩ, Cµ 10.1 fF, Cµ,tot 13.4 fF, Lk 64.0 nH, Lg 0.2 nH, σg "1.9 sq", CIDT 3.3 fF, gem/2π 30 MHz, C 180.
- Fig. 13 (p. 15): telegraph noise at nph < 1. Table II (p. 16): literature comparison.
- Fig. 14 (p. 16): LiSa temperature sweep 4–100 K. Fig. 15 (p. 17): cryostat wiring. Fig. 16 (p. 18): electrode periods, fracture, k-space.
- Unnumbered equations: S11 fit (p. 3); S21 fit (p. 6, again in App. F); gem(CIDT) and gem² = γc/(4 Z0 Cµ,tot) (p. 13).

## 4. Methods

- Samples: 150-nm X-cut LN EMCs micro-transfer printed on Si (LNOS) or C-plane sapphire (LiSa); Al IDT by three-angle evaporation; coupled device with 14-nm NbTiN resonator on Si. Design: 1 defect, 6 transition, 7 mirror cells.
- Sample lists: abstract "on both silicon and sapphire substrates"; Sec. III "two architectures"; Sec. IV geometry sweeps on both (number of devices not stated); Sec. V "a select number of devices", one LNOS and one LiSa shown; Sec. VI one coupled device; App. F reference EMCs on the same chip; App. H one further LiSa EMC; conclusion "a wide sweep of defect geometries".
- Instruments: R&S ZNB20 VNA; dilution refrigerator at 10 mK; 66 dB input attenuators, about 74 dB to device, ±1–2 dB; HEMT; coil, 0–200 mA ≈ 0–16 mT.
- Processing: background subtraction and electrical-delay removal; complex fit of S11; circle fit; MCMC fit of S21 with quadratic tuning of the resonator.
- Not stated: unit-cell dimensions (a, w, hx, hy), Al thickness, number of devices measured, fit uncertainties, how room-temperature calibration was done, the loss value put into the simulations, the reference-device data, the bare-resonator Q data.

## 5. Supplementary material

None supplied or referred to (appendices are part of the PDF). App. J points to the supplement of Ref. [17].

## 6. Data and code availability

"The datasets generated and analyzed for the current study are available from the corresponding author on reasonable request." Code not mentioned.

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| Release-free phononic crystal strongly coupled to a high-impedance resonator | Abstract, VII | 2 |
| gem/2π ≈ 30 MHz | Abstract, VI | 2 |
| gem exceeds both loss rates | Abstract, VI | 2 |
| C ≈ 180 | Abstract, VI | 2 |
| Q above 10^4 at mK on Si and sapphire | Abstract, V | 2 |
| First to show strong coupling in a release-free crystal | Abstract, VI | 2 |
| Compact, scalable interfaces | Abstract, I | 2 |

## 8. Open questions

- Q-1 (p. 6): Do the printed S21 equations give a 60 MHz splitting for gem/2π = 30 MHz?
- Q-2 (p. 2, p. 13): Which capacitance, 10.1 or 13.4 fF, gives the quoted 63 and 33 MHz?
- Q-3 (p. 6): Are the "simulated" dashed lines of Fig. 5 simulated or fitted, given a simulated fµ of 5.44 GHz (p. 13)?
- Q-4 (p. 6): Why is Qm 1200 in the coupled device when standalone EMCs reach 10^4?
- Q-5 (p. 5): What gives the cryogenic material limits 5e4 and 2e5 said to be in App. G?
- Q-6 (pp. 5, 7): What excludes aluminium loss as the limit of Qi ≈ 10^4?
- Q-7 (p. 5): Do γc = 117 kHz and Qi ≈ 10^4 reproduce the LNOS dip in Fig. 4b?
- Q-8 (p. 4): Where are the data for the maximum room-temperature Qi of 810 (690)?
- Q-9 (p. 16): Do the "This work" rows of Table II each describe one device?
- Q-10 (p. 14): Is σg "1.9 sq" consistent with 64 nH?
- Q-11 (p. 6): Where are the data for the bare-resonator Qi of 75 000?
