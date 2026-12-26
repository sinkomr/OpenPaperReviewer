# Group F: Exclusion of alternative mechanisms

Re-read before writing: p. 9, SI-3, SI-4.1–4.7 (pp. 24–28), Table 2.

### F-01: Quantum-limit NLMR excluded (B0 ≈ 96 T)

**Claim (verbatim).** "We can exclude this mechanism because even for our lightly doped C6 samples, n > 1018 cm−3 (Table 2), setting B0 outside of the possible experimental range of values. The lowest n3D ≈ 4∗1018 cm2 /Vs is found for C6, which corresponds to B0 ≈ 96 T." (SI-4.1, p. 25)

**Internal evidence.** Recomputed with Eq. S15, B0 = (ħ/e)(2π⁴n²)^(1/3): for n = 4 × 10²⁴ m⁻³, (2π⁴ × 1.6 × 10⁴⁹)^(1/3) ≈ 1.46 × 10¹⁷ m⁻², times ħ/e = 6.58 × 10⁻¹⁶ T m² gives ≈ 96 T, as stated. Table 2 gives 3.2 × 10¹⁸ cm⁻³ for C6, not 4 × 10¹⁸, which gives ≈ 83 T; the units "cm²/Vs" are wrong. The conclusion (B0 ≫ 9 T, so the films are far from the quantum limit) holds either way; multi-valley hole bands would lower B0 somewhat but not to 9 T.

**Literature.** [69] (not read in this run) is the quoted source of the mechanism.

**Strongest reading.** The films are far from the quantum limit at 9 T; the quoted density (and its units) do not match Table 2.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: SI-4.1 p. 25; Table 2 p. 19
- **Would settle it:** the corrected value and units.

### F-02: Current jetting not relevant at µ ≈ 500 cm²/Vs

**Claim (verbatim).** "We expect that current jetting is not relevant for our CGeSn samples where µ is low (thus Bcyc is outside the experimental range) and the geometry is well defined. The highest mobility is measured for C6, where µ ≈ 500cm2 /Vs. This corresponds to Bcyc ≈ 101 T." (SI-4.2, p. 26)

**Internal evidence.** With µ = 0.05 m²/Vs, Bcyc = A/µ = 100–200 T for A = 5–10, and µB ≈ 0.45 at 9 T. The resistivity anisotropy is also small (a few per cent, Fig. 2), and jetting needs a large anisotropy. Thin-film Hall bars with full-width current contacts (Fig. 2b schematic) further limit it. No squeeze or contact-pair test was done (P-21), but none is needed at this mobility.

**Literature.** Liang et al. tie the jetting onset to Bcyc set by mobility, as used here [C-003]; Ong and Liang identify jetting as the main complication in high-mobility samples [C-008].

**Strongest reading.** The claim as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SI-4.2; Table 2; C-003

### F-03: Macroscopic inhomogeneity and percolation excluded

**Claim (verbatim).** "We can exclude this class of mechanisms because our negative magnetoresistance has a monotonic and well behaved dependence on temperature and polar/planar angle dependencies consistent with the chiral anomaly mechanism." (SI-4.3, p. 26)

**Internal evidence.** Resistor-network effects of the silver-chalcogenide kind need high mobility and µm-scale inhomogeneity; at µB < 1 they are implausible, which is a better argument than the one given. The stated reason fails in part: the planar (ϕ) dependence is weak (D-07), and SI-4.3 itself excludes Zeeman/percolation NLMR because it "is expected not to change significantly with angle" — which is what the in-plane NLMR does. The ECV profiles show the doping varies by up to ~5× with depth (Fig. S1c), so the films are not electrically uniform in depth.

**Strongest reading.** High-mobility resistor-network effects are excluded by the low mobility; isotropic disorder-related NLMR (charge-puddle or percolation type) is not excluded.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI-4.3; Fig. 3a; Fig. S1c
- **Would settle it:** the in-plane angular dependence of the NLMR compared with the isotropic expectation of percolation models.

### F-04: Magnetic impurities and Kondo excluded

**Claim (verbatim).** "We can exclude these mechanisms because there are no magnetic elements or detectable magnetic impurities introduced in these samples. Further, these effects do not have any sort of strong angular dependence, unlike the chiral anomaly." (SI-4.4, p. 27)

