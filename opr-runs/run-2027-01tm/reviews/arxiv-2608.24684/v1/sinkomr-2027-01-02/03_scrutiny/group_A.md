# Group A: Samples and single-particle spectroscopy

### A-01: moiré topography

**Check.** Fig. 1C, D show regular moiré lattices over about 100 nm with the stated periods; 10.9 and 14.4 nm are consistent with the 1.7 % mismatch.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Topography shows what is described.

### A-02: flat and remote bands

**Check.** Fig. 1E, F show sharp peaks near zero bias and features near ±0.3 to ±0.4 eV; the +RB and −RB positions differ somewhat between E and F, which 'approximately' covers. Moiré-free rhombohedral graphene shows the same kind of spectrum [C-016].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Features are visible and match known spectra.

### A-03: premise: degenerate flat bands in pristine RG at D = 0

**Claim (verbatim).** "in pristine RG, where the valence flat band (VFB) and conduction flat band (CFB) are degenerate at zero displacement field (D = 0)" (p. 4)

**Internal evidence.** The sentence is the premise for attributing the 18 meV splitting of Fig. 1E to the moiré potential. Nothing in the paper supports it.

**Literature.** It holds for a non-interacting model only. Moiré-free tetralayer rhombohedral graphene at charge neutrality and D = 0 is reported as a correlated insulator: a transport gap of about 15 meV [C-006], an STM/STS gap of 17 meV [C-007], and an STS peak-to-peak gap of 9.5 meV in ABCA domains [C-008]. The paper cites [C-008] for pristine spectra.

**Alternatives.** Not applicable: this is a statement about what is known.

**Standard practice.** A premise used to isolate a moiré effect should include the interaction gap of the moiré-free system (P-5).

**Strongest reading.** Non-interacting, moiré-free rhombohedral graphene has degenerate band edges at D = 0; real samples do not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4; C-006; C-007; C-008
- **Would settle it:** Nothing further is needed for the premise; the text should cite the correlated gap of moiré-free RG.
- **Summary:** Moiré-free tetralayer RG has a 15–17 meV gap at D = 0.

### A-04: moiré lifts the degeneracy

**Claim (verbatim).** "the moiré superlattice lifts this degeneracy, leading to a finite splitting between VFB and CFB even in the absence of an applied interlayer bias." (p. 4, Fig. 1E)

**Internal evidence.** One spectrum (Fig. 1E, R4G, labelled D = 0, Vg = −4 V) shows two peaks about 18 meV apart. The determination of D is in figs. S3, S4, not available. No moiré-free or large-angle reference spectrum at the same conditions is shown.

**Literature.** The reported size, about 18 meV, is close to the moiré-free gaps of 15 and 17 meV in tetralayer RG [C-006, C-007]. A twist-angle transport study reports that the symmetry-broken state at ν = 0, D = 0 is suppressed, not created, by a stronger moiré potential in hexalayer devices [C-005].

**Alternatives.** The interaction-driven (layer antiferromagnetic) gap of tetralayer RG explains the observation without any moiré potential. A residual displacement field from auto-doping would also split the peaks. Neither is excluded.

**Standard practice.** Compare with a moiré-free or large-angle region at D = 0, or follow the splitting with temperature and magnetic field (P-4, P-5).

**Strongest reading.** A gap of about 18 meV is seen in one R4G/hBN spectrum at the field the authors identify as D = 0. Its origin is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-03
- **Basis:** paper: Fig. 1E, p. 4; C-005; C-006; C-007
- **Would settle it:** D = 0 spectra at matched setpoint on moiré-free and aligned tetralayer regions.
- **Summary:** The known correlation gap explains the splitting; no test separates it from a moiré effect.

### A-05: layer polarization by D

**Check.** The asymmetric peaks of Fig. 1F fit layer polarization with STS sensitive to the top layer; an independent STM study of RG/hBN reports the same switching of peak weight with gate [C-013]. The D values rest on figs. S3, S4 (not available).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard, independently reported behaviour.

### A-06: agreement with calculation

**Claim (verbatim).** "These single-particle behaviors are well captured by our spectroscopic measurements, which show excellent agreement with theoretical calculations (Fig. 1, G and H)." (p. 4)

**Internal evidence.** Fig. 1G, H show calculated R5G/hBN bands and top-layer LDOS at D = 0 and −0.5 V/nm. No calculated curve is overlaid on data. The D = 0 data (Fig. 1E) are for R4G, while the D = 0 calculation (Fig. 1G) is for R5G.

**Literature.** Not needed.

**Alternatives.** Agreement in flat-band and remote-band positions follows from the rhombohedral band structure and does not test the moiré model.

**Standard practice.** Overlay or tabulate peak energies for the same layer number and D (P-3). The calculation parameters are not available.

**Strongest reading.** The calculations show a flat band near zero and remote features at roughly ±0.3 eV, as the spectra do.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1E–H
- **Would settle it:** Overlaid R4G and R5G calculated and measured LDOS.
- **Summary:** Only qualitative resemblance is shown, and for D = 0 across different layer numbers.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
