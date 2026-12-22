# Phase 0: extraction

## 1. Bibliographic header

- Title: Millisecond phonon lifetimes in piezoelectric nanomechanical resonators
- Authors (as printed): Oliver A. Hitchcock, Matthew P. Maksymowych, Kaveh Pezeshki, Takuma Makihara, Erik Szakiel, Chou-Wei Kiang, Daniel Rugar, Amir H. Safavi-Naeini
- Server: arXiv, cond-mat.mes-hall, arXiv:2610.10700v1, submitted 7 Oct 2026 (title page dated October 9, 2026). 17 pages. Publicly available.
- Landing page https://arxiv.org/abs/2610.10700v1: no correction, concern or withdrawal notice; no ancillary files; no journal reference.
- A search run for prior work listed a journal version in Nature Nanotechnology (doi:10.1038/s41565-026-02289-9; record confirmed with Crossref, page not opened). This review is of arXiv v1 only.

## 2. Abstract (verbatim; identical in substance to the listing)

"Piezoelectric nanomechanical resonators operating at gigahertz frequencies are a promising platform for quantum information processing and precision sensing, but phonon lifetimes have been limited to the microsecond range, widely attributed to the higher intrinsic loss of piezoelectric materials. Here we show that this limitation is not fundamental. Using a fabrication process informed by recent studies of defect-mediated loss in lithium niobate, we combine chemical restoration of ion-milled surfaces with a shadow-mask metallization process to produce lithium niobate phononic crystal resonators with inferred internal phonon lifetimes of up to 21 ms at 3.6 GHz, corresponding to quality factors exceeding 4 × 10^8 (f·Qi > 10^18) at millikelvin temperatures. By systematically varying the electrode-to-resonator spacing, we demonstrate that the measured lifetime is set by external coupling between the device and the measurement circuit rather than material loss. This establishes that lithium niobate, once fabrication-induced surface damage is removed, achieves an intrinsic quality comparable to the best mechanical materials while remaining an intrinsically piezoelectric platform with strong electromechanical coupling."

## 3. Figures, tables, equations

- Fig. 1 (p. 2): a, reflectometry schematic. b, ringdowns n(t)/n0 for 360, 2800, 4760 nm devices; T1 = 5.0(1) µs, 674(4) µs, 4.9(1) ms (95 % CI); n0 = 2×10^5, 5.3×10^2, 6.1×10^3. c, T1 vs Te, all main-text resonators; green circles = single-phonon drive. Read from a 300 dpi crop (reading uncertainty about ±10 % on each log coordinate):
  - 360 nm: one point (13, 5) µs.
  - 4760 nm (red), six points (Te, T1) in ms: (6.4, 4.9), (6.2, 3.4), (6.3, 3.1), (6.4, 2.8), (5.2, 2.5), (6.0, 1.8).
  - Green: two points only, about (690, 580) µs and (6.3, 4.0) ms.
- Fig. 2 (p. 3): process flow and colorized SEM.
- Fig. 3 (p. 4): Qi vs k2eff for this work (bar from 5.2×10^-4 to 3.5×10^-3 at Qi ≈ 2.4×10^8) and literature.
- Eq. 1 (p. 5): M = k2eff Qi/(1 − k2eff).
- Fig. 4 (p. 8): cryogenic wiring; 46 dB cold input attenuation; TWPA, HEMT, LNA.
- Eq. B1, Fig. 5 (p. 9): S11 model; 3.35 GHz, 2800 nm device, about 100 phonons; κtot/2π ≈ 60 kHz against κ/2π ≈ 236 Hz; Langevin simulation with white frequency noise.
- Eqs. C1, C2 (p. 10): phonon-number calibration from Pin, κe and SOFF/SON.
- Table II (p. 10): for 360 / 2800 / 4760 nm: defect cell 700×1100 / 600×1000 / 550×950 nm; f = 4.20 / 3.35 / 3.60 GHz; simulated κe/2π = 10.8 kHz / 330 Hz / 110 Hz; measured κe/2π = 11.97(8) kHz / 230(10) Hz / 25(2) Hz; κtot/2π = 147(1) / 60(3) / 34(3) kHz; T1 = 5.0(1) µs / 674(4) µs / 4.9(1) ms; κ/2π = 31.8(6) kHz / 236(1) Hz / 32.5(7) Hz; κi/2π = 19.9(6) kHz / <16 Hz / 7(2) Hz; T1,in = 8.0(3) µs / >10 ms / 21(6) ms; Qi = 211(7)×10^3 / >2.1×10^8 / 5(1)×10^8.
- Table III (p. 11): literature compilation. This work: T1,in = 11 ms, Qi = 2.43×10^8 (single phonon), k2eff 0.52–3.5×10^-3, M = 1.3–8.6×10^5. Next largest M: 3.69×10^3 (ref. 5). Largest other T1,in among piezoelectric entries: 1.02 ms (ref. 24, quartz, 97.2 MHz). Ref. 2: 21 ms, Qi = 6.49×10^8. Ref. 1 is not in the table.
- Fig. 6 (p. 11): M and T1,in against year; caption states "more than 50x" in M and "nearly 100x" in lifetime.
- Fig. 7, Eqs. E1–E4 (pp. 12–13): BVD model; simulated pole 3.588 GHz, zero 3.5943 GHz; k2eff = 3.5×10^-3; measured-κe estimate with C0 = 11.8 aF gives 5.2×10^-4.
- Figs. 8, 9 (pp. 14): bonding fixture; SEM of 360 nm gap.
- Fig. 10, Eqs. G1, G2 (pp. 15–16): distortion over a 2.5 × 4 mm region, 81 markers, bound ≤ 500 nm.
- Table IV, Fig. 11 (pp. 16–17): eight process variants; T1/Te = 0.50(16) (n=6), 0.86(15) (16), 0.37 (1), 0.36(17) (6), 0.09(6) (6), 0.11(7) (13), 0.13(14) (3), 0.42(16) (3). Variants 1–5 are LNOI, 6–8 LNOS; 7–8 lift-off.

