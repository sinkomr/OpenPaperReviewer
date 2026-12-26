### A-01: cooling rate

**Check.** Table S1 slice spans divided by 20 min give about 0.75 K/min near 300 K (284.76–299.80 K), 0.57 near 279 K and 0.39 near 97 K, rising below 57 K. This matches the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The slice temperature spans reproduce the stated cooling rates.

### A-02: consistent model

**Check.** Asserted; SM Sec. V and Tables S6–S7 give one set of ranges and exclusions per series. Which parameters were held fixed along a series is not stated, and no refinement files are supplied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Stated ranges and exclusions are consistent per series; refinement files are not supplied.

### A-03: compare within a series

**Check.** Fig. 3 shows offsets between BS Rietveld, BS Le Bail and SE Le Bail of up to about 0.0017 Å in c, while the shapes of a, b and β agree. Comparing within a series is the right choice.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The offsets are visible in Fig. 3 and the choice follows from them.

### A-04: Fig. 2 reference values for MgReO4

**Claim (verbatim).** "7K a = 4.6777 Å b = 5.5766 Å c = 5.0120 Å β = 91.8828°" (Fig. 2a label)

**Internal evidence.** The caption says all changes are referenced to the 7 K high-statistics (HS) refinement. The HS point at 7 K in Fig. 3, read from the vector drawing, is a = 4.67746, b = 5.57641, c = 5.01176 Å, β = 91.8834°. The label values equal the 6.8 K time-sliced point (4.67766, 5.57656, 5.01201 Å, 91.8828°). The ZnReO4 labels agree with the HS values.

**Literature.** Table S1 of Ref. [8] gives 4.67746(7), 5.57642(9), 5.01176(7) Å, 91.8834(13)° for MgReO4 at 7 K [C-001].

**Alternatives.** Rounding does not explain it: 5.01176 rounds to 5.0118, not 5.0120. The plotted curves do use the HS values (the HS square sits at 0 and the slice at 6.8 K slightly above).

**Standard practice.** A printed reference value should be the one used (P-3, P-9).

**Strongest reading.** The plotted changes are referenced to the HS values; the MgReO4 labels print the time-slice values.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. 3, SM Sec. IV; C-001
- **Would settle it:** Replace the four MgReO4 label numbers with the values of Ref. [8] Table S1.
- **Summary:** The printed MgReO4 reference values are those of the 6.8 K time slice, not of the cited 7 K refinement.

### A-05: Fig. S4 referencing

**Claim (verbatim).** "Each series is referenced to its own low-temperature value." (Fig. S4 caption)

**Internal evidence.** The static HS series has its own 7 K point, so it should sit at 0 there. In Fig. S4 it sits at about −0.005 % in c, −0.004 % in a and −0.003 % in b. These equal the offsets of the HS 7 K values from the 6.8 K time slice: (5.01176 − 5.01201)/5.012 = −0.0050 %.

**Literature.** No outside source needed beyond the values in A-04.

**Alternatives.** A reference temperature other than 7 K for the static series is excluded: its first point is at 7 K.

**Standard practice.** Caption and plot should describe the same normalisation (P-9).

**Strongest reading.** The Le Bail and time-sliced series are self-referenced; the static series is referenced to the time-sliced value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. S4, Fig. 3
- **Would settle it:** State the reference used for the static points.
- **Summary:** The static points in Fig. S4 are referenced to the time-sliced value, not their own.

### A-06: static data as a cross-check

**Claim (verbatim).** "The static high-statistics measurements also follow the overall lattice trends. … these measurements provide an additional check on the structural model and overall lattice evolution." (III.C)

**Internal evidence.** MgReO4 static points exist at 7, 50, 95, 120 and 300 K (Fig. 3). None lies between 120 and 300 K, where the plateau and minimum are. Their c values are lower than the time slices at the same temperature by 2.3–2.6×10⁻⁴ Å at all four low temperatures, more than the 1.75×10⁻⁴ Å dip; the offset is steady, so it does not by itself affect a trend within one series.

**Literature.** Not applicable.

**Alternatives.** Agreement of end points and low temperatures is expected whether or not the intermediate anomaly is real.

**Standard practice.** A static measurement at about 200, 250 and 280 K would test the anomaly (P-14). The paper calls the static data a qualitative check.

**Strongest reading.** The static data confirm the low-temperature slopes and the end-to-end change, not the 200–280 K anomaly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: III.C, Fig. 3, Table S5
- **Would settle it:** Static high-statistics patterns at about 200, 250 and 280 K.
- **Summary:** No static point falls between 120 and 300 K, so the anomaly itself is not cross-checked.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
