# 03 Scrutiny, group B: Substrate defects and XRT

### B-01: XRT geometry

**Check.** The cited method work reports imaging across the full substrate thickness with g = 020 [C-010]; Fig. 5b shows a dense defect network. The text gives g = 020 and Fig. 5 gives g = 0-20; the Bragg angle 24.1° is consistent with d020 = b/2 (computed 24.1°).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; C-010
- **Summary:** Borrmann-geometry XRT images defects through the thickness, as the cited method work reports.

### B-02: No one-to-one correspondence with substrate defects

**Claim (verbatim).** "Careful alignment of surface images with transmission X-ray topographs revealed no one-to-one correspondence between GSDs and substrate defects, providing no evidence that substrate dislocations serve as their nucleation sites." (Abstract; Sec. III.B, pp. 12-13; Fig. 5)

**Internal evidence.** Fig. 5b-e: one strip, one highlighted region. The defect network is so dense that a 1.4 mm circle (5d) holds tens of lines and a dark cluster, while GSDs are of order 100 µm apart in Fig. 5e. No registration method or accuracy, no dislocation density, no count of GSDs tested, no chance-coincidence estimate (P-4, P-14). The end of each groove where it starts is never identified.

**Literature.** Refs 32 and 33 tie pits to substrate dislocations or clusters [C-003, C-002]; a 2022 study ties line-shaped grooves to near-surface dislocation networks [C-009].

**Alternatives.** A subset of GSDs could start at dislocations and run millimetres downstream; a by-eye comparison over a dense field would not show it. A dense dislocation field also makes a chance overlap likely, so neither presence nor absence is informative without statistics.

**Standard practice.** Fiducial-based registration, list of initiation points, defect density around them against random points.

**Strongest reading.** No visually evident one-to-one match was found on the strip examined; a substrate origin for some or all GSDs is not excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; paper: Sec. III.B; C-002; C-003
- **Would settle it:** Register the initiation ends of many GSDs to XRT and compare defect incidence there with random positions.
- **Summary:** No obvious match is visible, but the test has unquantified sensitivity and does not identify where GSDs start.

### B-03: No defect contrast beneath GSDs

**Claim (verbatim).** "In the enlarged region, no distinct defect-related XRT contrast was detected directly beneath the GSDs or at their terminals" (Sec. III.B, p. 13; Figs. 5d,e)

**Internal evidence.** Fig. 5d, enlarged from the 300 dpi render, shows tens of dark line contrasts and a dense dark patch inside the circle whose laser image (5e) holds more than ten grooves spread over it. Grooves running across that field necessarily pass over some of these lines.

**Authors' best reply.** Sec. III.B (p. 13) says numerous line contrasts are present but none corresponds one to one with a GSD, so the sentence may mean that no contrast belongs to a groove. That does not make the sentence as written agree with Fig. 5d; it restates B-02.

**Alternatives.** The authors may mean that no contrast follows a particular groove or sits exactly at a groove end. That is a different and unquantified statement, covered by B-02; no overlay is shown that would let a reader check "directly beneath".

**Strongest reading.** No contrast specifically tracing the grooves was recognised.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d,e
- **Would settle it:** An overlay of groove outlines on the topograph with the registration error stated.
- **Summary:** The cited panel shows many distinct dislocation lines and a dense cluster in the region the GSDs cross.

### B-04: Surface features from growth

**Claim (verbatim).** "Instead, the XRT results indicate that GSDs are primarily surface morphological features produced during epitaxial growth." (Sec. III.B, p. 13)

**Check.** That the grooves are growth facets is shown by SEM (A-02). The XRT comparison adds only that no evident match was seen (B-02, B-03), which does not separate growth-only initiation from seeding by substrate defects.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; paper: Sec. III.B
- **Would settle it:** Same test as B-02.
- **Summary:** Grooves are growth-surface features; the XRT null cannot say whether substrate defects seed them.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