## 4. Methods

- Stack: 150 nm X-cut MgO-doped LN / 3 µm oxide / 700 µm Si (NanoLN) (p. 2). Legacy variants on LNOS (p. 16).
- Process (pp. 3, 13–14): SC1 thinning, e-beam lithography, Ar ion mill, dicing, HF release, SC1 clean, shadow-mask alignment (Finetech Lambda, ≈1 µm), 50 nm Al e-beam evaporation.
- Measurement (pp. 8–10): 10 mK, one-port reflection; VNA (1 Hz bandwidth) for κe and κtot; OPX ringdown; N = 10^5, 10^5, 10^4 averages.
- Sample lists: abstract: "lithium niobate phononic crystal resonators"; main text: three electrode spacings (360, 2800, 4760 nm); Table IV: 6, 16 and 1 resonators for variants 1–3 and 6, 6, 13, 3, 3 for variants 4–8; conclusion: no list. Fig. 1b and Table II show one device per spacing; Figs. 1c and 11 show all.
- Left unstated: SC1 concentration, temperature, duration and thickness removed; ion-mill conditions; number of chips and cooldowns; device selection and yield of measured resonators; fit window and weighting of ringdowns; calibration of input power at the device; what the parentheses on κe mean; number of VNA sweeps; drive power for each VNA fit; phonon numbers for most ringdowns; single-phonon ringdown data.

## 5. Supplementary material

The appendices are part of the PDF; no separate supplement is referred to. The CAD repository (https://github.com/stanfordLINQS/nitride_shadowmask_metallization, p. 13) was not opened.

## 6. Data and code availability

No data or analysis-code availability statement; only CAD models of the fixtures are offered in a repository.

## 7. Headline claims

1. The microsecond limitation of piezoelectric nanoresonators is not fundamental (abstract). Tier 3.
2. Inferred T1,in up to 21 ms at 3.6 GHz (abstract; Table II). Tier 3.
3. Qi > 4×10^8, f·Qi > 10^18 (abstract; p. 3). Tier 3.
4. T1,in exceeds 10 ms (p. 3). Tier 3.
5. Lifetime rises from 5 µs to 4.9 ms with electrode spacing (p. 2). Tier 2.
6. Measured lifetime is set by external coupling, not material loss (abstract). Tier 2.
7. Intrinsic quality comparable to the best mechanical materials (abstract). Tier 3.
8. Intrinsically piezoelectric with strong electromechanical coupling (abstract). Tier 2.
9. The historical coupling–coherence trade-off was not fundamental (conclusions). Tier 3.
10. Poor coherence of earlier LN resonators came from fabrication damage (p. 2). Tier 3.

## 8. Open questions

- Q-1 (p. 3): How much of the loss of the 4760 nm devices is external, given T1/Te = 0.50 on average?
- Q-2 (p. 3, 10): At what confidence level are ">10 ms" and "Qi > 4×10^8" bounds?
- Q-3 (p. 9): Does the Lorentzian κe extraction hold for slow (telegraph-like) frequency noise, and at κe/κtot ≈ 7×10^-4?
- Q-4 (p. 11): Why is MacCabe et al. (ref. 1) absent from Table III and Figs. 3 and 6?
- Q-5 (p. 4, 11): Do "more than three orders of magnitude", "more than 50x" and "nearly 100x" follow from Table III?
- Q-6 (p. 2): Is 11.97 kHz / 25 Hz "more than three orders of magnitude"?
- Q-7 (p. 3): Where are the single-phonon ringdowns?
- Q-8 (p. 16): Is the effect of shadow-masking separated from the change of substrate (LNOS to LNOI)?
- Q-9 (p. 1): Is the ∼10 nm amorphous-layer thickness in refs. 9–11, and does SC1 remove it?
- Q-10 (p. 5): Where are dephasing and coherence times discussed for the quantum-memory claim?
- Q-11 (pp. 3, 15): Distortion was mapped over 2.5 × 4 mm; does the statement about 6.5 × 4.5 mm follow?

No text addressed to a reviewer or AI system was found.
