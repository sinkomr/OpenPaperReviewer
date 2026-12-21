# Phase 3: Group D — Flat bands and hole transfer

### D-01: Flat conduction bands inferred from the two edges

**Claim (verbatim).** "By correlating spectral features at the Re and Se edges, we infer the existence of flat conduction bands" (abstract); the Introduction has "confirm the existence of flat conduction bands (CBs) through minimal electron thermalization dynamics" (p. 2).

**Internal evidence.** The chain is: electrons show minimal thermalisation at both edges (B-05, C-04), therefore the conduction bands are flat. Each link is weak.

1. The premise. At the Re edge an unchanged electron cutoff does not exclude cooling faster than the first lineout, and the instrument response is not stated (B-05). At the Se edge the electron feature falls to 0.54 of its value with a 0.8 ps constant, which the caption calls thermalisation; the feature keeps its energy, so cooling and loss of population are not separated (C-04). The two edges need electron cutoffs 1.1 eV apart for one population (B-05).
2. The step from premise to conclusion. A carrier that does not lose energy is not thereby in a flat band; slow cooling can come from a phonon bottleneck or from screening at high density, and a small spectral change can come from low sensitivity, which is what p. 9 itself says ("can only be weakly distinguished at the Se edge").
3. What the model assumes. In the fits the electrons occupy states up to 0.8 eV (Re) or 1.9 eV (Se) above the CBM. A population spread over 1–2 eV is spread over many bands; Fig. 1c shows the conduction manifold running from about 0.5 to above 2.5 eV. A single flat band is not what is being probed.

The flatness itself is in the calculation, Fig. 1c, not in the experiment.

**Literature.** Flat bands in this compound are established by calculation: "a congested band structure with relatively flat bands", with in-plane masses of 1.26 m0 for electrons and 0.61 m0 for holes [C-001], and "quasi-flat electronic bands" [C-002]. So the conclusion agrees with prior work; it is not new evidence for it.

**Alternatives.** Sub-resolution electron cooling; density-dependent screening or a hot-phonon bottleneck at about one pair per cluster (A-04); limited sensitivity of the edges to electron energy.

**Standard practice.** A measurement that responds to band dispersion (angle-resolved photoemission is the usual one), or at least a second observable (P-8, P-13, P-14).

**Strongest reading.** The transient spectra do not conflict with the relatively flat conduction bands that DFT, here and in the literature, gives for this compound. They do not independently establish them.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05, C-04
- **Basis:** paper: abstract; pp. 2, 8, 9; Fig. 1c; Fig. 3d; C-001; C-002
- **Would settle it:** the instrument response with electron-feature kinetics at several fluences, or a momentum-resolved measurement of the conduction bands
- **Summary:** Flat conduction bands are a known DFT result that the data do not contradict; the inference from "minimal electron thermalization" fails because the Se electron feature does change and cooling within the response time is not excluded.

### D-02: Hot-hole transfer from Re to Se

**Claim (verbatim).** "… identify hot hole transfer from Re to Se atoms." (abstract); "identify an ultrafast hole transfer from Re to Se atoms" (p. 11).

**Internal evidence.** The argument on p. 9 has three parts: holes start mainly on Re (C-07); holes relax towards Γ, where the calculated bands have more Se weight (Fig. 1c); and the Se-edge "spectral crossing" at 57–58 eV has a timescale like the Re-edge decay (Figs. 2d, 3d). The paper states the logic itself: "The net effect of hot hole thermalization is equivalent to hot hole transfer from Re to Se atoms in the unit cell."

What the data show: hole-assigned features at both edges change with time constants of 0.7–0.9 ps. What they do not show:

1. A gain of hole signal at Se. From Fig. 3d, the two hole-assigned Se features sum to about 2.1 + 0.25 = 2.35 ×10⁻⁴ early and 1.0 + 1.0 = 2.0 ×10⁻⁴ late (each reading ±0.15). The summed Se hole signal does not rise while the Re hole signal falls; if anything it falls slightly. The growth at 57.5 eV is offset by the loss at 56.5 eV, as an energy shift within the Se spectrum would give.
2. A starting imbalance. That hot holes begin mainly on Re is not established (C-07).
3. A direction from the paper's own description. The same page says hole states "have strong Re orbital contributions, particularly near the top of the valence bands" and then that the top of the VB "has increasing contributions from Se atoms" (D-03).
4. A process distinct from relaxation. The electron feature at Se changes with the same time constant (C-04), so the common 0.8 ps process is not specific to holes.

So "transfer" is a re-description, through calculated orbital weights, of intraband relaxation that is itself inferred from a four-point model grid. No observable counts holes on each element.

**Literature.** The method cannot give populations: its own description says the model "does not account for carrier density" (SI p. 19), and the method paper says real and imaginary index changes both enter the reflectivity [C-004].

**Alternatives.** Energy relaxation of holes in bands of mixed, slowly varying character with no net change in Re or Se share; population decay by Auger recombination, reported for this material [C-006]; lattice heating shifting both edges. None is tested.

**Standard practice.** An element-resolved quantity that is conserved under relaxation and changes under transfer, such as the integrated hole signal at each edge normalised by calculated cross-sections; a fluence series (P-8, P-13, P-14).

