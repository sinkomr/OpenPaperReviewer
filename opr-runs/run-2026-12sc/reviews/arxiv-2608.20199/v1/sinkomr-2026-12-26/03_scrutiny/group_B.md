# Group B: detection of interstitial oxygen

### B-01: direct imaging of oxygen dopants

**Claim (verbatim).** "we use multislice electron ptychography to directly image oxygen dopants in a Sr2CuO3+δ film." (abstract)

**Internal evidence.** Fig. 1b,c and Fig. 3c–e show weak phase contrast at midpoints between some adjacent Cu/O columns, confined to part of the depth. The 3e features are visible above their surroundings; the depth profiles in 1c, 3d and 3e also contain background blobs of comparable size. No noise level, threshold or false-positive rate is given.

**Literature.** MEP has resolved single interstitial atoms of a heavy element (Tm) in an oxide with about 2.6 nm depth resolution [C-003]; oxygen is a much weaker scatterer. Slice-to-slice phase offsets need normalization before slices are compared [C-002].

**Alternatives.** Reconstruction noise (simulations in Fig. 2 show Oi ≥ 1 above a flat zero site, but their dose is not stated); FIB or beam damage (near-surface atoms excluded; no repeat scan); chain oxygen of rotated domains (see B-02): that would still be oxygen, but not a dopant.

**Standard practice.** A region or host where Oi should be absent, a stated threshold, and a false-positive rate at the experimental dose and thickness (P-6, P-24) are not shown. The images at the key sites are reconstructions; no independent signal is offered (P-13).

**Strongest reading.** MEP shows localized extra phase contrast, plausibly oxygen, at some equatorial midpoints of the film, strongest at the expanded first-layer sites.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1b,c, 3c–e; C-002, C-003
- **Would settle it:** the detection threshold and false-positive rate measured on simulations at the experimental dose, thickness and dz, applied also to a region where no Oi is expected.
- **Summary:** Weak midpoint contrast is shown; its identification as dopant atoms lacks a noise threshold and control.

### B-02: interstitial sites

**Claim (verbatim).** "We observe oxygen dopants at interstitial sites between the Cu-O chains" (abstract)

**Internal evidence.** The sites are lateral midpoints between Cu/O columns, which is also one of the selection criteria (p.4). The sites with the strongest signal have Cu–Cu spacing near 3.9 Å (p.4), equal within 0.03 Å to the paper's longer lattice constant of 3.928 Å (called a on p.4 and b in Fig. 3b), the Cu–Cu repeat along a chain.

**Literature.** Orthorhombic Ba2-xSrxCuO3+δ on SrTiO3, the same chain structure, forms twin domains with chain directions at 90° [C-001].

**Alternatives.** A nanodomain rotated by 90° has its chains along x. In projection it would show oxygen exactly at the midpoint between Cu columns, Cu–Cu spacing near 3.93 Å, several O along the depth of the domain, and Cu shifts at its ends: the signature reported for the clusters. A thin rotated segment inside a 20 nm column would also shift the projected spacing only slightly, so it is not excluded for the 3.5–3.6 Å sites either. The paper raises a related scenario (oxygen with nearby vacancies forming sub-nanometre twins, p.5) and states that depth resolution cannot yet distinguish it. The abstract and summary do not carry that caveat.

**Standard practice.** The alternative should be tested by measurement (P-8, P-27): a second zone axis, or a simulation of a rotated segment compared with an interstitial cluster.

**Strongest reading.** Oxygen-like contrast occurs at equatorial midpoints that are vacant in ideal Sr2CuO3 viewed end-on. Whether these are added interstitial oxygen or chain oxygen of rotated segments is open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.4–5, Fig. 3; C-001
- **Would settle it:** simulated MEP of a 90°-rotated segment versus an interstitial cluster at the experimental conditions, or imaging that sees chain direction (plan view).
- **Summary:** Rotated chain domains would give the same contrast and are not excluded.

### B-03: lateral displacements near Oi

**Claim (verbatim).** "the presence of Oi is accompanied by lateral displacements of the neighboring Cu/O columns." (p.2)

**Internal evidence.** Fig. 1c and 3e show bent Cu/O streaks next to the Oi features. In Fig. 1c all five streaks are wavy, including the outer two that border no labelled Oi. No displacement is measured against depth.

**Literature.** Not needed.

**Alternatives.** Scan distortion, specimen tilt, reconstruction noise or nearby dislocation strain also bend columns.

**Standard practice.** Displacement versus depth, at Oi and Oi-free columns, with uncertainty (P-21).

**Strongest reading.** Expanded Cu–Cu spacing occurs at the strong Oi sites; the depth-resolved link is illustrated, not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, Fig. 3c–e
- **Would settle it:** Cu position versus depth for columns with and without Oi.
- **Summary:** Waviness also appears away from Oi and is not quantified.

### B-04: identification criteria

**Claim (verbatim).** "We identify Oi with three criteria [35]" (p.3–4)

**Internal evidence.** The criteria are qualitative: above noise, a minimum lateral and depth size, near the midpoint. No threshold, size or tolerance is given; details are in the Supplemental Material.

**Literature.** [35] was not opened beyond its record [C-007]. Slice-dependent background handling is discussed in [36] [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Numerical thresholds and the number of candidates rejected (P-7, P-22, P-25).

**Strongest reading.** Three selection rules were applied; their values cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.3–4; missing Supplemental Material
- **Would settle it:** the numerical thresholds and the list of accepted and rejected candidates.
- **Summary:** Thresholds are not in the available material.

### B-05: minimum detectable count

**Claim (verbatim).** "our MEP experimental results reveal that the minimum detectable Oi signal corresponds to two interstitials per column." (p.5)

**Internal evidence.** Fig. 3b plots many sites between 1.2 and 1.9 Oi (6 Å and 8 Å reconstructions; read ± 0.05), and p.4 says the unit cells host "typically between 1 and 3". Experimental data without known ground truth also cannot by themselves establish a detection limit.

**Literature.** Detectability depends on dose and is established by simulation [C-002].

**Alternatives.** "Two" may refer to one dz or to a calibration scale error; neither is stated.

**Standard practice.** False-positive and false-negative rates versus count at the experimental dose (P-24).

**Strongest reading.** Small counts near the limit are uncertain. The authors' clusters of about 3–5 O (p.4, Fig. 3e) lie above the stated limit, and p.5 already allows that single Oi may be missed, so the cluster findings do not turn on the exact value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b; p.4 ("between 1 and 3"); p.5
- **Would settle it:** a detection-probability curve versus Oi count, and removal or flagging of sites below it.
- **Summary:** The paper plots detections below its own stated minimum.

### B-06: dose chosen to avoid modification

**Claim (verbatim).** "we used a moderate dose of 1.2 × 10^5 electrons/Å^2 to avoid significant modifications to the Sr2CuO3+δ film." (p.5)

**Internal evidence.** The dose is stated. No before/after image, dose series or repeat scan is shown.

**Literature.** Ref. [36] notes that high doses can change the sample [C-002].

**Alternatives.** Beam-driven oxygen motion toward strained sites cannot be excluded from one acquisition.

**Standard practice.** A repeat acquisition or dose series (P-8).

**Strongest reading.** The stated dose was used.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.5
- **Would settle it:** two successive scans of one area showing the same Oi sites.
- **Summary:** Absence of beam modification is not shown.

### B-07: dose needed for one Oi

**Check.** The statement rests on Figure S3, which was not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** missing Figure S3
- **Would settle it:** Figure S3.
- **Summary:** The supporting simulation is in unavailable supplementary material.

## Group B summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
