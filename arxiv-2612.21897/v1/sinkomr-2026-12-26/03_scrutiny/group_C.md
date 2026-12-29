# Group C

### C-01: Exciton and trion assignment

**Check.** The paper's peaks at 1.65 and 1.62 eV, with ≈30 meV splitting, agree with the gate-resolved MoSe2 assignment (1.659 and 1.627 eV) [C-002] and with [C-013].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b; C-002, C-013
- **Summary:** Standard assignment, splitting matches.

### C-02: Interference changes PL intensity

**Check.** The cited study attributes within-sample intensity variation mostly to hBN-thickness interference [C-001]. A factor above ten was not located in its text; the WAF spots here span about ninefold (≈1200–11000).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. 3c
- **Summary:** Cited work supports strong interference dependence.

### C-03: PL ordering of the methods

**Claim (verbatim).** "The weakest PL is for the unannealed and open-annealed samples, and it is higher when confinement in annealing gets tighter. The highest PL intensity was obtained by WAF annealing" (Sec. 4.1, Fig. 3c)

**Internal evidence.** Fig. 3c means AG 334, OA 462, LV 1069, CSA 4168, WAF 6187; the ordering matches the text. Spot values for CSA do not overlap OA or LV.

**Literature.** Interference makes intensity depend strongly on the flake [C-001]; the spots are not corrected for it here.

**Alternatives.** Different flakes on each piece; different coverage. These can give factors of several, comparable to the LV/OA and WAF/CSA ratios (2.3 and 1.5).

**Standard practice.** Interference and coverage correction (P-17) and replicate pieces (P-15) are absent; needed for quantitative ratios, not for the CSA-over-open ratio of about nine.

**Strongest reading.** The reported ordering of mean values for these five pieces.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Summary:** Ordering is what the figure shows for the pieces measured.

### C-04: Annealing and Se vapour both instrumental

**Check.** Open annealing (mean 462) and as grown (334) overlap in Fig. 3c, so annealing alone is not shown to raise PL; the rise appears when Se is confined or supplied.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** Replicates of as-grown and open-annealed pieces with interference correction.
- **Summary:** Se supply or confinement matters; annealing alone is not shown to.

### C-05: CSA improves on unannealed and vacuum-annealed

**Check.** Intensity: CSA/AG ≈12, CSA/OA ≈9, CSA/LV ≈3.9. Linewidth: CSA 15.7 meV beats AG 22.0 and OA 21.8 but not LV 13.5 meV, which is also a vacuum anneal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d
- **Would settle it:** Replicate LV and CSA pieces.
- **Summary:** Intensity improves over all; linewidth does not improve over crucible annealing.

### C-06: CSA quality comparable to in situ annealing

**Claim (verbatim).** "CSA method achieves structural and optical quality comparable to previously used in situ annealing" (Sec. 6; Sec. 1)

**Internal evidence.** Fig. 3: CSA/WAF mean intensity 4168/6187 = 0.67; FWHM 15.7/10.3 = 1.52; narrowest CSA spot ≈14 meV against ≈7 meV for WAF. Sec. 4.1 says CSA "has not yet reached the performance" of WAF and Sec. 5 says linewidths are still broader; the Conclusions say "comparable". In the second series one CSA piece averages 12605, above the WAF 6187, but from a different series whose acquisition conditions are not stated.

**Literature.** The paper says its WAF sample is similar to the MBE MoSe2 on hBN reported in [26]; the abstract read does not give the anneal recipe, so this is not checked [C-012].

**Alternatives.** Intensity differences of this size are within interference and piece-to-piece variation; the linewidth gap is not explained by interference and persists.

**Standard practice.** One piece per condition, five spots, no uncertainty (P-13, P-15).

**Strongest reading.** CSA reaches intensities of the same order as WAF; its linewidths in the direct comparison are about 1.5 times broader. Island size in the one AFM image is at least as large.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d; paper: Sec. 4.1
- **Would settle it:** Replicate CSA and WAF pieces from one growth, measured in one run with interference correction.
- **Summary:** Same order of intensity, but linewidths about 1.5 times broader in the direct comparison.

### C-07: Trion strength shows crystalline quality

**Claim (verbatim).** "the robust trion emission from the CSA sample indicates a higher degree of crystalline quality, readily comparable to the WAF." (Sec. 5, Fig. 3b)

**Internal evidence.** Fig. 3b4: CSA trion (≈7900) exceeds neutral exciton (≈5200); WAF about equal. But the CSA 800 °C spectrum in Fig. 4a3 has the neutral peak above the trion (≈2.3×10⁴ against ≈2.1×10⁴ raw), so the ordering is not reproduced.

**Literature.** Trion versus neutral weight is set by free-carrier density: gating converts one into the other at roughly constant total [C-002]. The group's earlier study attributes the ratio to intrinsic doping and reports it rising with air exposure [C-001]. [C-003] relates trion quantum yield to defect density (abstract), not the ratio at unknown doping.

**Alternatives.** Doping from air exposure (CSA pieces leave vacuum; so do all pieces before PL, by differing histories), substrate charge, or laser-induced carriers. Nothing excludes them.

**Standard practice.** Gated or doping-controlled measurement, or lifetime/yield (P-18).

**Strongest reading.** CSA and WAF pieces both show strong, resolved trion lines.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002; C-001; paper: Fig. 4a3
- **Would settle it:** Time-resolved PL or quantum yield at controlled doping, on several spots.
- **Summary:** Trion weight tracks doping; it is not by itself a defect measure.

### C-08: PL intensity indicates vacancy density

**Claim (verbatim).** "PL intensity serves as a strong indicator of the density of chalcogen vacancies within the crystal structure" (Sec. 3)

**Internal evidence.** Used as the only defect measure in the paper.

**Literature.** Selenization of Se-deficient MoSe2 partly recovers PL [C-004] (CVD crystals, SiO2, room temperature; qualitative).

**Alternatives.** Here intensity also depends on interference [C-001], coverage, doping and other non-radiative channels (boundaries, particles).

**Standard practice.** A calibration against an independent vacancy measure would be needed for quantitative use (P-19).

**Strongest reading.** PL intensity can indicate defect changes when photonic environment and coverage are controlled.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-001; paper: Sec. 4.1
- **Would settle it:** Vacancy density by STM/STEM on pieces with known PL.
- **Summary:** Qualitative proxy only, and confounded here.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see registry
- Registry changes made in this phase: none