**Internal evidence.** The precursors contain no magnetic elements (Methods), which makes the mechanism unlikely. No impurity analysis is shown to back "no detectable magnetic impurities". The angular argument is weak for the in-plane data (D-07). The magnitude argument relies on D-05, which fails [C-005].

**Strongest reading.** A magnetic-impurity origin is unlikely given the growth chemistry, not demonstrated absent.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI-4.4; Methods p. 14; C-005
- **Would settle it:** SIMS detection limits for magnetic impurities.

### F-05: Thin-film (2D) weak localization excluded

**Claim (verbatim).** "using upper-bound approximations of the mean free path (l ≈ 9 nm) and phase-coherence length (lϕ ≈ 30 nm) from the full 3D model fitting, we can estimate LT ≈ 16.5 nm, which is far smaller than the sample thickness. Thus, Eq. (S16) do not apply." (SI-4.5, p. 27)

**Internal evidence.** With the definition given, LT = √(2 lin lel) = √(2 × 30 × 9) ≈ 23 nm; 16.5 nm corresponds to √(30 × 9). Either value is ≪ 300 nm, so the 2D limit indeed does not apply, and the films' data show WAL, not WL. Conclusion holds.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: SI-4.5 p. 27
- **Would settle it:** the corrected arithmetic.

### F-06: Impurity-conduction NLMR excluded

**Claim (verbatim).** "our experiment should be well into the regime where negative magnetoresistance due to this phenomenon should decrease with increasing doping concentration. Furthermore, like many of the other mechanisms in this list, there is a relative insensitivity of the effect to angle" (SI-4.6, p. 28)

**Internal evidence.** The NLMR grows from C6 to C12 and saturates at C18 (Fig. 2a, 2d) while doping rises 12×; the paper contrasts this with a decrease expected from [85]–[87]. The expected trend and the critical densities for p-type GeSn are quoted from sources not opened here ([86] full text closed; [85], [87] not read) and are not given as numbers. The angle argument again fails for the in-plane data (D-07). The paper's own NLMR is "relatively insensitive" to the in-plane angle.

**Strongest reading.** Not established from the paper alone; the doping trend argument depends on literature values not quoted.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: SI-4.6; Fig. 3a
- **Would settle it:** the critical densities n1, n2 for p-GeSn with the expected NLMR magnitude at the films' densities.

### F-07: PHE/AMR combination excludes jetting and orbital transport

**Claim (verbatim).** "A more stringent test is provided by the combined evolution of the planar Hall effect (PHE) and anisotropic magnetoresistance (AMR), whose characteristic angular and magnetic field dependence cannot be explained by current inhomogeneity [47–49] or conventional orbital magnetotransport alone" (p. 9)

**Internal evidence.** The paper's own SI-3 says the Eq. 2 angular form arises for any in-plane-anisotropic resistivity and "may originate from anisotropic Fermi surfaces, magnetic interactions, or topological transport effects" (p. 24), and the paper cites [55]–[60] for PHE of orbital origin in non-topological or trivially explained systems. The angular dependence is therefore not specific. The field dependence (B² then ~B) is also generic (D-03).

**Literature.** Liang et al., whose procedure the paper adopts: "the AMR results are not very informative (the same angular pattern is obtained regardless of the microscopic origin of the anisotropy)" [C-003]. Ong and Liang separate odd-in-B anomalous planar Hall signals from even-in-B anisotropy-driven ones [C-008]; the paper analyses only the even part (SI-3).

**Alternatives.** Orbital AMR with an anisotropic Fermi surface, crystalline anisotropy, and the artefacts listed in D-02.

**Strongest reading.** The PHE/AMR measurement adds information on the anisotropy of the in-plane response, but its angular form does not by itself exclude conventional origins.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI-3 p. 24; refs [55]–[60] as cited p. 11; C-003
- **Would settle it:** a quantity specific to the anomaly, such as the dependence on Fermi level relative to the nodes, or an odd-in-B planar Hall signal with the expected Berry-curvature form.

## Group F summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-07 (feeds G-02)
- Registry changes made in this phase: none
