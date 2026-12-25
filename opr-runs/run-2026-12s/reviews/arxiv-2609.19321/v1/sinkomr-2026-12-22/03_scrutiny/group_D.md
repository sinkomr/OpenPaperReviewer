# Phase 3: Group D, Transport, superconductivity and fabrication

### D-01: Superconducting after processing

**Check.** Fig. 3d, e shows zero resistance in an edge-contacted and a top-contacted device. Device count beyond two is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d, e
- **Summary:** Two device types reach zero resistance.

### D-02: Tc of about 1 K

**Check.** Fig. 3e gives onset 1.2 K, midpoint about 0.93 K and zero at 0.85 K for the edge-contacted device; Fig. 3i agrees. Wang et al. report 1.0 K for CVD monolayer [C-004]; MBE monolayer on bilayer graphene shows onset 1.9 K [C-010].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e; C-004; C-010
- **Summary:** Transport shows a transition near 1 K, in line with earlier CVD film.

### D-03: Softening by graphene inverse proximity

**Claim (verbatim).** "graphene serves as a normal layer between the Al and NbSe2 films, introducing a series resistance and an inverse proximity effect that softens the superconducting transition30" (p. 11)

**Internal evidence.** One device of each type (Fig. 3e). Graphene covers the NbSe2 channel in both, so it can act as a normal layer in both.

**Literature.** Ref. 30 treats the Josephson current through a one-dimensional normal channel with one impurity; it does not address proximity softening by a normal layer [C-008].

**Alternatives.** Sample-to-sample inhomogeneity, contact resistance in the voltage probes, different damage in fabrication (top contacts need no edge etch).

**Standard practice.** Several devices of each type on one film, or contact-geometry variation (P-5, P-12).

**Strongest reading.** The two devices have different transition widths; the cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; C-008
- **Would settle it:** Both contact types on several devices from one transferred film.
- **Summary:** One device each, with a cited work that does not address the effect.

### D-04: Critical current density

**Claim (verbatim).** "the critical current density (Jc) for 1L-NbSe2 is inferred to be 3.7×108 A/m2" (p. 11)

**Internal evidence.** Neither the width nor the thickness used is stated. Ic is about 0.31 uA (Fig. 3f). With t = 0.63 nm, 3.7e8 A/m2 needs w = 1.3 um. The inset photo suggests a channel about 2 to 5 um wide, giving 1.0e8 to 2.5e8 A/m2.

**Literature.** No benchmark is cited.

**Alternatives.** A width not resolvable in the small inset, or another thickness.

**Standard practice.** State dimensions and uncertainty (P-1, P-2).

**Strongest reading.** Jc of order 1e8 A/m2.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d inset and Fig. 3f
- **Would settle it:** The channel width and thickness used.
- **Summary:** The geometry behind the value is not given.

### D-05: Little Joule heating

**Check.** Up and down sweeps in Fig. 3f nearly coincide at 10 mK, which is consistent with little self-heating.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Summary:** No visible hysteresis in the sweeps.

### D-06: Zero-resistance edge contacts

**Claim (verbatim).** "superconducting edge contacts with zero contact resistance are achieved in edge-contacted graphene/NbSe2 devices at low temperature" (p. 11, Fig. 3g-i)

**Internal evidence.** Fig. 3h, i: the series resistance of NbSe2, both interfaces and short Al leads reaches zero below about 0.4 K; between 0.45 and 0.75 K it is about 1-6 Ω, while the four-probe device is zero up to 0.85 K (different taps). The noise floor is not stated.

**Literature.** Pseudo-four-terminal checks of superconducting contacts follow ref. 32 (not opened). Ref. 34 reports zero within its noise floor with Al on NbSe2, using ion milling [C-005].

**Alternatives.** A supercurrent path through graphene or pinholes would also give zero.

**Standard practice.** Quote an upper bound on contact resistance (P-2).

**Strongest reading.** At the lowest temperatures the series resistance is zero within noise.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3i; C-005
- **Summary:** Total series resistance vanishes at low temperature.

### D-07: Graphene removes need for ion milling

**Claim (verbatim).** "In-situ ion milling is not required in this process as the graphene serves as an ideal layer for constructing edge contact, which overcomes the challenge of oxidation of exposed NbSe2 edges." (Methods p. 21)

**Internal evidence.** Edge contacts without ion milling work, but no device without graphene, or with milling, is compared. Al may contact mainly the graphene, or NbSe2 edges freshly etched and partly oxidized.

**Literature.** Ref. 34 uses in-situ milling to get transparent contacts to exposed NbSe2 edges [C-005].

**Alternatives.** Proximity coupling through graphene rather than protection of NbSe2 edges.

**Standard practice.** A control without graphene (P-4).

**Strongest reading.** Superconducting contacts were obtained without milling in this stack.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 21; C-005
- **Would settle it:** Edge contacts on graphene-free and graphene-covered films processed identically.
- **Summary:** Works without milling; the stated reason is untested.

### D-08: Oxidation-free wafer-scale transfer

**Claim (verbatim).** "by developing oxidation-free transfer and superconducting edge-contact techniques" (Abstract)

**Internal evidence.** Transfer is described in Methods; the paper says microscopy, Raman and superconductivity show minimal damage but shows no before and after data in the material supplied, and no measurement of oxidation after transfer. No wafer-scale transfer is shown; Supplementary Fig. 5 is cited.

**Literature.** The method builds on ref. 29 (not opened).

**Alternatives.** Partial oxidation of the exposed bottom face in water and air drying (about 1 h in the box) could contribute to the low RRR.

**Standard practice.** Post-transfer XPS or cross section and a large-area image (P-4, P-8).

**Strongest reading.** Film transferred in an N2 box remains superconducting.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods pp. 19-20
- **Would settle it:** Supplementary Figs. 5-7 plus XPS of Nb oxidation state before and after transfer.
- **Summary:** Evidence for 'oxidation-free' and wafer scale is not in the supplied material.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-02, D-08
- Registry changes made in this phase: none
