# Group D: Outcome of the workflow and significance

### D-01: iterative optimization

**Claim (verbatim).** "Iterative optimization within this workflow further improves junction and device performance" (Abstract)

**Internal evidence.** No iteration is described anywhere: no variable optimized, no order of fabrication, no before-and-after data. D1-D5, J1-J3 and S1-S5 carry no generation labels. Elsewhere the idea appears only as assertion: "progressively optimize" (p. 2) and "Progressive refinement" (Conclusions, p. 6).

**Literature.** Not applicable.

**Alternatives.** Differences among S1-S5 could be ordinary device spread; choosing the best of five is not improvement.

**Standard practice.** Data against iteration number and a non-selected control (P-5).

**Strongest reading.** Devices differ, and one (S1) is quieter than the others.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Methods, Results, Figs. 3-4 (no iteration data)
- **Would settle it:** performance of successive fabrication rounds with what was changed, and unselected controls.
- **Summary:** No data or description of any iteration is given.

### D-02: refinement yields high-quality junctions

**Claim (verbatim).** "Progressive refinement of junction quality within this workflow ultimately yields high-quality Josephson junctions and low-noise HTS SQUIDs." (Conclusions)

**Internal evidence.** No refinement series (D-01). No criterion for "high-quality" is given. The best junction has IcRn of 63 uV (about 72 uV from the curves).

**Literature.** Comparable bicrystal YBCO junctions at about 78 K give 95-139 uV [C-001].

**Defence.** The Methods (pp. 2-3) say junctions and dc SQUIDs were fabricated after AFM inspection and marking, and Fig. 4d shows one SQUID with a low white level. So a narrower statement stands: the workflow was used to make junctions and at least one low-noise SQUID. That refinement produced them, or that the junctions are high-quality, is not shown.

**Alternatives.** The low-noise result may owe to SQUID and pickup design, not site selection.

**Standard practice.** As D-01; quality by IcRn and noise against published values (P-10).

**Strongest reading.** Within the workflow as described, a SQUID with low white noise (C-05) was made. That selection or refinement caused this is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Blocked by:** D-01
- **Confidence:** High
- **Basis:** paper: Methods pp. 2-3, Figs. 3-4d; C-001
- **Would settle it:** a selected-against-random comparison on one chip.
- **Summary:** A low-noise SQUID was made within the workflow; no refinement is shown and junction IcRn is below published values.

### D-03: selection and transfer into fabrication

**Claim (verbatim).** "this information enables preferred grain-boundary regions to be selected and transferred directly into subsequent device fabrication" (Conclusions)

**Internal evidence.** A mark is shown (Fig. 2c) and a schematic (Fig. 1c). No image of a patterned junction at a marked site, no registration error, no statement of which devices used marks.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Overlay of the pre-patterning AFM image on the finished device with a registration tolerance.

**Strongest reading.** An AFM mark could serve as an alignment fiducial. Fig. 3's plot of transport against width implies junctions were placed at measured sites, but the paper shows no check.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1c, 2c, p. 4
- **Would settle it:** post-fabrication images showing junctions at marked sites, with placement errors.
- **Summary:** The mark is shown; accurate transfer to a device is not.

### D-04: asymmetry, consistency, yield

**Claim (verbatim).** "This preselection increases the likelihood that both junctions are formed within a favorable parameter range, thereby reducing junction asymmetry and improving device consistency and yield." (p. 5)

**Internal evidence.** No asymmetry, yield or consistency figure for selected or unselected devices. The two junctions of a SQUID are never measured separately.

**Literature.** None.

**Alternatives.** Variation on scales smaller than the SQUID's junction spacing would not be removed by choosing a region.

**Standard practice.** Yield and asymmetry statistics with and without selection (P-5).

**Strongest reading.** An expectation that follows if B-04 generalizes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-04
- **Basis:** paper: p. 5
- **Would settle it:** yield and Ic asymmetry for selected and random placement.
- **Summary:** No yield or asymmetry data.

### D-05: route to scalable, uniform manufacturing

**Claim (verbatim).** "providing a route towards scalable manufacturing of low-noise HTS SQUIDs with high uniformity" (Abstract)

**Internal evidence.** The five SQUIDs spread from about 7 to 30 uPhi0/rtHz at 1 kHz under AC bias, about 4 times; no uniformity or throughput data. The automation steps are proposals (p. 5).

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Population statistics on one wafer.

**Strongest reading.** AFM pre-screening is a proposed step that a five-junction correlation motivates.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-04, D-03
- **Basis:** paper: Figs. 3, 4d
- **Would settle it:** spread of Ic and noise over many selected and unselected devices.
- **Summary:** A plausible proposal; uniformity and scalability are not demonstrated.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
