# Scrutiny, group B: methods and samples

### B-01: Powder is alpha alumina

**Check.** The marked alpha reflections are present and the gamma markers sit on flat background at the resolution of the figure. No detection limit is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Summary:** Fig. 1c shows the alpha peaks and no visible peaks at the gamma positions.

### B-02: Porosity from punch descent

**Check.** Eq. (3.6) follows from (3.2)-(3.5) at constant die cross-section. Every porosity history is anchored on one Archimedes value per run with no uncertainty, which is a caveat on absolute porosity at the lowest values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (3.1)-(3.7)
- **Summary:** The algebra is right and the anchor is a measured final porosity.

### B-03: Blank punch correction negligible

**Check.** The blank run is described but not plotted or quantified. The late-dwell rates are small, so the size of the drift matters most there.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.3
- **Would settle it:** Show d0(t) for one dwell, or give its drift rate.
- **Summary:** No blank-run curve is shown.

### B-04: Chord method relations

**Check.** For spheres the mean chord is 2D/3, so D = 1.5<C>. Fig. 12 values equal 2/<C> from Table 5 except the 80 MPa, 1300 C, 120 min point (D-02). The relation of effective to true grain size depends on the assumed shape [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (3.22)-(3.24)
- **Summary:** S/V = 4/<C>, s = 2/<C> and D = 1.5<C> are standard and recompute.

### B-05: Dwell temperature and time

**Check.** The plateaus agree. The pyrometer reads a hole in the punch and no calibration or sample-temperature offset is given (P-3), which is a caveat on absolute temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** Fig. 4 plateaus match the nominal values.

### B-06: Sample list

**Claim (verbatim).** "Eighteen samples of Al2O3 ceramics are obtained at pressures 47 and 80 MPa, temperatures 1300, 1350, and 1400 °C, and dwell times up to 120 min as indicated in Table 1." (Sec. 3.2, Table 1)

**Internal evidence.** Table 1 gives "No samples" for 47 MPa, 1350 C. Table 3 run b is 47 MPa, 1350 C, 120 min with porosity 0.12852 and height 13.98 mm, and Figs. 4b, 5, 6, 13 and 14 use it. Fig. 7 has a row labelled "1350 C 47 MPa" with 15, 30 and 60 min, the dwell set Table 1 gives for 1400 C, 47 MPa, which otherwise has no row. Table 5 has 1400 C, 47 MPa and no 1350 C, 47 MPa column.

**Literature.** None needed.

**Alternatives.** The Fig. 7 row label is probably wrong, and either Table 1 omits run b or run b is mislabelled; the paper does not let a reader tell.

**Standard practice.** One consistent sample list (P-9).

**Strongest reading.** Run b exists as a dataset; the inventory and the Fig. 7 label need correction.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1; Table 3; Fig. 7
- **Would settle it:** A corrected Table 1 and Fig. 7, with the identity of run b confirmed from the press log.
- **Summary:** Table 1 says no samples at 47 MPa/1350 C, yet that run carries data in Table 3 and Figs. 4-6, 13, 14.

## Group B summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04
- Registry changes made in this phase: none
