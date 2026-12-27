# Scrutiny, group A: Electronic structure, setup and theory benchmarks

### A-01: DFT gap

**Claim (verbatim).** "predicts an indirect band gap (Eg) of 1.2 eV as shown in Figure 1b, similar to measured and reported values" (p.4, Fig. 1b)

**Internal evidence.** Fig. 1c shows a gap between about -0.75 and 0.5 eV, consistent with 1.2-1.3 eV.

**Literature.** Zhong et al. report an electronic gap of 1.58 eV and indirect optical gap 1.48 eV [C-006]. Shih and Berkelbach obtain about 1.1 eV with PBE and state that measurements and hybrid functionals suggest about 1.6 eV [C-004].

**Alternatives.** None needed: PBE underestimating gaps accounts for the difference.

**Standard practice.** A comparison with a measured value states both numbers (P-16). Checklist: P-17.

**Strongest reading.** PBE gives an indirect gap near 1.2 eV, below the measured value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.4; C-006; C-004
- **Would settle it:** State the measured gap next to the computed one.
- **Summary:** The PBE gap of 1.2 eV is about 0.4 eV below the measured 1.58 eV, so it is not similar.

### A-02: Orbital character

**Claim (verbatim).** "The CBs are predominantly composed of Re 6d orbitals, while the VBs are hybridized with Re 6d and Se 4p orbitals." (Fig. 1 caption, p.3)

**Internal evidence.** Fig. 1b,c show the projections. Rhenium has the configuration [Xe] 4f14 5d5 6s2, so the label 6d (used in the caption, legend and p.4) is wrong.

**Literature.** Basic electron configuration; no outside source relied on.

**Alternatives.** A typographical slip is the likely reading.

**Standard practice.** Correct orbital labels. Checklist: P-15.

**Strongest reading.** CBs are mainly Re d; VBs mix Re d and Se 4p.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1b, Fig. 1 caption
- **Would settle it:** Relabel as Re 5d.
- **Summary:** The computed hybridization is shown, but rhenium valence d states are 5d, not 6d.

### A-03: Ground-state benchmark

**Claim (verbatim).** "As shown in Figure S3, the BSE calculated ground state agrees well with the measured ground state reflectivity of the sample." (SI Note 4.B, p.18, Fig. S3)

**Internal evidence.** Re edge (S3a): the main dip near 44.9 eV is reproduced in position, though the theory dip is about twice as deep. Se edge (S3b): experiment has a broad dip near 54.8 eV, rises to a maximum near 57.7 eV (0.889) and falls to about 0.874 at 60 eV; theory has its minimum at 55.2 eV and stays flat near 0.892 from 58 to 60 eV. The difference at 60 eV (about 0.018) is as large as the whole depth of the feature.

**Literature.** No outside source needed.

**Alternatives.** A non-resonant background or second-order harmonic structure could explain part of the difference; the paper discusses neither.

**Standard practice.** The ground state is the benchmark for the excited-state calculation (P-24). Checklist: P-17, P-24.

**Strongest reading.** The calculation reproduces the approximate position of the Re feature and the low-energy side of the Se feature.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S3b
- **Would settle it:** Show the comparison with background treatment over 55-62 eV and quantify the residual.
- **Summary:** At the Se edge theory and experiment diverge above 56 eV, the range used for all Se assignments.

### A-04: Carrier density

**Claim (verbatim).** "The excitation fluence used in transient XUV experiments was ~9 mJ/cm2, resulting in an excited carrier density of ~4.1 × 1021 cm-3." (p.4; SI Note 2)

**Internal evidence.** 9 mJ/cm2 at 3.1 eV is 1.8e16 photons/cm2. The stated density needs an absorbed depth of 1.8e16 / 4.1e21 cm = 44 nm with no reflection loss. The unit cell (6.67 A)^3 = 3.0e-22 cm3 holds one Re6Se8Cl2 unit, so the density is about 1.2 electron-hole pairs per cluster.

**Literature.** The abstract of the cited Zhong paper gives no absorption coefficient [C-006]; the full text was not read.

**Alternatives.** None.

**Standard practice.** Give the optical constants used (P-16). Checklist: P-14, P-16, P-25.

**Strongest reading.** The fluence is stated; the density is plausible in order of magnitude only.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4; SI p.16; C-006
- **Would settle it:** State penetration depth and reflectivity at 400 nm.
- **Summary:** No absorption depth, reflectivity or spot size is given, so the density cannot be recomputed.

### A-05: Simultaneous edges

**Check.** A 40-62 eV continuum covers both edges, and both transient maps are shown with signals well above their pre-pump level.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 3a
- **Summary:** A broadband HHG continuum covering both edges is shown.

### A-06: Spin-orbit spacing vs S3

**Claim (verbatim).** "The ~1 eV spacing of the spin-orbit transitions is consistent with our measured and BSE calculated ground-state core-level absorption spectra shown in Figure S3" (p.8)

**Internal evidence.** The experimental Se curve in S3b is a broad dip and a broad maximum with no identified pair of features 1 eV apart; theory shows only small shoulders.

**Literature.** The approximate size of the Se 3d splitting is textbook core-level physics; no source for its value was opened.

**Alternatives.** None.

**Standard practice.** Mark the two components on the figure. Checklist: P-17, P-24.

**Strongest reading.** The data do not conflict with a splitting near 1 eV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3b
- **Would settle it:** Fit the static edge with a spin-orbit doublet.
- **Summary:** Fig. S3b shows no resolved doublet from which a 1 eV spacing can be read.

### A-07: Citation for Se 3d splitting

**Claim (verbatim).** "The Se M4,5 edge consists of core-to-valence transitions from two spin-orbit separated Se 3 core levels, 3d3/2 and 3d5/2, with ~ 1 eV energy spacing.36" (p.8)

**Internal evidence.** Fig. 3 uses a spacing of 1.0 eV.

**Literature.** Clancy et al. report L-edge absorption of Ir-based 5d compounds [C-002]; the preprint contains no Se 3d value.

**Alternatives.** A wrong entry in the reference list.

**Standard practice.** Cite a core-level binding-energy table. Checklist: P-16.

**Strongest reading.** Se 3d is spin-orbit split by about 1 eV (established), but the cited work does not show it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Replace the reference.
- **Summary:** The doublet exists, but reference 36 studies iridium compounds and says nothing about Se 3d levels.

## Group A summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
