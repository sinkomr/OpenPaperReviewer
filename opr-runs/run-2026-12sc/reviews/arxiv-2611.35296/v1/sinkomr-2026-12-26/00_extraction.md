# Phase 0: extraction

## 1. Bibliographic header

- Title: CCAT: LED mapping of the 850 GHz instrument module for Prime-Cam on FYST.
- Authors as printed: James R. Burgoyne, Jonah J. Lee, Jordan D. Wheeler, Jason E. Austermann, James A. Beall, Scott C. Chapman, Anthony I. Huber, Johannes Hubmayr, Matthew Koc, Joel Ullom, Anna K. Vaskuri, Michael R. Vissers, Ruixan (Matt) Xie, and the CCAT collaboration.
- Identifier: arXiv:2611.35296v1 [astro-ph.IM], submitted 25 Nov 2026; 15 pages. Publicly available.
- Listing's journal reference: Proc. SPIE 14156, 141561G (2026), doi:10.1117/12.3104056. The published version was not opened; the arXiv v1 is what is reviewed. Crossref record dates it August 2026.
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2611.35296v1) or in the Crossref record (no update-to or updated-by).
- Ancillary files: none listed.

## 2. Abstract (verbatim)

"The 850 GHz instrument module for Prime-Cam on the Fred Young Submillimeter Telescope (FYST) utilizes large-format arrays of superconducting microwave kinetic inductance detectors (MKIDs) to enable high-density submillimeter surveys. However, fabrication-induced variations introduce resonant frequency scatter and spectral collisions, degrading readout fidelity and detector yield. This work presents the design, implementation, and characterization of a cryogenic, Charlieplexed LED mapping system developed as a fully engineered subsystem to systematically associate measured resonator frequencies with their physical positions on the array. Tested at 100 mK, the automated mapping methodology demonstrates high robustness, achieving a 99.7% tracking yield by successfully mapping 11,576 out of 11,608 designed resonators across 11 active networks. The array exhibited a mean fractional frequency scatter of 3.43 ± 0.92%, revealing macroscopic geometric gradients and fabrication artifacts across the focal plane. The mapping algorithm successfully resolved resonator-pixel coordinates, even under conditions of spectral overlap or localized LED failure, by leveraging optical spillover from adjacent pixels. Spatial variations in the coupling quality factor (Qc) were also characterized, tracking an alternating-row pattern introduced by feedline routing asymmetries. These high-fidelity spatial-frequency maps provide the critical empirical baseline required for a post-fabrication lithographic capacitor trimming pipeline to eliminate frequency collisions and maximize final detector yield."

The listing abstract matches.

## 3. Figures, tables, equations

- Fig. 1 (p. 4): photographs of the detectors; pitch 1.4 mm.
- Fig. 2 (p. 5): KiCad schematic of one 529-LED network. Read at 600 dpi: left block 23 columns with 12 rows, right block 23 columns with 11 rows; D529 is the last LED.
- Fig. 3 (p. 5): four PCB layers. Fig. 4 (p. 6): one LED PCB with three LEDs lit. Fig. 5 (p. 8): optical stack and cryostat.
- Fig. 6 (p. 9): part of the network 1 sweep, 0.214-0.227 GHz, with numbered minima.
- Fig. 7 (p. 10): mapping interface, network 1. Read at 600 dpi: panel title "1034/1051 Resonators assigned"; one resonator at 632.316 MHz with LED off and at about 632.311 MHz with LED on, width about 0.012 MHz (reading ±0.004 MHz). Designed-versus-measured panel, approximate points (designed, as made) in GHz: (0.23, 0.215), (0.30, 0.278), (0.50, 0.468), (0.70, 0.625), (0.90, 0.752); reading uncertainty about ±0.005 GHz.
- Table 1 (p. 11): per-network designed, measured, scatter (%) and dark collisions (%) for networks 1-8 and 10-12. All: 11608, 11576, 3.4, 11.1. Scatter: 2.9, 3.0, 3.4, 3.1, 3.0, 6.2, 3.1, 3.1, 3.0, 3.0, 4.0. Collisions: 15.2, 8.6, 11.4, 8.3, 15.9, 10.5, 10.7, 11.2, 11.2, 8.3, 12.0.
- Fig. 8 (p. 12): map of (measured − designed)/designed over the array, title "each pixel type median subtracted", colour scale +0.04 to −0.06. Negative values are largest toward the wafer centre in all three rhombi (read by eye at 300 dpi); banded and diagonal stripes; a few unmapped pixels (black). No network-sized blank region.
- Fig. 9 (p. 13): estimated loaded collided fraction against Qi for 2.5, 5 and 7.5 linewidths. Grey band Qi ≈ 4600-7800 (±100); 5-linewidth curve from about 0.76 to 0.54 across the band (±0.02); about 0.31 at Qi = 29000.
- Equations: f_n = f_0 x^n with x "( 1.001)" (p. 3).

