# Group C: Strain against thickness

### C-01: symmetric loops for BT1250 and BT1280

**Check.** Fig. 1(d,e): positive and negative peaks agree within 10% at every thickness (largest gap BT1250 0.2 mm, 0.57 and 0.52).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Peaks agree within 10%.

### C-02: displayed strain rises from 0.2% to 1.1%

**Check.** Fig. 1(e) reads 0.19/0.20% at 0.7 mm and 1.10/1.04% at 0.15 mm. As the instrument's reading this is shown. Whether it is thickness strain is C-07 and C-08. No uncertainty or repeat (P-2); Fig. 3(g) plots 0.99% and 0.77% for 0.15 and 0.2 mm against 1.10% and 0.81% here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Supported as the displayed value; its meaning is judged under C-08.

### C-03: d33* against thin PZT

**Claim (verbatim).** "d33* (= S/E) is ~3800 pm/V which is significantly higher than the value reported for thin PZT (d33* ~2400 pm/V)" (p. 4)

**Internal evidence.** 1.10% / 3.0 MV/m = 0.011 / 3.0e6 V/m = 3670 pm/V; the mean of both polarities (1.07%) gives 3570 pm/V. So ~3800 is 3-6% high.

**Literature.** The abstract of [27] gives about 1% in 0.2 mm PZT; the field and the 2400 pm/V figure could not be checked (full text not reached) [C-006].

**Alternatives.** The comparison mixes thicknesses (0.15 against 0.2 mm) and possibly fields.

**Standard practice.** Compare at matched field and geometry (P-6).

**Strongest reading.** The displayed d33* of the 0.15 mm disc is about 3700 pm/V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(e); C-006
- **Would settle it:** PZT and BaTiO3 at the same thickness and field.
- **Summary:** The ratio is about 3700 pm/V and the PZT comparison value was not verifiable.

### C-04: asymmetry below 0.3 mm in BT1300 and BT1350

**Check.** Fig. 1(f,g): +/- peaks 0.94/0.30 and 1.71/-0.08 at 0.2 mm. BT1350 is already asymmetric at 0.3 mm (0.68/0.32).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Large asymmetry is plain at 0.2 and 0.15 mm.

### C-05: the asymmetry is bending

**Claim (verbatim).** "we argue that this asymmetry is manifestation of bending" (p. 4)

**Internal evidence.** BT1300 at 0.15 mm: the excess of the positive over the negative peak falls from 1.47 - 0.46 = 1.01% (10 mm) to 0.56 - 0.30 = 0.26% (4 mm). For a fixed curvature centre deflection scales as diameter squared, (4/10)^2 = 0.16; the observed ratio 0.26 is of that order.

**Literature.** Thin-ceramic bending under field is reported, including by surface-displacement mapping [C-010].

**Alternatives.** Internal bias (B-04, excluded by P-E). Lift or slip of the disc on the plate: not tested, but it is also a non-thickness motion.

**Standard practice.** Direct mapping of the surface would confirm it (P-8). BT1350 has no diameter test.

**Strongest reading.** Most of the BT1300 asymmetry is not thickness strain; bending is the natural reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The diameter series on BT1300 supports bending.

### C-06: diameter reduction for BT1300

**Check.** Fig. S5(a,b): 1.47% to 0.56% (62%). The negative half-cycle also falls, 0.46% to 0.30%, which the text does not mention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values read from Fig. S5 agree.

### C-07: BT1280 strain is most likely longitudinal

**Claim (verbatim).** "the strain of thin BT1280 disc is not dependent on the disc diameter size … suggesting that this strain is most likely the longitudinal strain of the piezoceramic" (p. 5)

**Internal evidence.** Fig. S5(c,d): 1.10/1.04% at 10 mm, 1.04/0.99% at 4 mm, so simple bending is unlikely. The inference does not follow. Zero-field peaks in Fig. 3, near 44.86° and 45.35°, give c/a - 1 = 1.05 ± 0.1%. For a randomly oriented tetragonal polycrystal:

