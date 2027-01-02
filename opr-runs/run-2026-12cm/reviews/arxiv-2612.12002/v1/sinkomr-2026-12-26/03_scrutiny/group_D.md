# Group D: AFM/MFM analysis

### D-01: Topography correlates with MFM contrast

**Claim (verbatim).** "reveals a clear correlation between the local topography and the MFM contrast." (Sec. III.D, p.5; Fig. 6)

**Internal evidence.** r = 0.26(7), 0.0(1), 0.5(1), 0.45(3). Fig. 6 (x = 0, 0.28) shows visibly similar blobs. For x = 0.22 there is no correlation. The shift-maximized value (0.28(9)) is a maximum over many offsets and is positive even for unrelated smooth images, so it needs a null distribution.

**Alternatives.** Topographic crosstalk into the lift-mode signal [C-011]; chance alignment of smooth fields with few independent features per frame.

**Standard practice.** Tip-magnetization reversal or non-magnetic tip, and shuffled or rotated-image nulls (P-11).

**Strongest reading.** Moderate correlation in some films (x = 0.28, 0.65), none at x = 0.22.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.D, r values; Fig. 6
- **Would settle it:** Repeat with reversed tip magnetization; compare r with rotated-image nulls.
- **Summary:** r is 0.0 to 0.5 by composition, with no null test or crosstalk control.

### D-02: Domain size set by mound size

**Check.** For x = 0.22 the text gives mounds of about 100-160 nm (Fig. 2b); the MFM domains in Fig. 4b are of order 0.5 um in a 10 um frame (read by eye, factor of 1.5 uncertainty), and r = 0. The similarity in Fig. 6 (x = 0, 0.28) is between two images whose fine structure has been smoothed to the same scale; no size statistics are given. Similar size would not show cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. 4b, Sec. III.B
- **Would settle it:** Autocorrelation lengths of AFM and MFM for all films, with raw images.
- **Summary:** SEM mounds of 100-160 nm are several times smaller than the MFM domains at x = 0.22.

### D-03: Domain boundaries form at mound tops

**Check.** No boundary positions, shift vectors or statistics are reported. A lateral shift could also come from instrument offset between passes or tip geometry. The paper does not show that the shift length equals a mound radius.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III.D
- **Would settle it:** Extract wall positions from MFM and report their height distribution against a random-position null.
- **Summary:** An offset that raises r does not locate domain boundaries, and MFM-AFM registration is not shown.

### D-04: Mounds actively pin domain walls at peak tops

**Claim (verbatim).** "demonstrates that surface mounded features actively pin magnetic domain boundaries at peak tops." (Abstract (end); conclusion)

**Internal evidence.** Static AFM/MFM pairs and relaxed simulated states. No domain wall is moved by field or current, and no depinning field or repeat imaging is reported.

**Alternatives.** Static correlation from crosstalk, thickness variation or chance.

**Standard practice.** Imaging the same area across a field sequence (P-11).

**Reply considered.** The paper offers r up to 0.5 and simulated stripe junctions at mound tops (Fig. 7c). Neither moves a wall, and the simulation inputs are unsupported (E-01), so the reply does not establish pinning.

**Strongest reading.** Some films show moderate static correlation between height and MFM signal (D-01); this is a correlation, not pinning.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III.D, no field-dependent imaging
- **Would settle it:** In-field MFM of one area showing walls held at the same mound tops through a field sweep.
- **Summary:** One static image per film cannot show pinning; the simulations do not supply it.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
