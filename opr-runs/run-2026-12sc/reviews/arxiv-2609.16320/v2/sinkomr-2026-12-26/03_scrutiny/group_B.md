# Scrutiny, group B: Tunneling spectroscopy

### B-01: Gap at FG1, VBG = -2.75 V

**Check.** Fig. 2c peaks sit near ±60 to ±66 µV (read, ±5); Fig. S8 lists 57.5 ± 5 µeV at this back-gate voltage.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Fig. S8
- **Summary:** Peak positions near ±60 to ±66 µV agree with the value and with S8.

### B-02: Low-bias enhancement in the open regime

**Check.** The upper traces of Fig. 2c show G/Gn rising to roughly 1.8 inside the gap (read with the trace offsets).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b,c
- **Summary:** The top traces show a clear low-bias maximum.

### B-03: Gap variation with back gate

**Check.** (85 - 57.5)/85 = 32 %. VSG and VG1 were retuned at each point, so this is not a density dependence alone. The S8 caption points to Fig. 1(d) where Fig. 2(d) is meant.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S8
- **Summary:** 58 to 85 µeV is a spread of 32 % of the maximum.

### B-04: Back-gate labels of Fig. 2d

**Check.** Fig. 2d labels the lowest trace -3.6 V; Fig. S8 plots -3.5 V and the deposited array of back-gate values holds -3.5 [C-001].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Figs. 2d, S8; C-001
- **Would settle it:** A corrected label.
- **Summary:** The trace labelled -3.6 V is at -3.5 V in Fig. S8 and in the deposited data.

### B-05: Ratio to the NbSe2 gap

**Check.** 1.76 kB x 6.5 K = 0.99 meV, so the ratio is 12 to 17.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S8, Fig. S4a
- **Summary:** 58 to 85 µeV against about 1 meV (1.76 kB Tc = 0.99 meV).

### B-06: Gaps reported by others

**Claim (verbatim).** "Similarly reduced gaps of ∆∗ ≈ 50–60 µeV and 240–360 µeV have also been reported in experiments on graphene–NbSe2 heterostructures [42, 53]." (Results, p. 4)

**Internal evidence.** The paper offers no data for this; it is taken from [42] and [53].

**Literature.** Li et al. report a proximity gap of 0.2 to 0.3 of the 1.2 meV NbSe2 gap in bilayer graphene directly bonded to NbSe2 [C-003]. Moriya et al. report 0.05 to 0.06 meV, detected by Andreev reflection at the lateral junction (abstract only) [C-004].

**Alternatives.** Not applicable.

**Standard practice.** Comparisons should state the location probed (P-10). (P-10)

**Strongest reading.** Other graphene-NbSe2 devices also show induced gaps well below the parent gap.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-004
- **Would settle it:** Saying that 240 to 360 µeV refers to graphene under the contact.
- **Summary:** Values match the sources, but 240 to 360 µeV is three to four times larger and is measured under the contact.

### B-07: Field scale of the gap

**Claim (verbatim).** "The characteristic gap feature is suppressed at an out-of-plane magnetic field of Bc∗ ≃ 8 mT" (Results, p. 4)

**Internal evidence.** Fig. 2e, Fig. 3f and Fig. S6b,d show the low-bias suppression filling in by about 8 mT (±2 mT, from the field steps and the gradual closing). The deposited field axes carry different offsets (about -4 mT and, for the FG2 tunneling map, +9 mT), which the paper does not mention [C-001].

**Literature.** In BLG point contacts with aluminium the proximity features vanish at about 9 to 20 mT, the critical field of the aluminium itself [C-014, C-015]; this is not a benchmark for an orbital scale.

**Alternatives.** Field-induced changes of BLG transport unrelated to superconductivity are unlikely at millitesla fields.

**Standard practice.** Field closure is the expected control (P-4); it is done at FG1 and FG2. (P-4)

**Strongest reading.** The gap at FG1 and FG2 closes near 8 mT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2e, 3f, S6b
- **Summary:** Tunneling and dot data lose the gap between 6 and 10 mT.

### B-08: Orbital dephasing and the Andreev area

**Claim (verbatim).** "this agreement is reasonable and supports an orbital-dephasing interpretation of the gap suppression." (Results, p. 4)

**Internal evidence.** Recomputed: h/2e / 8 mT = 2.07e-15 Wb / 8e-3 T = 0.26 µm², square root 0.51 µm. The paper compares that length with L ≈ 0.3 µm. Compared as areas, W x L ≈ 0.33 µm x 0.3 µm = 0.10 µm², which would put one flux quantum h/2e at about 21 mT.

