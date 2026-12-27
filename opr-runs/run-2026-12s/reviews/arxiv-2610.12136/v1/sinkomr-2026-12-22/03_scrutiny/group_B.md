# Group B: Equilibrium HHG and cutoff

### B-01: HHG to 23rd order

**Claim (verbatim).** "we report HHG up to the 23rd order in the prototypical Mott insulator La2 CuO4" (Abstract; Fig. S5)

**Internal evidence.** Fig. S5 labels orders 7-23 at 0.17 eV; the inset shows 19, 21, 23 as broad bumps on a sloping baseline, 23 x 0.17 = 3.9 eV.

**Literature.** No conflict found.

**Alternatives.** Luminescence or stray light would not sit at odd multiples of the drive.

**Standard practice.** Raw spectra are shown; no noise level is quoted (P-2).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S5
- **Summary:** Orders up to 23 appear at 0.17 eV; the highest ones are weak bumps.

### B-02: Odd orders only

**Check.** No even orders are visible in Figs. 1B and S5; this is what inversion symmetry requires.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1B, S5
- **Summary:** Only odd orders are labelled, as expected for a centrosymmetric crystal.

### B-03: 4 eV cutoff across drive energies

**Claim (verbatim).** "the emergence of a sharp, global cutoff at around 4 eV, regardless of the driving frequency" (Sec. II, p.2; Figs. 1B, S5, S6)

**Internal evidence.** Highest observed energies: 3.0 eV (1 eV drive, order 5 at 5 eV absent), 3.5-4.0 eV for 0.17-0.8 eV drives. Fig. S6B,D: HH5 and HH7 fade as their energy crosses about 4.0 eV. The value is quantized by 2 x photon energy, so it is a ceiling rather than a common endpoint.

**Literature.** [25]-[27] concern its interpretation (B-05, B-06).

**Alternatives.** Detection or reabsorption limit: spectra are corrected for mirrors, grating and detector and extend to 6 eV as baseline, and 4.0 eV is detected (Fig. 1B). Sensitivity above 4 eV is not demonstrated with a reference emitter. Surface escape depth changes near 4 eV are not discussed.

**Standard practice.** A control material emitting above 4 eV in the same setup would close P-11; it is desirable, not required, given the wavelength scans.

**Strongest reading.** As written, with that control missing.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S5, S6
- **Summary:** Highest orders stay at or below about 4 eV for all drives; fine scans show the disappearance near 4 eV.

### B-04: Linear cutoff at lower field

**Check.** Fig. 1D has three points and Fig. 1E four on the linear part. The scaling is coarse (steps of two orders) but consistent with the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1D,E
- **Summary:** Three to four points per drive follow a line, then saturate.

### B-05: Cutoff saturates with field

**Claim (verbatim).** "further increases in field strength fail to extend the emission to higher energies" (Sec. II, p.2; abstract ("independent of driving field strength"))

**Internal evidence.** Orders 7 (0.5 eV) and 13 (0.3 eV) persist to 30 MV/cm. At 0.5 eV the plateau is at 3.5 eV and the next odd order (4.5 eV) is absent.

**Literature.** The cited theory gives cutoffs linear in field (C-004, C-005), so the saturation is not predicted by it.

**Alternatives.** Surface damage or yield saturation near the threshold would not leave lower orders unchanged in a way shown here; no return sweep is reported.

**Standard practice.** Two drive energies, three points each on the plateau (P-10).

**Strongest reading.** The abstract sentence holds for the saturated regime, above about 18 MV/cm; below that the cutoff moves with field, as the body says.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1D,E
- **Summary:** Cutoff order is flat from about 16-18 to 30 MV/cm at two drive energies.

### B-06: Hubbard-band energy scale

**Claim (verbatim).** "revealing an intrinsic energy scale defined by the Hubbard bands" (Abstract; Sec. II)

**Internal evidence.** The 1D model (U = 8th, th = 0.35 eV) has a maximum gap of about 4.2-4.4 eV (Figs. S7C, S22A) and reproduces saturation. That number follows from the chosen U and th.

