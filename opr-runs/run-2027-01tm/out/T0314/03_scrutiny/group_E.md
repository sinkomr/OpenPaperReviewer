# Group E: mechanism

### E-01: Abrikosov model excluded

**Claim (verbatim).** "Consequently, Landau quantization can not be established, rendering the Abrikosov model inapplicable for accounting for the large linear MR observed under in-plane magnetic fields" (p. 6)

**Internal evidence.** lH = (ħ/eB)^(1/2) = 21 nm at 1.5 T, but 3.4 nm at 56 T, well inside the film. The stronger reason is density: 2×10^21 cm^-3 is far from a single Landau level at these fields.

**Literature.** Refs. [17] and [55] apply the quantum-limit picture to bulk Dirac states [C-012].

**Alternatives.** Low-density carriers elsewhere (substrate) could reach the quantum limit; not considered.

**Standard practice.** Compare the Landau level spacing with EF and kT.

**Strongest reading.** Quantum-limit MR is unlikely for the fitted high-density carriers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 4(b)
- **Would settle it:** Estimate the quantum-limit field from a measured Dirac-pocket density.
- **Summary:** The conclusion is plausible for film carriers at these densities, but the length comparison given is not the quantum-limit test.

### E-02: Parish-Littlewood excluded

**Claim (verbatim).** "this model predicts linear MR extending into the very low-field regime [58], a weaker in-plane MR compared with the out-of-plane configuration [59, 60], and even a negative MR for H//I [59], all of which are in contradiction with our observations" (p. 6)

**Internal evidence.** The observed crossover is about 1.5 T; 1/μ with μ = 0.5 m²/Vs is 2 T.

**Literature.** Parish and Littlewood [C-001] state that the response is quadratic below a crossover near 1/μ and extends to low fields only depending on the degree of inhomogeneity; their network is two-dimensional and gives transverse MR only, so it predicts nothing for H∥I. The negative longitudinal MR of [59] is a result for Cd3As2 films [C-005], not a general prediction. Ref. [60] reports anisotropic linear MR from mobility fluctuations in bulk black phosphorus and argues for three-dimensional behaviour [C-015]; it is not a prediction of the PL model for films. Ref. [58] (1997, earlier than the model) was not opened and nothing here rests on it.

**Alternatives.** Disorder with strongly non-uniform Fe_i (A-03), which the paper itself documents, or a second conducting layer.

**Reply for the authors.** For carriers confined to a 13.2 nm film, distortion-driven MR would be expected to be weaker with the field in plane, and the opposite is seen. This is the best part of the argument, but it assumes the current is in the film (B-06), and [C-015] shows disorder-type MR persisting at in-plane field in a three-dimensional conductor.

**Standard practice.** A measurement that separates the mechanisms, such as MR scaling with mobility across films. (checklist P-8, P-26)

**Strongest reading.** Some features differ from particular realizations of disorder-induced MR; the model class is not excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-005; C-015; paper: p. 6
- **Would settle it:** Plot the linear-MR slope and crossover field against mobility across films.
- **Summary:** The model itself allows quadratic MR below a field near 1/μ, which matches the observed crossover.

### E-03: TDS as the origin

**Claim (verbatim).** "The elimination of these two major mechanisms leaves quantum transport from three-dimensional TDSs in BFCA [9, 61] as the most plausible origin of the anomalous linear MR observed here." (p. 6)

**Internal evidence.** No quantum oscillations, Berry phase, chiral-anomaly signature or spectroscopy of these films is reported. Elimination covers two mechanisms, one of them inadequately (E-02), and omits substrate conduction (B-06). The fitted density of about 2×10^21 cm^-3 is not that of a small Dirac pocket.

**Literature.** Ref. [9] assigns linear transverse MR in Fe(Te,Se) crystals to TDS bands [C-006], and [61] computes TDS cones from DFT+DMFT [C-007]; neither studies these films.

**Alternatives.** Substrate conduction; disorder-induced linear MR; multiband orbital MR with anisotropic scattering, including trivial Dirac bands from magnetic order [C-012].

**Standard practice.** A probe that distinguishes Dirac carriers, for example Shubnikov-de Haas analysis with angle dependence. (checklist P-8, P-9, P-10, P-23)

**Strongest reading.** Linear MR is compatible with a TDS contribution and does not select it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-06, E-02
- **Basis:** paper: p. 6; C-001; C-002
- **Would settle it:** Quantum oscillations whose angle dependence and frequency identify a three-dimensional Dirac pocket, after the substrate control.
- **Summary:** The attribution rests on eliminating two mechanisms, leaves others untested, and has no measurement specific to Dirac states.

### E-04: DFT band shift

**Claim (verbatim).** "electron doping predominantly induced by Fei shifts the TDS and TI bands downward by approximately 0.21 eV and 0.23 eV, respectively" (p. 6; Figs. 4(c,d), S9)

**Internal evidence.** Read from Fig. S9: TDS 0.31 to 0.10 eV, TI 0.24 to 0.015 eV. Methods (p. 20) model Fe_i by changing the electron number; the number added is not stated. Bands are nonmagnetic.

**Literature.** Correlation also moves these cones strongly [C-007].

**Alternatives.** Explicit Fe_i adds states and disorder that a rigid doping omits.

**Standard practice.** Supercell bands with Fe_i, or a stated justification. (checklist P-28)

