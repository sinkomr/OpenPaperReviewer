# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Demonstration of 250-nm Linewidth Shift Registers With 363168 Josephson Junctions and Evaluation of Flux Trapping
- **Authors as printed:** Sergey K. Tolpygo, Evan B. Golden, Vasili K. Semenov
- **Venue:** arXiv preprint (cond-mat.supr-con); listing comment: presented at ASC 2026. 6 pages, 8 figures, 28 references.
- **Identifier and version:** arXiv:2612.39372v1, submitted 21 Dec 2026
- **Public:** yes
- **Notices:** none found on the arXiv abstract page (https://arxiv.org/abs/2612.39372, opened in this run). No published version found on that page.

## 2. Abstract (verbatim)

"We report the design, fabrication, and electrical testing of superconductor integrated circuits – AC-biased single flux quantum (SFQ) shift registers – comprising 90 792 bits and 363 168 Josephson junctions (JJs) on 5 mm × 5 mm chips, with a circuit density of 4.17 × 10⁶ JJs/cm². This is 3.1 times the circuit density and 3.3 times the number of JJs of the shift registers previously used for flux trapping characterization. The circuits were fabricated using the MIT Lincoln Laboratory SC1 process with a 250-nm minimum linewidth of inductors and 300-nm interlayer vias. In the shift register bit-cells, we implemented small rectangular openings in the superconducting ground planes below and above inductors and AC transformers inside the cells to increase the self- and mutual inductances, and also used 500-nm-wide slit-type moats placed periodically between the rows of cells for flux sequestration. The full register operated with clock margins of about ±35%. The lower margin did not depend on the bit length of the register, whereas the upper margin decreased by about 10% between 936 and 90 792 bits. The circuit immunity to parasitic flux trapping was investigated using thermal cycling in a residual field of approximately 1 μT inside a single mu-metal shield on a commercial closed-cycle cryocooler, monitoring the first 3276 bits of the register. These bits were fully operational in the same range of clock amplitudes in 174 out of 180 cooldowns (97%); the circuit was not operational in the other six cooldowns. The circuit design and fabrication details as well as the operating margins and their stability across thermal cycles are reported."

The arXiv listing abstract has the same content in plain-text/TeX form.

## 3. Figures and tables

- **Fig. 1** (p. 2): unit-cell circuit; J1–J4, Ic = 125 µA.
- **Table I** (p. 2): this work vs [16]: linewidth 0.25 vs 0.4 µm; cell 12×7.4 vs 20×14 µm; pitch with moats 12×8 vs 20×15 µm; moat width 0.5 vs 1 µm; density 4.17e6 vs 1.33e6 JJ/cm²; JJs 363 168 vs 108 500.
- **Fig. 2** (p. 3): chip layout; register 2.8 × 3.1 mm on a 5 × 5 mm chip.
- **Fig. 3** (p. 3): layout of three cell rows. A white moat band lies between every pair of adjacent rows; from the 12 µm arrow, the band-to-band pitch is 8.1 ± 0.2 µm and band width about 0.5–0.6 µm. Caption: moats 36 µm long, 4 µm bridges, each shared between six cells.
- **Fig. 4** (p. 3): input corner and first two taps.
- **Fig. 5** (p. 4): outputs at cells 936, 3276, 7488, 15 444, 30 888, 53 820, 90 792; first edge of the last near 181 600 timesteps; swing about 250 µV.
- **Fig. 6** (p. 4): clock-amplitude operating range per tap. Read from the embedded image (±0.02 mA): lower ends 1.90–1.92 mA at all taps; upper ends 4.42 (936), 4.24 (3276), 4.19 (7488 to 53 820), 3.96 mA (90 792).
- **Figs. 7, 8** (p. 5): correct operation vs cycle number and clock amplitude (2.00–5.00 mA, 0.25 mA steps) at cells 936 and 3276, 180 cycles. Marker colours repeat with period seven, so markers were decoded one by one by fitting rendered circles to the embedded images (scripts in the work folder). The decoded counts equal all those in the text (174; 169; 35, 50, 49; 27, 36, 35) and the six dead cycles 21, 25, 26, 27, 29, 47. Cycles failing at 4.25 mA besides those six: 9, 45, 110, 133, 158 at both taps.

## 4. Methods

- Fabrication (p. 3): MIT LL SC1; 250 nm minimum linewidth; 300 nm vias; layers M4–M7; Jc = 100 µA/µm²; shunt resistors below M5; openings in ground planes; congruent slit moats in two ground planes.
- Test (p. 4): wire-bonded on PCB, 4.2 K, closed-cycle cryocooler, 100 kHz; input bias and amplitude 500 µA; SFQ-to-DC bias 1–1.75 mA per tap; symmetric AC clock.
- Thermal cycling (p. 4): 180 cycles, ~1 µT in one mu-metal shield, SQIF magnetometers; warm to 12 K, cool to 8 K at 0.1 K/s; clock 2–5 mA in 0.25 mA steps; taps 936 and 3276 only.
- Statistics (pp. 4–5): 95% upper bound and 95% interval on failure probability; probability of clustering "below 10⁻⁴".
- **Samples:** abstract: "on 5 mm × 5 mm chips"; results: "Two chips were tested, and both were fully operational. ... The data presented below are from the first chip."; conclusion: "on 5 mm × 5 mm chips". All data figures are of one chip.
- **Left unstated:** test pattern and pass criterion used in the thermal cycles; when in the sequence Fig. 6 was measured; clock step in Fig. 6; field stability during cycling; temperature record or other diagnostics for the six dead cycles; which chip of which wafer.

## 5. Supplementary material

None supplied; the text refers to none.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. 90 792-bit, 363 168-JJ registers at 4.17e6 JJ/cm² (title, abstract, conclusion); tier 2.
2. Ground-plane openings and 500 nm slit moats used in the cells (abstract); tier 1.
3. Full register operates with about ±35% clock margins (abstract, conclusion); tier 2.
4. Lower margin independent of register length (abstract, conclusion); tier 1.
5. Upper margin about 10% lower at 90 792 than at 936 bits (abstract, conclusion); tier 1.
6. First 3276 bits operated at 2–4 mA in 174 of 180 cooldowns (abstract, conclusion); tier 2.
7. Neither moats nor openings compromised the monitored cells (conclusion); tier 2.

## 8. Open questions

- Q-1 (pp. 4–5): Do Figs. 7–8 agree with "upper margin varied ... by about ±0.25 mA"?
- Q-2 (p. 5): What shows that the six dead cooldowns came from the cryocooler?
- Q-3 (p. 3): Is the moat row pitch 16 µm (text) or 8 µm (Table I, Fig. 3)? Four cells per moat (text) or six (caption)?
- Q-4 (pp. 3, 5): Do 0.5 µm moats occupy less than 2% of the circuit area at that pitch?
- Q-5 (p. 1): Is 3.3 times the JJ count of all registers previously used for flux-trapping work, given [1]?
- Q-6 (p. 5): Was the lower threshold probed during thermal cycling?
- Q-7 (p. 5): Does [13] simulate the upper threshold?
- Q-8 (p. 4): Why is operation at 4.5 mA sometimes absent where 4.75 and 5.0 mA work?
- No text addressed to a reviewer or AI system was found.