**Literature.** The cited sources for 4 eV do not state it where read: C-001 reports a 2.2 eV charge-transfer gap with band widths of about 0.35-0.47 eV; C-002 speaks of an effective Mott gap of the order of the charge-transfer energy and gives no 4 eV value where searched; C-003 abstract gives no number (B-07).

**Alternatives.** A ceiling from other bands, from absorption or escape of UV light, or from scattering is possible; only the last is analysed (B-08).

**Standard practice.** An independent spectroscopic value of the highest recombination energy in La2CuO4 (P-6).

**Strongest reading.** The cutoff is a material property near 4 eV that a single-band model with cuprate-like parameters can accommodate. That it is the Zhang-Rice to upper-band maximum is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II; Figs. S7, S21; C-001; C-002
- **Would settle it:** Independent spectroscopy (for example two-particle optical or resonant data) locating the top of the doublon-holon continuum in La2CuO4, or HHG cutoff in a cuprate with a different gap tracking that gap.
- **Summary:** The saturation is consistent with a Hubbard model using chosen parameters; a 4 eV upper bound in the material is not independently established.

### B-07: Cited 4 eV scale

**Claim (verbatim).** "the maximum energy for doublon-holon recombination is bounded by the separation between the ZRS bottom and the UHB top — a scale established at ∼4 eV in cuprates" (Sec. II, p.2)

**Internal evidence.** Asserted by citation.

**Literature.** Ye et al. (C-001, full text; Ca2CuO2Cl2, not La2CuO4) give a 2.2 eV gap and Gaussian widths 0.47 and 0.34 eV, comparable to a 0.35 eV bandwidth. That suggests roughly 3 eV between outer band edges (rough estimate: 2.2 + 0.35 + 0.35), if the gap is read edge to edge. Damascelli et al. (C-002, full text searched) state an effective gap of order the charge-transfer energy and no 4 eV maximum was found. Chen et al. (C-003) was read only as an abstract.

**Alternatives.** The value may follow from broad incoherent weight beyond the quasiparticle bands, which these sources do not quantify here.

**Standard practice.** A source or calculation stating the number (P-9).

**Strongest reading.** A maximum of a few eV is plausible; 4 eV is not established by what was opened.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-002; C-003
- **Would settle it:** A cited passage or measurement giving the 4 eV value.
- **Summary:** The opened sources do not state a 4 eV separation.

### B-08: Excursion-length origin excluded

**Claim (verbatim).** "While a constant cutoff can appear in liquid-phase HHG due to a limited electron excursion length [21, 22], we ruled this out as the origin here" (Sec. II; App. F; SI Sec. 5)

**Internal evidence.** Fig. S8B: for limits below about 3.3 lattice constants the cutoff rises with photon energy; the data do not. The scattering estimate (Eq. S5) also scales linearly with field, unlike the plateau.

**Literature.** C-006 establishes the liquid mechanism.

**Alternatives.** Long excursion limits are indistinguishable from band saturation, as the SI says.

**Standard practice.** Model-based exclusion only.

**Strongest reading.** As written, within the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S7, S8; C-006
- **Summary:** Within the semiclassical model a short excursion limit gives a drive-energy dependent cutoff, unlike the data.

### B-09: Minimal role of oxygen bands

**Claim (verbatim).** "The absence of secondary plateaus [22, 28, 29] or multi-band effects [30, 31] in our measured spectra further indicates that weakly correlated non-bonding oxygen bands play a minimal role in the emission." (Sec. II, p.2)

**Internal evidence.** No second plateau is seen in Figs. 1B, S5.

**Literature.** Not checked.

**Alternatives.** Oxygen-band harmonics could overlap the first plateau or be absorbed.

**Standard practice.** No test of band origin.

**Strongest reading.** No separate multi-band feature is detected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. II
- **Would settle it:** Orbital-resolved calculation or polarization and energy dependence that separates oxygen-band emission.
- **Summary:** Absence of a second plateau is consistent with, but does not measure, a small oxygen-band contribution.

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: 
- Registry changes made in this phase: none
