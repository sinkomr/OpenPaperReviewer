# Group C: Chemical potential and the absent band shift

Passages re-read: Sec. III p. 2; Figs. 1e–g, 4a, b; references [18], [26], [32] (full text, this run).

### C-01: no evident shift of the valence band

**Claim (verbatim).** "upon H+ intake, the valance band remains intact with respect to the Fermi level EF , with no evident shift in the band positions." (p. 2)

**Internal evidence.** Fig. 1e–g and Fig. 4a, b show no shift that can be seen by eye; no band position or leading-edge position is fitted and no bound is given (P-3). The CASSIOPEE resolution is 30 meV; the resolution of the 95 eV ANTARES data is not stated (P-5). The trARPES E2–E1 separation decreases by 20–30 meV on hydrogenation (D-12), which is the size of shift one would look for here.

**Literature.** Not needed for the observation.

**Alternatives.** A shift of ≲30 meV would be invisible at this resolution without a fit.

**Standard practice.** Fit the leading edge or a band maximum in both spectra and quote the shift with its uncertainty.

**Strongest reading.** No band shift larger than about the resolution (≈30 meV) is seen.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1e–g, 4a, b; paper: Sec. II (resolution)
- **Would settle it:** fitted band or leading-edge positions for both samples, giving a bound on the shift.
- **Summary:** No large shift is visible, but no bound is given and shifts of ≈30 meV would not be seen by eye.

### C-02: electron doping is expected to shift the chemical potential

**Check.** [32] shows, by ARPES on the same FemtoARPES setup, that compensating bulk defects in Bi2Te3 moves the Fermi level relative to the Dirac point [C-004]; [26] reports that hydrogen donates electrons and "moves Fermi level EF from the bulk valence (BVB) to bulk conduction (BCB) bands" [C-002]. The expectation is well supported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited and related sources show that bulk electron doping moves the chemical potential relative to the bands.

### C-03: bulk H+ distribution keeps the chemical potential pinned

**Claim (verbatim).** "In contrast, H+ is distributed into the bulk and thus, no macroscopic field is built up at the surface, keeping the chemical potential pinned, consistent with the absence of any observable shift of the bands in our data." (p. 2)

**Internal evidence.** An argument only. It runs against the paper's own preceding sentence (C-02): it is bulk electron doping that is expected to move the chemical potential relative to the bands; the absence of a surface dipole removes band bending, not the bulk shift.

**Literature.** In [26], H+ in the bulk of Bi2Te3 (no surface dipole) moves EF from the valence to the conduction band, by more than 10^20 cm⁻³ in carrier density [C-002]. In [32], bulk compensation by electron irradiation shifts EF relative to the Dirac point as seen by ARPES [C-004]. Both are bulk doping without a surface dipole, and in both the chemical potential moves. [18] reports that in MST the hole density drops but the process is self-limiting and the crystal stays p-type [C-001].

**Alternatives.** The ordinary explanation is that the change in hole density is small compared with the hole density itself. Calculation (single parabolic band, spin-degenerate, one valley; Fermi depth E = ħ²(3π²p)^(2/3)/2m*, with ħ²/2m0 = 3.81 eV Å²): for m* = 0.5 m0, p = 10^20 cm⁻³ gives E = 0.157 eV, and a 20 % (40 %) drop in p shifts the chemical potential by 22 (45) meV. Over p = 3×10^19 to 3×10^20 cm⁻³ and m* = 0.3 to 1.0 m0 the shift for a 20 % drop runs from 5 to 75 meV. The result scales as p^(2/3)/m* and is most sensitive to m* and to the fractional drop; the hole density and its change in these samples are not given. Shifts at the low end would be invisible at 30 meV resolution without a fit; shifts at the high end would be visible. Surface Fermi-level pinning by surface states is a second ordinary explanation.

**Standard practice.** Measure the hole density of the samples measured (Hall), and fit band positions (P-8, P-29).

**Strongest reading.** The band positions do not shift by more than about the resolution, which is compatible with a modest drop in hole density; the mechanism given for it is not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** C-002; C-004; paper: p. 2 (C-02 sentence)
- **Would settle it:** Hall measurements of hole density before and after hydrogenation on the measured crystals, compared with fitted band positions.
- **Summary:** Bulk doping without a surface dipole shifts the chemical potential in the cited works; a small hole-density change explains the null better.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (D-12, D-13)
- Registry changes made in this phase: none
