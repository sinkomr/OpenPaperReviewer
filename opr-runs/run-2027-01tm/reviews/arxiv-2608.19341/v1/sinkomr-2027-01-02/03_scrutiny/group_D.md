# Group D

### D-01: Single crystal to spotty ring

**Claim (verbatim).** "Our in-situ diffraction shows a transition from single-crystal diffraction to a spotty ring indicative of powder-adjacent diffraction scattering under repeated XFEL irradiation" (Sec. 3, p. 5)

**Internal evidence.** The η maps (Fig. 5a-c) show new spots at other azimuths appearing after some thousands of shots. The full 2D frames in Fig. 5d-h are too small to show a change from single spots to rings: lines are visible at shot 1. Fig. 4b,c already show many reflections at shot 0, which is not what an ideal single crystal at 9.7 keV and one orientation would normally give; the initial state is not characterized.

**Literature.** Ref. 18 [C-001] reports splitting and rotation of Bragg spots in Bi2Se3 under XFEL irradiation, consistent with grain formation.

**Alternatives.** Crystal bending, fragments rotating into the Bragg condition, and drift of the illuminated position give new spots too; all are forms of new orientations or of sampling other material.

**Standard practice.** An enlarged pre-damage frame and a late frame side by side would show it (P-10).

**Strongest reading.** New crystallite orientations appear in the probed volume with accumulated pulses.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4b,c, 5
- **Would settle it:** Enlarged 2D frames of the pristine and late states.
- **Summary:** New orientations appear; the single-crystal start and ring formation are not clearly shown.

### D-02: Grain size from micron to nanometer

**Claim (verbatim).** "Williamson-Hall analysis reveals a progressive transformation from single-crystal to nanocrystalline structure, with grain sizes decreasing from micron to nanometer scale." (Abstract)

**Internal evidence.** Three things in the paper conflict with it. (1) Fig. 4a: after about 12 s (29 %) and about 1 s (100 %) the values are about 0 nm, below any possible crystallite size (comparable to an interatomic distance or less); isolated bins jump to 5-55 nm; no value reaches a micron (highest binned mean about 65 nm). So the evolution is not monotonic and the typical late value is not a physical size. (2) Fig. 4b: peak widths stay at 0.18-0.33° (measured, including line width) from shot 0 to 27,000, and the text says broadness is unchanged (p. 5). Scherrer with K = 0.9, λ = 1.278 Å, 2θ ≈ 35°: D = Kλ/(β cos θ). β = 0.33° = 5.8×10⁻³ rad gives D ≈ 21 nm; β = 0.22° gives D ≈ 31 nm, both lower bounds because instrumental width is not removed. D = 10 nm would need 0.69° and D = 1 nm about 7°. Nothing like that appears. (3) Fig. 5a shows discrete spots and empty stretches in η. A 25-µm-radius, 13-µm-deep volume holds about 2.6×10¹⁰ grains of 10 nm, which would give smooth continuous rings.

**Literature.** Ref. 18 [C-001] declines to apply Scherrer analysis to this system because of heating effects and roughly estimates the sizes of rotating grains as sub-micrometer to tens of micrometers, at a much lower fluence than here.

**Alternatives.** The near-zero values could come from the fit or pipeline: sample widths close to the CeO2 instrumental width, unstable intercepts with few reflections (only fits with positive intercept are kept), or a unit slip. The paper shows no WH plot, fit or instrumental width, so the cause cannot be identified.

**Standard practice.** WH needs sample widths clearly above instrumental width, a shown linear plot, and uncertainties on D (P-11, P-15, P-23, P-24). None is given, and negative-intercept fits are dropped without a count (P-18).

**Strongest reading.** Accumulated pulses produce new crystallite orientations (D-01). No nanometre crystallite size is established, and the raw widths argue against sizes below about 20 nm for the dominant diffracting material. A small minority fraction of much finer grains giving weak broad scattering is not excluded.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4a; Fig. 4b; p. 5; Fig. 5a
- **Would settle it:** Show peak profiles against CeO2 widths and WH plots at several shot numbers, with the excluded-fit count; or ex-situ TEM/EBSD of the irradiated rim.
- **Summary:** The unchanged narrow peaks and near-zero fitted sizes are incompatible with the reported nanocrystalline transformation.

### D-03: Quoted sizes by exposure

**Check.** Fig. 4a has no 20 % series (it is 29 %). The '100 nm' starting value is not in the plotted mean (peak about 65 nm; first bin about 13 nm). The values 'sub 10nm' are mostly about 0 nm, and widths in Fig. 4b,c do not support them (D-02).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Fig. 4a-c; p. 5
- **Would settle it:** As for D-02.
- **Summary:** The quoted sizes do not match the plot and conflict with the raw peak widths.

### D-04: Faster transition at higher flux

**Check.** The comparison is between two curves in Fig. 4a whose values are not physical sizes (D-02), from an unstated number of spots. The text itself says the rate 'may depend' on intensity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Fig. 4a
- **Would settle it:** Repeat on several spots with a validated width analysis.
- **Summary:** The dose dependence rests on grain sizes that are not established.

### D-05: Unchanged widths and positions

**Check.** Measured widths in Fig. 4b stay at 0.18-0.33° and peak positions align across shots in Fig. 4b,c. Fig. 4 shows selected shots only, and the Discussion's 'individual rings sharpen' refers to η.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c
- **Summary:** The raw traces show no visible change in width or position.

### D-06: Second pathway as a boundary-density effect

**Check.** Unchanged widths and positions argue against a large change in lattice parameter or phase of the diffracting crystals. They do not show a boundary-density effect; if anything they argue against a large increase in it. Ref. 18 [C-001] reports Bi/Se segregation by EDS after irradiation of the same material, so composition change was not excluded here by diffraction alone.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Fig. 4b,c; Fig. 5; C-001
- **Would settle it:** Post-mortem EBSD/TEM and EDS of the rim.
- **Summary:** The observation cited does not indicate grain-boundary density, which rests on the unestablished sizes.

### D-07: Microstrain change

**Check.** No microstrain value, plot or trend appears anywhere in the paper.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; p. 9-10
- **Would settle it:** Plot ε against shot number with uncertainties.
- **Summary:** Asserted without any data.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
