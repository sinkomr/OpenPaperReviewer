# 00 Extraction

## 1. Bibliographic header

- **Title:** A waveguide spectrometer for high-resolution millimeter-wave imaging
- **Authors as printed:** Annie Tan, Patrick Ashworth, Peter S. Barry, Chris S. Benson, Karia Dibert, Harry Gordon-Moys, Peter Hunyor, Kirit S. Karkare, Izaak Morris
- **Venue:** arXiv preprint (astro-ph.IM). Listing comment: "10 pages, 8 figures, to be published to Proceedings of SPIE Astronomical Telescopes and Instrumentation 2026 … Paper number 14156-96".
- **Identifier:** arXiv:2608.05129; version reviewed: v1 (submitted 5 Aug 2026). Publicly available.
- **Notices:** none found on the arXiv abstract page (https://arxiv.org/abs/2608.05129v1), opened 2026-12-26. No ancillary files listed.

## 2. Abstract (from the PDF)

"We present the design and development of a novel, compact integrated on-chip spectrometer operating at millimeter (mm) and submillimeter (sub-mm) wavelengths. The Superconducting Waveguide Integrated Submillimeter Spectrometer (SWISS) promises significant improvements in spectral resolution, optical efficiency, and frequency coverage over current mm-wave spectrometers by using a free-space rectangular waveguide architecture. Light is coupled in through the antenna front end, which separates the two polarizations and passes them to the waveguide spectrometer through a contactless metamaterial transition. Each waveguide spectrometer consists of a feedline coupled to a series of filters, based on single-pole cavity resonators with varying resonant frequencies. To maximize packing density, the filterbanks are oriented out of the focal plane, and an E-plane bend in the output from the cavity filters enables a planar and scalable construction. The output of each filter is coupled to a kinetic inductance detector (KID) to enable high multiplexing factors. The spectrometer is fabricated using stacks of silicon wafers etched with a deep reactive-ion etch (DRIE) and metallized. In these proceedings, we discuss current development on a SWISS prototype, including measurements on a prototype antenna front end contactless transition and fabrication of prototype waveguide spectrometers."

The arXiv listing differs slightly: "filter banks" for "filterbanks", and its last sentence reads "… including measurements on a prototype antenna front end contactless transition and fabrication a prototype waveguide spectrometer."

## 3. Figures, tables, equations

No tables.

- **Fig. 1 (p. 2):** line brightness temperatures against frequency, with instrument noise curves and bands for SPT-SLIM, SuperSpec, µ-Spec and a "SWISS architecture" arrow spanning about 100–1000 GHz. Caption: "SWISS's architecture would enable an order of magnitude improvement in sensitivity and a wider frequency range". Adapted from ref. [12].
- **Fig. 2 (p. 3):** concept drawings (a focal plane, b AFE, c contactless transition, d wafer stack, f side profile) and an HFSS field picture (e, 5 resonators). No measurement.
- **Fig. 3 (p. 4):** (a) HFSS field picture of one resonator; (b) simulated resonator Q against coupler length 300–700 µm. Read from the enlarged panel (±50 in Q): at 700 µm, Nb 0 nm rms ≈ 6430; Nb 20 nm ≈ 3160; 40 nm ≈ 2750; 60 nm ≈ 2640; Au 0 nm ≈ 1050. At 300 µm all Nb ≈ 550–620, Au ≈ 420. Frequency, conductivity model for Nb and roughness model not stated.
- **Fig. 4 (p. 4):** HFSS simulation, "10-resonator WR6 SWISS prototype". Peaks near 115.3, 120.0, 130.1, 138.3, 139.2, 140.1, 140.8, 141.9, 149.9, 154.8 GHz with drop-port power about 0.40–0.56 (±0.02). Widths at half maximum estimated from the embedded bitmap (22 px/GHz): about 1.3 GHz at 154.8 GHz (Q ≈ 1.2e2), 0.8 GHz at 149.9 GHz (Q ≈ 1.8e2), about 0.4 GHz at 141.9 GHz; at 115.3 GHz at or below the line width (≲0.15 GHz).
- **Fig. 5 (p. 5):** (a) measured S21, 110–170 GHz, gaps 10/30/50 µm with and without pin flange. Read from the enlarged panel (±0.05 dB, ±0.3 GHz): with flange, one dip each at ≈160.8, 160.6, 160.3 GHz of ≈0.18, 1.17, 2.55 dB; elsewhere within about ±0.05 dB of 0. Without flange: deepest dips ≈142 GHz (3.0 dB at 50 µm) and ≈153 GHz (past the −4 dB axis limit at 50 µm; ≈2.5 dB at 30 µm), excursions up to ≈+0.65 dB; near 158–163 GHz all three no-flange traces lie within about 0.05 dB of 0. (b) photo of flange. (c) photo of VNA set-up.
- **Fig. 6 (p. 6):** SEM cross-sections. (a) scallop depths labelled 135 and 143 nm; (b) Au electroplated wall, labelled thicknesses 205, 142, 235, 232 nm; (c) Nb sputtered wall, 699 (oblique) and 654 nm, angled columnar growth.
- **Fig. 7 (p. 7):** SEM of Au e-beam coating on DRIE Si without (a) and with (b) oxidation/HF smoothing. 5 µm scale bars; no thickness or depth annotation. In (a) the wall wave is about 0.3 µm peak to valley. (b) is taken at a different orientation.
- **Fig. 8 (p. 8):** (a) photo of one Au-coated WR6 wafer; (b) wafer holder; (c) test assembly (two WR-06 extenders, attenuator, box). No RF data.
- **Eq. 1 (p. 3):** rectangular-cavity resonant frequencies.
- **Eqs. 2–7 (p. 9):** skin depths. Au (σ = 4.5e7 S/m): 160 nm at 220 GHz, 226 nm at 110 GHz. Superconducting Nb (Δ = 1.5 meV, σn = 6.7e6 S/m): 129 nm. Room-temperature Nb: 415 nm (220 GHz), 586 nm (110 GHz).

## 4. Methods

**Stated**
- Pin flange (p. 5): CNC-machined Al; WR6 opening 1.65 × 0.83 mm; "Two rows of 7 square pins"; pins 0.32 mm wide, 0.30 mm tall, "distance between each pin is 0.59 mm"; circular wall diameter 2.14 mm, same height.
- VNA (p. 5): R&S ZC170 converter, ZRX170 receiver, ZVA67 VNA; ZRX170 on linear stage; shims for vertical alignment; gap stepped by 10 µm; calibration = no flange, no gap.
- WR3 fabrication (p. 6): SOI wafer, 3 µm SiO2 hard mask, AZ10XT, ICP-RIE C4F8/O2; Bosch DRIE, SPTS Omega DSi-v, 400 µm deep, ≈9 µm/min, selectivity >100:1, scallop ≈140 nm.
- Au (p. 6): 20 nm Ti + 200 nm Au sputtered seed, cyanide electroplating, pH 7.0, 55 °C, 0.3 A/dm². Nb: sputtered, 0.1 mbar, pulsed DC, 500 µs.
- WR6 (p. 7): one resonator; 40 mm feedline; two 1 mm wafers etched 825 µm; cavity 1 mm × 1.573 mm; irises 0.2 × 0.519 mm; 11 µm AZ10XT; Oxford Estrelas DRIE; 10 nm Ti + 600 nm Au by e-beam on front sides; scallop ≈300 nm; oxidation (2 µm SiO2) + HF smoothing described.
- Simulations: HFSS; parameters not stated.

**Samples.** Abstract: "a SWISS prototype … a prototype antenna front end contactless transition and fabrication of prototype waveguide spectrometers". Section 4: "we fabricated WR3 and WR6 Si-etched waveguides". Section 4.2: "a one-resonator WGS prototype in the WR6 band". Conclusion: "testing results of a prototype AFE-to-WGS contactless waveguide transition and the design and testing setup for a prototype WGS for the WR6 band", and a forthcoming paper on "the prototype WGS in the WR3 band". Data shown: one pin flange (Fig. 5); SEM of WR3-process trenches (Fig. 6); SEM of two etched-wafer pieces (Fig. 7); photo of one WR6 wafer (Fig. 8). No RF data from any waveguide spectrometer.

**Unstated**
- Number of flanges, repeat mounts and repeat sweeps; VNA IF bandwidth and drift.
- How zero gap was found; gap uncertainty; tilt; lateral alignment tolerance.
- The simulation of the flange that "matches" the 160 GHz dip.
- Whether "0.59 mm" is pitch or edge-to-edge spacing.
- WR3 and iris/cavity dimensions after fabrication; device-layer thickness.
- Where on the trench each SEM section was taken, and how many sections.
- Whether the WR6 prototype of Fig. 8 received the smoothing step; its sidewall Au thickness.
- Nb film Tc or resistivity.
- HFSS boundary models, mesh and simulated frequency for Fig. 3.

## 5. Supplementary material

None supplied; the text refers to none. A "forthcoming paper" is announced for further fabrication detail.

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim | Where | Tier |
|---|---|---|---|
| H1 | SWISS promises significant improvements in resolution, optical efficiency and frequency coverage | Abstract, §1 | 3 |
| H2 | Out-of-plane filterbanks and E-plane bend give dense, planar, scalable construction | Abstract, §2 | 2 |
| H3 | Contactless transition prevents leakage even with misalignment or gap | §2.1 | 2 |
| H4 | With the pin flange, transmission is significantly improved across the band | §3, Fig. 5 | 2 |
| H5 | The 160 GHz dip matches simulation and can be moved out of band | §3, Fig. 5 | 2 |
| H6 | Both metallizations exceed the minimum thickness and cover the surfaces | §4.1, Fig. 6 | 2 |
| H7 | The results demonstrate feasibility of the fabrication approach | §4.1 | 2 |
| H8 | WR3 and WR6 Si-etched waveguide prototypes were fabricated | Abstract, §4 | 1 |

## 8. Open questions

- Q-1 (p. 5): Is the flange better than no flange near 160 GHz, where the no-flange traces sit at 0 dB?
- Q-2 (p. 6): Fig. 6b shows 142 nm of Au; how does that "exceed" the 160 nm minimum?
- Q-3 (p. 5): Where is the flange simulation with the matching dip?
- Q-4 (p. 3, 5): Was lateral misalignment tested at all?
- Q-5 (p. 3): Does "b < a < d" hold for the 1 mm × 1.573 mm cavity and for channels above about 128 GHz?
- Q-6 (p. 4): Which roughness model makes 20 nm rms halve the simulated Nb Q?
- Q-7 (p. 6): WR3 half-height is 432 µm; why are the cavities 400 µm deep?
- Q-8 (p. 4): What spectral resolution does the Fig. 4 simulation give per channel, against current instruments?
- Q-9 (p. 2): What calculation gives the "order of magnitude" sensitivity improvement?
- Q-10 (p. 9): Is Eq. 4 printed correctly?
- Q-11 (p. 10): Are refs. [11] and [12] the same work?
- Q-12 (p. 6): Is a sputtering pressure of 0.1 mbar intended?
- Q-13 (p. 8): Are the dark patches in the output waveguide in Fig. 8a reflections or uncoated areas?

No text addressed to a reviewer or an AI system was found.
