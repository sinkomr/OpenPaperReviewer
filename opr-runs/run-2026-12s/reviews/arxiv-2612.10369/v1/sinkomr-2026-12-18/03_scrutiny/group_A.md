# Group A: Experimental platform and samples

### A-01: 10-fs XFEL pulses and subcycle time resolution

**Check.** The platform (SACLA BL3, 10 keV, 10 fs, 30 Hz, shot-by-shot arrival-time monitor, timing uncertainty ≈ 20 fs) is a standard one, described in Methods p. 15 and referenced to the facility and diagnostic papers [48]–[50], whose records match. Against a THz period of ≈ 0.59 ps (1.7 THz) a 20-fs jitter after correction is "subcycle" by a factor of about 30. The performance figures are asserted, not shown (no measured jitter histogram), but nothing in the paper's results depends on resolving structure finer than ≈ 0.1 ps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard XFEL pump–probe with stated 10-fs pulses and 20-fs timing, adequate for 0.6-ps features.

### A-02: Arrival-time timing uncertainty

**Check.** Stated in Methods p. 15 with references to the timing-diagnostic papers; performance numbers are given without a measurement in this paper. Plausible for the cited tool; it matters only at the level of ≲ 0.1 ps here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A stated instrument performance of a standard diagnostic, sufficient for the ≈ 0.6-ps features measured.

### A-03: Uniform THz excitation over the X-ray spot

**Check.** Fig. 1d shows the profiles. A 1.9-mm THz spot against a 39-µm X-ray spot (footprint ≈ 75 µm at the 31° grazing angle) means that the lateral variation of the field across the probed region is a fraction of a percent for a smooth profile. The depth dependence of the field inside the crystal is a separate matter (see B-05 and D-05), not covered by this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Spot sizes in Fig. 1d make the lateral field variation across the X-ray spot negligible.

### A-04: Weak satellite peaks near the Bragg peak

**Check.** Fig. 2a has weak shoulder structure and one isolated spike (near φ ≈ 31.378°); the satellites are modest at the noise level. The explanation is hedged ("likely") and rests on [36] and [S1], whose abstract (C-004) describes superlattice diffraction from periodically-poled crystals; the full text was not opened, so the statement that satellites weaken for higher-order reflections (Supp. Note 2) is unverified here. The satellites do not enter any headline number except as scatter in I_Odd and I_Even.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Weak extra structure is visible and the hedged periodic-domain explanation is consistent with the cited work's abstract.

### A-05: Two crystals and cuts

**Check.** Methods p. 14 states a z-cut crystal for X-ray diffraction and an x-cut crystal for all optical and SHG measurements (repeated in Supp. Notes 6 and 9). This fixes the field geometry: in the z-cut crystal the c axis is the surface normal and the THz arrives obliquely, p-polarized; in the x-cut crystal c lies in the plane, with the THz polarized along it. The two experiments therefore do not subject the crystal to the same field for the same free-space amplitude (see issue I-1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Stated in the Methods and repeated in the Supplementary Notes.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05 (B, D, E)
- Registry changes made in this phase: none