## 4. Methods

- Device (pp. 3-4): TiN MKIDs from NIST, feedhorn coupled. Per array 6,348 pixels (12,696 detectors), 12 networks, 1,058 detectors (529 pixels) per network, "2 readout octaves between 0.2 GHz and 1.2 GHz"; three arrays, 38,088 detectors.
- Sample list: "a single detector array (one of three in the focal plane), comprising 12 parallel networks with 1,058 dual-polarization ... detectors per line" (p. 7). Results (p. 10): "11,608 designed resonators across the 11 active networks" (network 9 excluded); 10 networks designed for 1056 and 2 for 1052. Abstract and conclusion: 11 active networks.
- LED mapper (pp. 4-7): three PCBs, four networks each, 24-wire charlieplex, 0201 red (630 nm) LEDs, 10 kΩ series resistors, Arduino Mega. Aluminium collimator, 1 mm holes, 1/4 inch: "MIC6 aluminum" (p. 7, Sec. 3.4) and "black-anodized 7075 aluminum" (p. 7, Sec. 4.1).
- Readout (p. 7): about 100 mK; ZCU111-based VNA; power below bifurcation.
- Sweeps (p. 8): baseline with LEDs off, then one sweep per LED.
- Resonator finding (pp. 8-9): high-pass, threshold, local minima, minimum spacing, manual curation.
- Mapping (pp. 9-10): per-LED index shift and minimum magnitude; automated assignment, conflict checks, manual inspection; design-frequency proximity used for multi-resonator pixels and ambiguous clusters; pathological resonators removed ("mean of 3").
- Unstated: threshold and spacing values; frequency step and sweep time; fraction assigned automatically versus by hand; number of dead LEDs; number of resolved overlaps; any independent check of assignment correctness; how "Scatter" is computed; how Fig. 9 is computed (Qc values); witness pixel details; LED current or power.

## 5. Supplementary material

None supplied; none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Design, implementation and test of the charlieplexed LED mapper (Abstract; Conclusion). Tier 2.
2. 99.7% yield, 11,576 of 11,608 (Abstract; Sec. 5.1). Tier 2.
3. The mapping is automated and robust (Abstract). Tier 2.
4. Mean fractional frequency scatter 3.43 ± 0.92% (Abstract; Sec. 5.2). Tier 2.
5. Resolves coordinates despite overlap or LED failure (Abstract; Conclusion). Tier 2.
6. Qc alternating-row pattern from feedline routing (Abstract; Sec. 5.4). Tier 2.
7. Maps are the baseline for trimming to eliminate collisions and maximize yield (Abstract; Conclusion). Tier 2.

## 8. Open questions

- Q-1 (p. 10): what statistic is "Scatter", and why are the network 1 offsets in Fig. 7 several times larger than 2.9%?
- Q-2 (p. 10): does the ± 0.92% describe resonators or networks?
- Q-3 (p. 10): Table 1 gives a mean of 1052.4 measured resonators per network; the text says 1052.6.
- Q-4 (pp. 1, 2, 10): how much of the assignment was automatic?
- Q-5 (p. 9): how many assignments were checked independently of the design frequencies?
- Q-6 (p. 12): where are the Qc data?
- Q-7 (p. 2): where are the signal model, confidence framework, uniformity measurements and Sections 6 and 7 that the introduction announces?
- Q-8 (p. 11): is a collision counted one-sided (lower frequency only, text) or two-sided (Table 1 caption)?
- Q-9 (p. 6): do "23x10 and one 23x11" sections match 529 LEDs and Fig. 2?
- Q-10 (p. 3): is 0.2-1.2 GHz two octaves?
- Q-11 (p. 7): which aluminium alloy is the collimator?
- Q-12 (p. 6): "(Xinglight, 2026)" has no entry in the reference list.
- Q-13 (p. 3): 1,058 detectors per network but 1052 or 1056 designed resonators: what are the others?
- Q-14 (p. 11): no uncertainty or witness-pixel method for the 60% loaded estimate.

No text addressed to a reviewer or an AI system was found.
