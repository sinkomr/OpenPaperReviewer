# Group A: Particles, clay and the coating picture

### A-01: Zeta potentials similar

**Check.** Read from Fig. S8(a): about -40 ± 4 mV (0:1), -38.4 ± 2 mV (0.1:1) and -38.4 ± 0.9 mV (0.2:1), in agreement with the text. The Introduction quotes roughly -36 mV, which is the literature value in [2] [C-001]; the difference is inside the spread. 

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S8(a), p. 35
- **Summary:** The two values agree within the plotted standard deviations.

### A-02: Laponite adsorbs and acts as a surfactant

**Claim (verbatim).** "We propose that the disc-shaped nano-clays stick to the colloidal surface, acting like a surfactant" (Abstract)

**Internal evidence.** The zeta potential does not change outside its error bars (about -40 ± 4 to -38.4 ± 1 mV), so it neither shows nor excludes adsorption; it was measured on 1.3 µm particles, not the 1.8 µm ones of the analysed patterns. The SEM image is of a dried sample; the caption says the disks cannot be resolved and reads a 'white veil' as suggesting clay. No SEM image of uncoated TPM prepared the same way is shown, and free Laponite left by drying would coat the particles too. The word 'stegloid' and the schematic (Fig. 2b) assume the structure that is proposed. The paper's own argument (p. 4: positive disk edges against a negative surface) makes adsorption plausible but does not show it.

**Alternatives.** (i) Free Laponite gelling between particles at the drying front. (ii) Changes of ionic strength or pH from the added clay. (iii) Depletion or bridging by free disks. None is excluded.

**Standard practice.** Adsorption is normally shown by depletion (supernatant concentration after centrifugation), a shift in hydrodynamic size, elemental mapping (Mg, Si) or cryo-TEM (P-9). The claim needs at least one of these.

**Strongest reading.** Adding 0.1-0.2 wt% Laponite changes the finger pattern of a 1 wt% TPM suspension; where the clay sits has not been measured.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. S8(a,b), p. 35; SI S1.1
- **Would settle it:** Centrifuge a coated suspension, redisperse in water, and measure Mg on the particles (ICP or EDX) and Laponite left in the supernatant, against uncoated TPM.
- **Summary:** No measurement shows that Laponite is on the particle surface.

### A-03: Maximum disk counts per particle

**Claim (verbatim).** "we find the highest amount of clay disc per 1.8 µm (1.3 µm) TPM particle to be 18861 (6832) for HCP and 1143 (4109) for RSA, respectively" (p. 8; Table ST1)

**Internal evidence.** Recomputed. A_s(900 nm) = 4π(900 nm)² = 1.0179e7 nm²; A_s(650 nm) = 5.309e6 nm². N = φ A_s / A_disk. The 1.8 µm column follows from A_disk = π(12.5 nm)² = 490.9 nm² (0.9096 × 1.0179e7 / 490.9 = 18861). The 1.3 µm column follows from 706.9 nm² = π(15 nm)² (0.9096 × 5.309e6 / 706.9 = 6832). With 490.9 nm² the 1.3 µm values are 9838 (HCP), 9085, 8220 and 5916 (RSA). The SI also prints A = 706.9 nm² 'of radius 12.5 nm', and the main text prints 1143 for the table's 11343. The ratios in Table ST2 for 650 nm change with these (HCP: ads:total 9838/240990 = 4.1%).

**Strongest reading.** The 1.8 µm column is right for a disk-face footprint; the 1.3 µm column is about 1.44 times too small.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI S1.1, p. 26-27, Table ST1
- **Would settle it:** Recompute the 650 nm columns of ST1-ST3 with one stated footprint.
- **Summary:** The 1.3 µm column uses a different disk area from the 1.8 µm column.

### A-04: A monolayer barely depletes free Laponite

**Claim (verbatim).** "even for the highest packing density considered, the formation of such a monolayer only marginally reduces the concentration of free Laponite in a sample containing 0.2 wt% added Laponite, irrespective of the TPM particle size used" (p. 8; Tables ST2, ST3)

**Internal evidence.** The SI (assumption 3) treats each disk as standing on its edge and free to rotate, so that it sweeps a circle π(12.5 nm)²; p. 8 states the free-rotation assumption. Under it the arithmetic holds (a few per cent of the Laponite in one layer, also with the corrected 1.3 µm value). Page 4 describes instead a house-of-cards of standing disks with random orientations; if they do not rotate, they could pack more densely. The geometric limit for a footprint of 25 nm × 1 nm (25 nm²) is N(1.8 µm) ≤ 1.0179e7/25 = 4.1e5 of 6.4e5 disks available per particle (64%), and 2.1e5 of 2.4e5 (88%) for 1.3 µm.

**Alternatives.** Those limits need neighbouring disks face to face at nanometre spacing, which the electrostatic repulsion the paper invokes on p. 4 opposes. Real packing is not measured.

**Strongest reading.** With freely rotating, non-overlapping disks, one layer takes up a few per cent of the added Laponite.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI S1.1, p. 26-28; p. 4, p. 8
- **Would settle it:** Measure the free Laponite concentration in the supernatant at 0.2 wt% added.
- **Summary:** Holds under the stated free-rotation assumption; denser static packing is neither bounded nor measured.

### A-05: Disks cannot lie flat

**Claim (verbatim).** "the negatively charged flat surfaces of the platelets should prevent them from packing parallel to each other or sitting flat on the negatively charged colloid surface" (p. 4)

**Internal evidence.** No DLVO estimate, measurement or source is given for the orientation.

**Strongest reading.** Like charges disfavour flat face contact; whether short-range attraction or counter-ions overcome this is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 4
- **Would settle it:** A source or measurement for Laponite orientation on negatively charged silica-like surfaces.
- **Summary:** Stated as expectation; no calculation or measurement of orientation.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
