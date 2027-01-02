# Phase 3: Group D (Electronic structure)

### D-01: ARPES shows flat and dispersive bands

**Claim (verbatim).** "Angle-resolved photoemission spectroscopy (ARPES) on Yb0.48 Co3 Ge2.95 Sn0.05 shows both dispersive and flat bands (Fig. 4a,b)." (§3.5, Fig. 4a,b)

**Check.** Flat features near 0.5 and 0.9 eV binding energy and a dispersion reaching about 1.7 eV are visible. Nothing at the Fermi level is resolved, and the momentum axis has no numbers.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b
- **Summary:** Fig. 4b shows flat features and a V-shaped dispersion, all well below the Fermi level.

### D-02: Linear bands toward E_F; structure near E_F from calculation

**Claim (verbatim).** "Approximately linear bands extend towards the Fermi level, while several flat features occur at higher binding energies." (§3.5)

**Check.** The branches can be followed up to roughly 0.6–1 eV binding energy. The paper itself defers near-E_F structure to the calculations.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b
- **Would settle it:** A high-resolution near-E_F cut with momentum distribution fits.
- **Summary:** The linear branches fade into the flat features near 0.5–1 eV and are not followed to the Fermi level.

### D-03: CoGe host has kagome bands

**Check.** Fig. 4c shows crossings at K near −1.2 eV and Fig. 4d flat bands. Published DFT on YbCo6Ge6 finds Co kagome flat bands and saddle points near E_F [C-009]. Note that these Dirac crossings lie about 1 eV below E_F.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c,d; C-009
- **Summary:** The calculated panels show these features, consistent with published calculations on the related compound.

### D-04: 50 meV gapped Dirac crossing near E_F

**Claim (verbatim).** "At kz = π/2c, where the kagome mirror no longer separates them, the two orbital sets hybridize into Dirac-like bands with a crossing near the Fermi level and an approximately 50 meV gap with spin-orbit coupling." (§3.5, p. 8)

**Check.** Fig. 4c,d show kz = 0 and π/c only. If the 50 meV gap is right, a Zeeman splitting with g ≈ 2 at 32 T (3.7 meV) is far too small to close it and make Weyl nodes; see E-03.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.5, Fig. 4c–e
- **Would settle it:** The kz = π/2c bands of the host with gap marked.
- **Summary:** No displayed panel shows the Co3Ge3 bands at this kz.

### D-05: Yb 4f band at E_F hybridizes with Dirac bands

**Claim (verbatim).** "a magnetic DFT+U +SOC solution places a flat Yb 4f band at the Fermi level that crosses and hybridizes with these Dirac bands around H (Fig. 4e)." (§3.5, Fig. 4e)

**Internal evidence.** In Fig. 4e the flat 4f band is at about −0.08 eV over the A–H region, not at E_F. The panel is titled YbCo6Ge6 and the calculation is a magnetic, fully ordered cell without Sn.

**Literature.** Crystals of Yb0.5Co3Ge3 grown by the same recipe as Yb0.48 (ref. 24) undergo a structural transition near 95 K to P63/m with a distorted Co kagome net [C-005]; a later study also finds a Co-distortion transition [C-006]. The transport fits, the ARPES (18 K) and the low-temperature thermodynamics here are all below that temperature, and the calculation uses the P6/mmm cell (a = 5.075, c = 7.804 Å). The paper does not mention the distortion.

**Alternatives.** DFT+U places static 4f levels and does not describe the Kondo resonance.

**Strongest reading.** In an ordered, undistorted, magnetic model, 4f states lie within about 0.1 eV of E_F and mix with kagome bands.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e, §5.5; C-005; C-006
- **Would settle it:** XRD of these crystals below 95 K and, if distorted, the calculation repeated in P63/m.
- **Summary:** The plotted 4f band sits about 80 meV below E_F, in a magnetically ordered, undistorted model that omits the reported low-temperature structure.

### D-06: ARPES finds superposed kz band structures

**Claim (verbatim).** "so with Yb randomly distributed ARPES should and does find a superposition of the two bandstructures (Supplementary Section 6.6)." (§3.5)

**Check.** Fig. 4 shows data and calculations side by side on different energy ranges with no overlay.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.5
- **Would settle it:** SI §6.6 overlay.
- **Summary:** No overlay of calculation on ARPES is in the main text.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