**Strongest reading.** Hole-assigned features at the Re and Se edges evolve on a common 0.7–0.9 ps timescale, and in the DFT band structure relaxation towards Γ raises the Se share of the hole wavefunction. That is a calculated change of orbital character during cooling, weaker than an identified transfer of holes between atoms.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-07
- **Basis:** paper: p. 9; Fig. 3d; Fig. 2d; Fig. 1c; SI p. 19; C-004; C-006
- **Would settle it:** cross-section-normalised, integrated hole signals at both edges against delay, at several fluences
- **Summary:** Both edges show hole-assigned changes on a common 0.8 ps scale, but the summed Se hole signal does not grow (2.35 to 2.0 ×10⁻⁴) and "transfer" rests on DFT orbital weights, not on a measured population.

### D-03: Orbital character at the top of the valence bands

**Claim (verbatim).** "we observe that the hole states have strong Re orbital contributions, particularly near the top of the valence bands." (p. 9)

**Internal evidence.** Re d weight is present through the valence bands (Fig. 1b), so "strong Re orbital contributions" holds. "Particularly near the top" does not match the rest of the paper: Fig. 1c shows red (Se) weight in the uppermost valence bands near Γ and near Z, and the following paragraph says hot holes migrate "towards the Γ point at the top of the VB, which has increasing contributions from Se atoms (Fig. 1c)". The transfer argument (D-02) needs the second statement, not the first. The sentence also says "we observe", citing transient spectra, for what is a calculated projection.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-16.

**Strongest reading.** The valence bands have substantial Re d weight throughout; by the paper's Fig. 1c the top of the valence band near Γ is where Se weight increases.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9 (two consecutive paragraphs); Fig. 1b, 1c
- **Would settle it:** the Re and Se projections of the top valence band along the k-path, as numbers
- **Summary:** Re weight is strong across the valence bands, but "particularly near the top" conflicts with Fig. 1c and with the next paragraph, which puts increasing Se weight there.

### D-04: Transfer slows hole diffusion at Se and causes the spectral crossing

**Claim (verbatim).** "this suggests that the hole transfer from Re to Se atoms slows down overall hole diffusion at Se sites, which leads to the observed spectral crossing at the Se edge." (p. 9)

**Internal evidence.** The only support is that the Se-edge crossing and the Re-edge decay have similar time constants. Nothing in the experiment measures diffusion: there is no spatial observable, and "hole diffusion at Se sites" is not defined. The statement cannot be tested as written. The crossing itself is real (C-02) and has more direct readings (C-03).

**Literature.** None cited.

**Alternatives.** The crossing is the overlap of a decaying negative feature at 58.1 eV with a growing positive one at 57.5 eV, or an upward move of the hole feature.

**Standard practice.** P-8.

**Strongest reading.** The Se-edge crossing happens on the same timescale as the Re-edge decay.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: p. 9; Figs. 2d, 3d
- **Would settle it:** a definition of the diffusion meant and an observable for it; without one the sentence is too vague to test
- **Summary:** No diffusion is measured and the term is undefined; only a coincidence of timescales is offered, so the mechanism is untestable as written.

### D-05: Valence bands more dispersive and delocalised; electrons localised

**Claim (verbatim).** "Our consensus is that the electrons experience very little relative thermalization in energy compared to holes in the Re6Se8Cl2 superatomic crystal, suggesting that the VBs are much more dispersive, with more delocalized electronic states than the CBs." (p. 11); the title has "Electron Localization".

**Internal evidence.** The premise is B-05 and C-04, with the limits given there: the Se electron feature does change, at the same rate as the hole features. The step to dispersion and delocalisation is not made by any measurement; no observable in the paper responds to the spatial extent of a state. The title's "Electron Localization" rests on this sentence alone. In the model fits the two carriers do not differ much in energy spread: at 0.07 ps the holes reach 1.9 eV below the VBM and the Se-edge electrons 1.9 eV above the CBM.

**Literature.** The calculation the paper cites gives in-plane masses of 1.26 m0 for electrons and 0.61 m0 for holes, and calls both sets of bands "relatively flat" [C-001]. A factor of two in mass is in the direction claimed but is not "much more dispersive", and it comes from DFT, not from this experiment.

**Alternatives.** Different sensitivity of the two edges to electron and hole energies; sub-resolution electron cooling; equal decay of both carriers by recombination.

**Standard practice.** P-8, P-13, P-14.

**Strongest reading.** Published DFT gives conduction-band masses about twice the valence-band masses, and the transient data do not conflict with that. The experiment adds no measure of localisation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05, C-04
- **Basis:** paper: p. 11; title; Fig. 3d; pp. 6, 8; C-001
- **Would settle it:** a measurement sensitive to dispersion or spatial extent, or the fitted electron and hole energy distributions against delay with uncertainties
- **Summary:** DFT gives electrons about twice the hole mass, which the data do not contradict, but nothing measured here shows localisation and the electron feature decays like the hole features.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (F-03), D-02 (F-01, F-07)
- Registry changes made in this phase: none