- unpoled to fully switched: (0.701 - 0.333) × 1.05% = 0.39%;
- worst to best domain state in every grain, whatever the reference state: (0.701 - 0.064) × 1.05% = 0.67%;
- a [001] crystal switched through 90°: 1.05%.

The readings are 1.04-1.10% bipolar and, for thin BT1280, 1.33-1.44% unipolar, returning to zero (Fig. 2). Lattice strain does not close the gap: ε111 is at most 0.08% (Fig. 4(b), BT1300) and the BT1280 {200} peaks shift little under field (Fig. 3). The orthorhombic hump lies between the tetragonal peaks, so it shows no longer spacing. The switching fraction gives about η002 × (c/a - 1) = 0.26%.

**Literature.** 0.368% is stated as the best-case theoretical switching strain of BaTiO3 ceramics [C-002].

**Alternatives.** Disc motion that does not scale with diameter, lift-off, thickness or sensor error; none is tested. Strong texture is not expected from untemplated pressing and sintering (p. 11); Fig. S2 is of powder and cannot test it. Even full alignment gives 1.05%.

**Standard practice.** Two-sided or mapped displacement (P-8); comparison with the crystallographic bound (P-9).

**Strongest reading.** The BT1280 reading does not scale like the BT1300 bending. It is not shown to be longitudinal strain.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 2, Fig. S5(c,d); C-002
- **Would settle it:** Optical thickness-change measurement on both faces of the 0.15 mm BT1280 disc.
- **Summary:** Diameter independence holds, but the reading exceeds what switching can produce in this random tetragonal ceramic.

### C-08: ~1% electrostrain achieved without defect dipoles

**Claim (verbatim).** "we demonstrate here that such large electrostrain can be achieved even without defect dipoles" (Abstract)

**Internal evidence.** The evidence is the displacement reading of Figs. 1 and 2 (1.04-1.10% bipolar, up to 1.44% unipolar). As under C-07, the bipolar value is about 1.6 times the generous 0.67% ceiling and 2.7 times the 0.39% saturation value for a random ceramic with the c/a measured here. The in-situ XRD on the same ceramic accounts for about 0.26% plus small lattice strain. P-E maximum polarization rises only from 23 to 25.5 µC/cm² on thinning (Fig. S3(b)) while strain rises about fivefold.

**The authors' best reply, and why it does not settle the point.**

- Diameter independence (Fig. S5) and near-symmetric loops argue against bending. The ceiling does not depend on what the other motion is.
- Flipped loops reproduce the large value (1.23/1.21%, Fig. S4). Repeating a reading does not show that it is thickness change.
- XRD sees only one surface. The 0.67% ceiling assumes every grain switches completely, so it does not rest on the XRD switching fraction.
- Strain could be counted from a remanent state. The ceiling covers the difference between any two domain states.
- A field-induced phase or lattice strain could add. No {200} spacing longer than the tetragonal c is seen, and about 0.1% of lattice strain would still leave the total below 0.8%.
- The same group reports about 1% in thin PZT [C-006]. That is another composition, read here as an abstract only.

**Literature.** A preprint of [26] reports BaTiO3 ceramics changing only from 0.17% to 0.18% between 1 mm and 200 µm [C-010] (different processing; field for BaTiO3 not stated). Constraint between grains limits switching in tetragonal polycrystals [C-013].

**Alternatives.** As under C-07. BT1300, sintered 20 °C higher, shows 0.30% in the half-cycle the authors treat as longitudinal on a 4 mm disc.

**Standard practice.** A value beyond a crystallographic limit needs an independent method (P-5, P-9).

**Strongest reading.** Thinned BaTiO3 discs with no deliberate acceptor doping give displacement readings near 1% of thickness. That this is thickness strain is not established, and the paper's own lattice data indicate it should be well below that.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-07
- **Basis:** paper: Fig. 3 peak positions, Fig. 2, Fig. S5; C-002
- **Would settle it:** Independent, position-resolved measurement of thickness change on the 0.15 mm BT1280 disc.
- **Summary:** The ~1% reading exceeds the switching strain available to a random tetragonal BaTiO3 ceramic with the measured c/a.

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-05, C-07, C-08
- Registry changes made in this phase: none