**Strongest reading.** In nonmagnetic DFT with electron doping, both cones move down by about 0.2 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 20, Fig. S9
- **Would settle it:** Unfolded supercell bands with explicit interstitial Fe.
- **Summary:** The shifts match Fig. S9 for added electrons in a jellium background, not for explicit interstitial atoms.

### E-05: TDS driven across E_F

**Claim (verbatim).** "the TDS bands are driven across EF only upon Fei incorporation, directly corroborating the attribution of the observed linear positive MR to TDS-driven transport" (p. 6; Figs. 4(d), S9)

**Internal evidence.** In Fig. S9(b) the TDS crossing is near +0.10 eV. A branch dispersing down from it may cross E_F, which is the most the figure allows; the carriers there are not near the Dirac point.

**Literature.** DFT+DMFT places TDS cones closer to E_F than DFT already without doping [C-007], so the calculated position depends on the method.

**Alternatives.** Trivial bands also cross E_F in Figs. 4(c,d) in both cases.

**Standard practice.** State the Fermi momentum and velocity of the TDS-derived pocket and its share of conductivity. (checklist P-9, P-10, P-28)

**Reply for the authors.** The claim speaks of TDS bands crossing E_F, not of the Dirac point reaching it, and the lower branches may do so (Figs. 4(d), S9(b)). That makes a TDS contribution possible in the calculation; it does not show that the measured MR comes from it, which is what "directly corroborating" asserts.

**Strongest reading.** Electron doping lowers the TDS cone toward E_F.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S9(b)
- **Would settle it:** Spectroscopy (ARPES) on a δ = 0.5 film locating the cone.
- **Summary:** A calculated band shift allows a TDS contribution but cannot corroborate it as the transport mechanism; the TDS point stays about 0.1 eV above E_F.

### E-06: Stripe AFM preserved

**Check.** Tab. S1: stripe 0, Néel 54.9, nonmagnetic 242.9 meV/Fe at δ = 0.5. Supercell size and Fe_i moment are not given. "Helps maintain" means only that the ordering preference survives in DFT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Stripe order remains the lowest of the three states computed with an explicit Fe_i.

### E-07: 110 K matches AF fluctuations

**Claim (verbatim).** "the unusual quantum transport phenomena emerge below 110 K, matching with the onset of antiferromagnetic fluctuations for optimally doped BFCA [20]" (p. 6)

**Internal evidence.** The films have x of about 0.06.

**Literature.** Ref. [20], read as arXiv:1803.11149 [C-004], lists T_SDW = 108 K for a Co x = 0.043 crystal and studies magnetically ordered samples; no 110 K fluctuation onset at optimal doping was found in it.

**Alternatives.** The MR onset tracks where the carrier mobility becomes large enough to resolve MR.

**Standard practice.** Cite a measurement of fluctuations at x = 0.06, or measure these films.

**Strongest reading.** Underdoped Ba(Fe,Co)2As2 orders near 110 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** Magnetic or nematic probe of the δ = 0.5 films.
- **Summary:** The cited work reports ordering temperatures of underdoped crystals, not a fluctuation onset at optimal doping.

### E-08: Protection explains low resistivity

**Claim (verbatim).** "The involvement of TDS-driven transport near the EF provides a natural explanation for the observed ultralow residual resistivity and large RRR at zero field, owing to the strong suppression of backscattering associated with topological protection [1, 21]." (p. 7)

**Internal evidence.** Trivial bands cross E_F (Figs. 4(c,d)) and provide scattering channels and conductivity of their own.

**Literature.** Ref. [21] offers suppressed backscattering as a possible explanation in some topological semimetals [C-010]; it is not shown for iron pnictides. Ref. [1] was not read.

**Alternatives.** A second conductor (B-06).

**Standard practice.** A transport lifetime and quantum lifetime comparison. (checklist P-9)

**Strongest reading.** Suppressed backscattering is a hypothesis for a contribution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03, B-06
- **Basis:** paper: Figs. 4(c,d); C-010
- **Would settle it:** Dingle analysis of quantum oscillations from the film.
- **Summary:** A Dirac pocket in a multiband metal cannot be shown to remove nearly all resistance, and no such estimate is given.

### E-09: Type-II Dirac fermions implied

**Claim (verbatim).** "the coexistence of high-mobility electrons and holes implies topological transport arising from type-II Dirac fermions, which violate Lorentz invariance and host tilted Dirac cones [21]" (p. 7)

**Internal evidence.** Iron pnictides have electron and hole pockets without any Dirac cone. No tilt is computed or shown.

**Literature.** Huynh et al. [C-011] find high-mobility electrons and holes in BaFe2As2 and assign them to magnetic-order Dirac cones, not type-II cones. A type-II Fermi surface contains electron and hole pockets [C-010], which does not make the converse true.

**Alternatives.** Ordinary multiband transport or two conducting layers.

**Standard practice.** Band tilt from calculation or spectroscopy. (checklist P-8, P-11)

**Strongest reading.** Two carrier types are present.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); C-010; C-011
- **Would settle it:** Show a tilted cone at E_F for the doped compound.
- **Summary:** Electrons and holes coexist in many trivial multiband metals, including iron pnictides.

### E-10: Type-II can give positive LMR

**Check.** Pd3In7 shows large positive linear longitudinal magnetoresistivity [C-008]; AxPdTe2 shows positive longitudinal MR [C-009]. The statement is about those materials and does not show that the films are type-II.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ref. [66] reports positive linear longitudinal MR in a type-II Dirac metal.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
