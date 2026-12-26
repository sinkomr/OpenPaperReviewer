# Phase 3: Group C, the T_S transition

### C-01: ρ∥ bump and onset of anisotropy and Hall signal at T_S

**Claim (verbatim).** "A peak/bump in 𝜌∥ is observed at a transition temperature 𝑇𝑆 ≈ (1 − 6)K (dependent on 𝜈 and 𝐸), below which both 𝜌⊥/𝜌∥ and 𝜌𝐻 increase from a small value." (p. 4, Figs 2, 3)

**Internal evidence.** At 43–63 mV/nm (Fig. 3) ρ∥ has a peak near 2–2.6 K, below which ρ_H turns positive and ρ⊥/ρ∥ moves from about −0.2 to between −0.5 and −0.7. At 33 mV/nm ρ∥ has a knee near 2 K, ρ_H leaves zero near 2.5 K, and ρ⊥/ρ∥ grows only slightly, from about −0.22 to −0.29 between 2.5 K and 1.6 K, before reversing sign below about 1 K (read ±0.02). The value above T_S (about −0.2) is attributed by the paper to probe geometry and is not subtracted.

**Literature.** No outside source bears on the values.

**Alternatives.** Mixing of ρ∥ into ρ⊥ gives a ratio independent of temperature, so a change of the ratio is meaningful; a change of current distribution with temperature could also give one (B-06).

**Standard practice.** No uncertainty is given for T_S, and no onset threshold is stated (P-2).

**Strongest reading.** As written. The onset is clear at 43–63 mV/nm and weak in the ratio at 33 mV/nm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a–c; Fig. 2g–i
- **Summary:** ρ∥, ρ_H and the ratio change at a common scale, though the ratio changes only slightly at 33 mV/nm.

### C-02: thermodynamic isotropic-to-stripe transition

**Claim (verbatim).** "The stripe phases were revealed by electrical transport studies as a thermodynamic phase transition from a high-temperature isotropic phase to a low-temperature anisotropic phase" (abstract; p. 4)

**Internal evidence.** The evidence is transport: broad maxima in ρ∥ about 1 K wide and smooth changes in ρ⊥/ρ∥ (Fig. 3). No specific heat, compressibility, susceptibility or other thermodynamic quantity is measured, and no hysteresis, critical behaviour or sharp singularity is shown.

**Literature.** Imaging and compressibility have been used to identify stripe states in WSe2/WS2 [C-008]; the paper does not use a comparable probe.

**Alternatives.** A crossover produces the same curves. The paper itself says the local direction is likely set by unintentional strain. Whether such a field rounds an orientational transition depends on symmetry: for nematicity in a strained moiré lattice, theory finds that a nematic-flop transition can survive [C-009].

**Standard practice.** A phase transition claimed from transport normally rests on a sharp feature or a scaling analysis, or is confirmed by a thermodynamic probe (P-7).

**Strongest reading.** On cooling, a temperature scale of 1–6 K appears below which transport becomes more anisotropic. The data do not establish that it is a thermodynamic transition, or that the high-temperature state is measured to be isotropic apart from geometry.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs 2, 3; C-009
- **Would settle it:** A thermodynamic or local probe (compressibility, optical anisotropy) across T_S, or elastoresistance showing a diverging susceptibility.
- **Summary:** Transport shows an onset of anisotropy, not a demonstrated thermodynamic transition.

### C-03: T_S from the Mott scale down to 18% doping

**Claim (verbatim).** "𝑇𝑆 vanishes continuously from this Mott scale as doping increases to 18% from 𝜈 = 1 ." (p. 4, Fig. 2d–f)

**Internal evidence.** The T_S points in Fig. 2d–f run from about 6 K at ν ≈ 0.995 to about 0.7 K at ν ≈ 0.855, that is 14.5% doping (read ±0.005 in ν, ±0.2 K). No point reaches 8 K or ν = 0.82.

**Literature.** Not applicable.

**Alternatives.** An extrapolation of the trend can reach zero near ν ≈ 0.82–0.84, but none is shown or described.

**Standard practice.** An extrapolated endpoint should be labelled as such (P-9).

**Strongest reading.** T_S falls smoothly from about 6 K near ν = 1 to below 1 K near 14% doping.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d–f
- **Would settle it:** State the fit used for the 8 K and 18% values.
- **Summary:** Measured points stop at about 6 K and 14.5% doping.

### C-04: dome in E

**Check.** Fig. 2g–i show T_S points forming a dome with a maximum near 2.6 K, within the reading of the criterion used.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Plain in Fig. 2g–i.

### C-05: Fermi-surface reconstruction at T_S

**Claim (verbatim).** "The stripe phases were revealed by electrical transport studies as … accompanied by a Fermi surface reconstruction." (abstract; p. 4)

**Internal evidence.** ρ_H goes from near zero or slightly negative above about 2.5 K to about +1 kΩ/T below (Fig. 3c), with a bump in ρ∥ (Fig. 3a). A change of sign and size of the low-field Hall coefficient of this kind indicates a change of the carriers that conduct.

**Literature.** The published 4.6° study of the same group reports the same pair of signatures, a ρ∥ peak and a Hall-density jump, and identifies a reconstructed small Fermi surface [C-004]. In cuprates, Hall-coefficient changes at stripe onset are read this way [C-010].