**Literature.** No source opened in this run fixes the prefactor of this estimate.

**Alternatives.** Flux focusing by the NbSe2 flake, trajectories longer than L, or pair breaking at the NbSe2 edge would all lower the field scale; none is tested.

**Standard practice.** A dependence of Bc on position (FG1 to FG3) would test an area law (P-5). (P-5, P-11)

**Strongest reading.** The field scale is compatible with orbital dephasing to within a factor of a few.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, p. 2
- **Would settle it:** Bc measured at several distances and compared with W times x.
- **Summary:** The estimate is an order-of-magnitude one: the flux area is 2.6 times the geometric channel area.

### B-09: Zero-bias against normal conductance

**Claim (verbatim).** "The reasonable agreement between the model and the experimental data indicates that the observed conductance evolution is consistent with the expected channel-transmission dependence of Andreev reflection." (Results, p. 5)

**Internal evidence.** Fig. 2f and S7 show data near the line from about 0.3 to 1.5 e2/h. S1 states offsets of 0.005 (DC) and 0.1 e2/h (lock-in). The notebook subtracts 0.045 e2/h for this figure and drops the first 45 of 101 gate points [C-001]. Recomputed from the deposited array, Gsn at Gn ≈ 0.15 e2/h is 0.051 with no offset, 0.013 with 0.045 and negative with 0.1; the model gives 0.006. The raw zero-bias minimum is 0.043 e2/h, so 0.045 is set at the measurement floor. Above Gn ≈ 0.5 e2/h the ratio to the model is 1.0 to 1.5 for offsets 0 or 0.045. A notebook comment says the 45 dropped points are noise only; their raw zero-bias values (0.043 to 0.050 e2/h) are indeed at the floor [C-001].

**Literature.** The formula is Beenakker's for spin-degenerate modes [C-005], as used by Kjaergaard et al. with a 2e2/h mode [C-006]. BLG modes are also valley degenerate: BLG point contacts show 4e2/h steps [C-018]. With a 4e2/h mode the model lies about 2 to 5 times below the data above 0.3 e2/h, and further below at lower Gn.

**Alternatives.** A soft gap or parallel conduction (named by the paper) and an offset error are not separated.

**Standard practice.** An independent measurement of the offset, all points, and the mode degeneracy (P-3, P-14, P-17). The degeneracy would be fixed by conductance steps in this channel, which are not shown. (P-3, P-7, P-14, P-17)

**Strongest reading.** Between about 0.5 and 1.5 e2/h the zero-bias conductance tracks a 2e2/h-mode formula to within about 50 %; that degeneracy is not justified for BLG, and the tracking at lower conductance depends on the offset.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2f, S1; C-001; C-018
- **Would settle it:** The offset determined independently (for instance with the channel pinched off) and Fig. 2f replotted with all points and its uncertainty, and the mode degeneracy measured or justified.
- **Summary:** The model assumes a 2e2/h mode without justification for BLG, and below about 0.5 e2/h the agreement depends on an offset of 0.045 e2/h that the paper does not state.

### B-10: Stated offsets

**Claim (verbatim).** "a constant parasitic parallel conductance of ≈ 0.005 e2 /h for DC and ≈ 0.1 e2 /h for lock-in measurements is subtracted in data post processing." (SI S1, p. 11)

**Internal evidence.** Only the statement in S1.

**Literature.** The authors' notebook [C-001] subtracts 0.045 e2/h (Figs. 2b, 2c, 2e, 2f, S7), 0.1 (Fig. 3e zooms and several dot maps), 0.0045 (Figs. S5b, S6c,d) and about 0.0013 (Fig. S5a, as 1/20 MOhm), and none for several other lock-in panels. It also averages neighbouring gate columns for the S5 traces.

**Alternatives.** Offsets may differ between cooldowns or settings; the paper does not say so.

**Standard practice.** Each offset stated per panel with how it was measured (P-3, P-6). (P-3, P-6)

**Strongest reading.** Offsets of various sizes, up to 0.1 e2/h, were subtracted.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: SI S1
- **Would settle it:** A per-panel list of offsets and how each was obtained.
- **Summary:** The deposited code subtracts 0.045 for Fig. 2e,f and other values for other panels, not one value per method.

## Group B summary

- Verdicts: 5 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07
- Registry changes made in this phase: none
