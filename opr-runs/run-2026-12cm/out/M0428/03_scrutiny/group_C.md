# Scrutiny, group C: SAXS and mechanism

### C-01: SAXS rise at 1704 Gy/s

**Check.** Ratio of last to first 100 s block at 1704 Gy/s: 2.0 (q = 0.005), 2.7 (0.01), 3.0 (0.0135 Å^-1), monotonic. Background subtraction and normalization are not described (P-5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** The vector SAXS data rise 2.0 to 3.0 fold at q of 0.005 to 0.0135 Å^-1.

### C-02: SAXS rise and X-ray intensity

**Claim (verbatim).** "an increase in X-ray intensity leads to a re-structuring of the polymeric network, which can be seen as an overall increase in SAXS intensity" (Summary, p8; Fig. 2)

**Internal evidence.** Vector read-out, last/first block (98, 409, 1704 Gy/s): q = 1.45e-3 Å^-1: 1.37, 1.16, 1.28; q = 0.005: 1.45, 1.27, 2.03; q = 0.01: 1.78, 1.37, 2.73. The control, described as stable, gains 37-78 %, and the order is not that of dose rate. Only at q of 0.005 Å^-1 and above does 1704 Gy/s clearly exceed the control (P-3).

**Literature.** None needed.

**Alternatives.** A time-dependent background or window contribution, weak-signal offsets at low flux, or slow sample change unrelated to dose rate.

**Standard practice.** Show the control stable in the same observable, after background subtraction and flux normalization.

**Strongest reading.** At 1704 Gy/s the high-q SAXS intensity grows more than at the other two rates.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** Flux-normalized, background-subtracted SAXS against time for all five rates, with an unexposed-time control.
- **Summary:** SAXS intensity also rises at the 98 Gy/s control, at some q by more than at 409 Gy/s.

### C-03: heating negligible

**Check.** Absorbed power at the highest setting: 2.4e10 s^-1 x 1.29e-15 J x 0.64 = 2.0e-5 W, over a 1 mm path, 0.020 W/m. Steady line-source estimate: dT = (P/L) ln(R/a) / (2 pi k) = 0.020 x 4 / (2 pi x 0.6 W/m/K) = 0.02 K (ln(R/a) of 3 to 6 changes this by less than a factor of two). The claim holds although it is asserted without calculation (P-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 2 inputs
- **Summary:** An order-of-magnitude estimate gives a temperature rise of a few hundredths of a kelvin.

### C-04: no drying or mechanical change

**Claim (verbatim).** "as the sample cell is sealed, no water should get out of the system and the sample did not show significant mechanical changes after the measurement." (Results, p6)

**Internal evidence.** No data. The exposed volume is about 4e-5 cm³ of a 0.2 mL sample, so a bulk check could not detect a change in the spot.

**Literature.** None.

**Alternatives.** Local gelation, softening or gas pockets in the spot.

**Standard practice.** State the check made and its sensitivity (P-4).

**Strongest reading.** A sealed cell makes bulk drying unlikely.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p6
- **Would settle it:** Microscopy or micro-mechanics of irradiated spots.
- **Summary:** No post-exposure mechanical or mass measurement is reported.

### C-05: restructuring over length scales

**Claim (verbatim).** "A restructuring of the polymer chains in the network is observed over several length scales" (Abstract)

**Internal evidence.** At 1704 Gy/s both the low-q WAXS (B-04) and high-q SAXS (C-01) grow. At 409 Gy/s there is no low-q WAXS rise, and SAXS rises less than or comparably to the control (C-02).

**Literature.** None needed.

**Alternatives.** Gas bubbles from water radiolysis, redistribution of water and polymer by flow, Cu(I) redox changing the crosslinks, window damage. None is tested (P-4, P-11).

**Standard practice.** Water-only and unlinked-polymer controls at the same flux.

**Strongest reading.** At the highest flux, the scattering from the exposed spot changes on both molecular and tens-of-nanometre scales.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** The same series on pure water, on uncrosslinked tetra-PEG solution and on an empty cell.
- **Summary:** Time-dependent scattering changes are shown; their assignment to polymer-chain restructuring is not.

### C-06: pre-crystallization

**Claim (verbatim).** "indicating a pre-crystallization step induced by the ionizing radiation" (Abstract; p5; Summary)

**Internal evidence.** The paper says "we do not see an emergence of crystalline peaks" (p5) and uses "might" and "perhaps"; the abstract says "indicating". The only support is the low-q rise, which is clear at one dose rate (B-04). No correlation length, peak or order parameter is extracted, and no run goes on to show crystallization. The polymer is about 4 % of the sample.

**Literature.** Crystalline PEG positions were not checked (B-08).

**Alternatives.** Radiation crosslinking or chain scission, dense amorphous aggregates, a background or normalization drift, gas or window scattering. None is excluded (P-4).

**Standard practice.** Show emergent structure (peak or correlation length), reversibility or progression to crystals, and controls (P-8).

**Defence.** The Results say "perhaps" and the Summary "suggests a potential", and XPCS is said to be consistent. The abstract still says "indicating", and complex dynamics are not specific to crystallization.

**Strongest reading.** Something in the exposed spot scatters more at 1.2-1.6 Å^-1 with time at 1704 Gy/s. No narrower form of "pre-crystallization" is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; paper: p5, no crystalline peaks
- **Would settle it:** A series to higher dose showing Bragg peaks grow from this signal, or a local probe (Raman, DSC on irradiated material) of PEG order.
- **Summary:** A small broad rise in one series, with no crystalline peak, does not identify a precursor to crystallization.

### C-07: water expelled

**Claim (verbatim).** "accompanied by expulsion of water from the network" (Abstract; p5; Summary)

**Internal evidence.** The evidence is the fall of the 1.9 Å^-1 maximum (B-02). High-q scattering counts molecules in the illuminated volume nearly independently of their arrangement beyond nanometres. The paper has the sample "not drying" and water "expelled from parts of the polymer network" into local separation: that water stays in the 200 µm beam. A fall therefore needs water to leave the beam, or gas to take its place; the paper's own wording, "a decreasing amount of water" (p5), requires this and no measurement shows how. Its size cannot be given as a fraction of the water, since the intensity axis has no zero. At 409 Gy/s the peak falls almost as much as at 1704 while SAXS rises no more than in the control (C-02), against a higher polymer fraction.

**Literature.** None needed for the geometry argument.

**Alternatives.** Radiolytic gas bubbles displacing liquid: at 0.4 to 1.7 MGy and a recalled H2 yield of about 4.7e-8 mol/J [C-011, unverified], 0.02 to 0.08 mol/L H2 would form, far above its solubility (about 1e-3 mol/L, recollection). Gas could push gel and water out together, without the network expelling water. Also thickness change of the flexible windows (P-11).

**Defence.** The 98 Gy/s series is stable over the same time (Fig. 2), so the fall is not ordinary drift, and the sealed cell (p6) still allows water to move out of the spot. This supports a loss of water from the spot, not its expulsion from the network.

**Standard practice.** Transmission of the spot against time, optical inspection for bubbles, water-only control.

**Strongest reading.** At 409 Gy/s and above, less water-like scatterer remains in the illuminated volume with time (assuming the unreported normalization is sound). Why it leaves, and whether polymer and water separate, is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; paper: p5-6
- **Would settle it:** Transmitted intensity through the spot during exposure, and the same series on pure water.
- **Summary:** The falling water peak indicates less water in the illuminated volume; that the restructuring network expels it is not shown.

### C-08: ionization of PEG chains

**Claim (verbatim).** "the most likely source of the structural changes is ionization in the PEG chains" (Results, p6)

**Internal evidence.** The argument excludes heating (C-03) and drying (C-04) only. The sample is "96 % water by weight" (p3), so most primary ionizations are in water.

**Literature.** Radiolysis yields were not verified [C-011]. From general radiation chemistry (recollection), in dilute aqueous polymers damage acts mainly through OH radicals and hydrated electrons; these could also change the Cu(I) crosslinks.

**Alternatives.** Indirect attack on PEG, Cu redox, gas formation (P-11).

**Standard practice.** Radical scavengers, water-only and Cu-free controls.

**Defence.** The abstract claims only "the ionizing radiation", and heating and drying are addressed (p6). Rewording this one sentence leaves every conclusion standing.

**Strongest reading.** The changes are radiation induced rather than thermal, as the abstract words it; the primary site is not identified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p3, p6
- **Would settle it:** Repeat with a radical scavenger, and with tetra-PEG without Cu.
- **Summary:** Ionizing-radiation damage rather than heating is plausible; ionization of the PEG chains specifically is not shown, since water takes most of the energy.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
