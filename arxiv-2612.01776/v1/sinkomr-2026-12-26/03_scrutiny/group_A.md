# Group A: devices, setup and prior work

### A-01: four arrays in a 120 GeV hadron beam

**Check.** Table 1, Figs. 1–3 and §3 describe the four arrays and the beam line consistently; all four have data in Figs. 4–9.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** described consistently and data shown for all four

### A-02: same fabrication process

**Check.** Sheet resistances (0.5 and 0.24 kΩ/sq) give nearly equal resistivities (250 and 240 µΩ cm), consistent with one film recipe. It is a statement of procedure; T_c and switching currents of the two films are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** procedural statement consistent with the reported resistances

### A-03: bias-current systematic

**Check.** Table 2 gives ±0.3 to ±1.5 µA and Fig. 8 carries horizontal bars. The method (IV curve each cool-down) is described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** method stated and uncertainties carried to table and figure

### A-04: 12.3 µm tracker resolution

**Claim (verbatim).** "The measurements are enabled by a silicon tracking telescope that provides 12.3 µm in-situ spatial resolution." (abstract; §3 p. 5)

**Internal evidence.** §3 gets 12.3 ± 0.1 µm from the edge of an LGAD placed downstream of the cryostat, and 14.5 ± 0.5 µm from the same method at the SMSPD edges. The two differ by 4 σ of the quoted errors. The abstract quotes only the smaller one, which is not at the sensor plane.

**Literature.** [31] (C-006) states the assumption that an LGAD edge is sharper than 1–2 µm, as used here.

**Alternatives.** Multiple scattering in the cryostat and extrapolation distance make the resolution differ between planes; the SMSPD-edge value also absorbs any edge roll-off of the sensor.

**Standard practice.** Quoting the resolution at the device under test is usual (P-24).

**Strongest reading.** The telescope resolution is 12.3 µm at the LGAD just behind the cryostat; at the sensors the measured value is 14.5 ± 0.5 µm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §3 p. 5; C-006
- **Would settle it:** Quote the resolution at the sensor plane, or show by simulation why the SMSPD-edge value overestimates it.
- **Summary:** 12.3 µm is the LGAD-plane value; the sensor-edge measurement gives 14.5 µm

### A-05: earlier results of the same group

**Claim (verbatim).** "These devices achieved detection efficiencies of 18.8% and 24%, respectively, and time resolutions as low as 130 ps. Normalized to the fill factor … these efficiencies correspond to 75% and 60%." (§1 p. 1, after "3–4.7 nm-thick WSi films")

**Internal evidence.** The arithmetic holds (18.8/0.75 = 25 % fill factor; 24/0.6 = 40 %).

**Literature.** [26] (C-001): 3 nm film, 40 % fill factor, 60 % fill-factor-normalized. [27] (C-002): 4.7 nm film, 25 % fill factor, 75 %, 130 ps. So 18.8 % / 75 % is the 4.7 nm device and 24 % / 60 % the 3 nm device, the reverse of the order the sentence's thickness range and "respectively" suggest.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Both earlier results are correctly quoted as a pair of numbers; their assignment to thickness reads in reverse.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §1 p. 1; C-001; C-002
- **Would settle it:** State each thickness with its own efficiency and fill factor.
- **Summary:** the two earlier efficiencies are listed in the reverse order of the thicknesses named

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