**Alternatives.** A temperature-dependent change in scattering between pockets could move R_H without new periodicity; the size of the change and the agreement of the low-temperature density with 1 − ν (Fig. 1h) make reconstruction the natural reading.

**Standard practice.** ρ_H at 50–100 mT is adequate; no uncertainty is given on T_S.

**Strongest reading.** The Fermi surface changes at the temperature scale read from ρ_H.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs 1h, 3a, 3c; C-004; C-010
- **Summary:** Hall and resistivity changes are the usual signature and match earlier work.

### C-06: Hall change excludes a purely nematic state

**Claim (verbatim).** "The result is inconsistent with a nematic phase without translational symmetry breaking, in which a change in Hall density is not expected" (p. 4)

**Internal evidence.** No calculation or measurement is given.

**Literature.** The published study from the same group reports the same kind of Hall-density jump and attributes it to antiferromagnetic order in doped tWSe2 at 4.6° [C-004].

**Alternatives.** A nematic transition can coincide with, or be preceded by, a reconstruction of another origin (for example spin order). A nematic distortion also changes Fermi-surface shape and scattering anisotropy, which enter the weak-field Hall coefficient.

**Standard practice.** Excluding a nematic state needs either a demonstration of new periodicity or a calculation showing the Hall change cannot arise without it (P-7).

**Strongest reading.** The Hall change shows that something besides a small shape distortion of the Fermi surface happens near T_S; it does not show that this is charge periodicity tied to the anisotropy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-004
- **Would settle it:** Direct detection of a new charge period (scanning probe, resonant optics), or a model calculation of R_H for a nematic metal.
- **Summary:** Asserted; a Hall change can come from other orders reported in this material.

### C-07: stripe phase with broken translational symmetry

**Claim (verbatim).** "the reconstructed Fermi surface supports the appearance of a new super-period for zone folding and thus the emergence of a stripe phase with translational symmetry breaking (e.g. smectic phase)." (p. 4)

**Internal evidence.** The argument is: anisotropy (B-01), reconstruction (C-05), and C-06. No wavevector, period, or charge modulation is measured.

**Literature.** In the published 4.6° data a ρ∥ peak and Hall-density jump near 2.5 K mark antiferromagnetic order in doped tWSe2 [C-004]. Theory on the moiré Hubbard model finds intertwined charge and spin stripes on doping at particular U/t and interlayer phase [C-006]. A theory preprint the paper cites finds a stripe spin-density wave among candidate ground states at other angles and zero field [C-013].

**Alternatives.** Antiferromagnetic (for example 120° or stripe spin) order that reconstructs the Fermi surface, together with strain-pinned or domain-imbalanced rotational anisotropy, would give the same transport. Nothing shown separates these from a charge stripe. The paper does not discuss magnetic order as the source of the reconstruction. At 4.6° the order is reported only within about 0.04 of ν = 1 [C-004], a narrower range than here.

**Standard practice.** Establishing translational symmetry breaking normally needs a probe of the modulation itself (P-7). The non-ohmic transport of Fig. 4 is discussed under D-05.

**Strongest reading.** The doped region hosts an anisotropic metal with a reconstructed Fermi surface; a charge or spin stripe is a reasonable candidate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-004; C-006; C-013
- **Would settle it:** Imaging or spectroscopy of the charge period, and magnetic circular dichroism on the same device to test for antiferromagnetic order at T_S.
- **Summary:** Anisotropy plus reconstruction is consistent with stripes but does not show new periodicity.

### C-08: link to the Mott insulator

**Check.** Fig. 2a–f show the anisotropy concentrated next to ν = 1 and the T_S points rising toward it. A doping-driven stripe tendency in the moiré Hubbard model is found theoretically [C-006]. The statement is a link to the Mott state, not an identification of the order.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The location and trend of the signal support a link to the Mott insulator.

### C-09: three definitions of T_S agree

**Claim (verbatim).** "We can therefore determine 𝑇𝑆 as the temperature at the 𝜌∥ peak/bump or as the onset temperature for 𝜌⊥/𝜌∥ and 𝜌𝐻 . The results are all consistent." (Methods)

**Internal evidence.** Read from Fig. 3, the ρ∥ peak or knee and the departures of ρ_H and ρ⊥/ρ∥ from their high-temperature values fall within roughly 0.5 K of each other. At 33 mV/nm the knee is near 2 K and ρ_H leaves zero near 2.5 K, while the ratio drifts by only about 0.07 between 2.5 K and 1.6 K, so its onset is poorly defined there.

**Literature.** Not applicable.

**Alternatives.** A geometric offset and a stripe signal of opposite sign could partly cancel at low field; the paper does not say so.

**Standard practice.** The criteria, their thresholds and their spread should be tabulated (P-2).

**Strongest reading.** The criteria agree to within about 0.5 K; the ratio gives a weak criterion at 33 mV/nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a–c
- **Would settle it:** T_S from each criterion, with its threshold, plotted on the same axes.
- **Summary:** The criteria agree only roughly, and the ratio onset is poorly defined at 33 mV/nm.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-07
- Registry changes made in this phase: none
