# Group D: g-tensors

### D-01: layer dependence

**Claim (verbatim).** "We measure and model the g-tensors and find that they depend on the layer" (Abstract)

**Internal evidence.** gz = 6.821(23), 6.877(29) upper against 10.545(20), 10.59(3) lower (Fig. 3e). Diagonalizing the G matrices of Table S4 reproduces gz and the in-plane values of Fig. 3e to the last digit or within 0.4° in azimuth.

**Alternatives.** A field calibration error would scale all dots alike; the two layers were measured with the same magnet and simultaneously for D3 with D4L and D4 with D3L (SI 6.1).

**Strongest reading.** In this device the two layers have clearly different gz.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e, Table S4, Fig. S14
- **Summary:** gz differs by about 3.7 between layers, far above fit uncertainty, and recomputes from Table S4.

### D-02: occupancy dependence

**Claim (verbatim).** "find that they depend on the layer and on the charge occupation" (Abstract)

**Internal evidence.** Fig. 4 and Tables S6, S9 show in-plane axis rotation and principal-value changes with hole number in all four upper dots; the neighbour measurements show much smaller changes. Only upper-layer dots were loaded with more holes.

**Alternatives.** Loading more holes also changes gate voltages, and Δϕ at fixed occupancy differs strongly between voltage settings (D4 single hole: 90.4, 114.0 and 164°). The change with occupancy within one series is still much larger than the neighbour control's 2°.

**Strongest reading.** Upper-dot g-tensors differ between 1, 3 and 5 hole settings.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4, Tables S6, S9
- **Summary:** Occupancy settings give clearly different g-tensors in four upper dots; voltage settings also contribute.

### D-03: similar in-plane anisotropy

**Check.** From Fig. 3e, gy/gx is 1.47 (D3) and 1.95 (D4) upper against 2.73 (D3L) and 2.86 (D4L) lower; gy - gx is 0.086 and 0.145 against 0.215 and 0.223. Both layers are anisotropic, but not similarly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Would settle it:** stating the narrower comparison (both layers have small, anisotropic in-plane g-factors).
- **Summary:** In-plane anisotropy ratios are about 1.5-2 upper and 2.7-2.9 lower.

### D-04: cause of larger gz

**Claim (verbatim).** "We attribute the larger gz in the lower layer to the weaker confinement of the lower-layer dots, vertically from the thicker quantum well and laterally from the larger distance to the gate electrodes" (Sec. III)

**Internal evidence.** One heterostructure: thickness, gate distance, strain, electric field and dot size all differ together between layers. The model has 14 parameters against 9 measured quantities, fits D3 and D3L only, and is stated to be underdetermined (SI 8). Its exact fits need a larger strain heavy-hole-light-hole splitting in the lower well (15-30 meV) than in the upper (6-13 meV) (SI 8.2), and increasing the splitting raises gz. Individual parameters can be shared between layers (SI 8.4). The fit also requires the lower dot's lateral confinement lengths to be at least those of the upper dot (SI 8), so weaker lateral confinement is partly imposed. No calculation varies well thickness or gate distance alone.

**Alternatives.** Strain or vertical field differences could produce the gz difference; nothing excludes them. Reviewer estimate (infinite square well, heavy and light masses from Luttinger γ1 = 13.35, γ2 = 4.25; speculative): the confinement heavy-light splitting is about 6.39 eV·nm²/L², 64 meV at 10 nm against 25 meV at 16 nm. In the SI's own trend (smaller splitting, lower gz) thickness alone could then act opposite to the attribution. A finite well, interface shape and the field would change the numbers.

**Standard practice.** An attribution to one variable normally shows that variable changed alone, in experiment or model (P-8, P-28).

**Strongest reading.** The layers differ in gz, and a model with different parameters per layer can reproduce it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: SI 7, SI 8, Fig. 3e
- **Would settle it:** a model run changing only well width (and only gate distance) with all else fixed, or measurements on heterostructures differing in one of them.
- **Summary:** Several layer properties differ together; the underdetermined model does not isolate confinement.

### D-05: model reproduces the g-tensors

**Check.** Exact fits exist for D3 and D3L principal values, tilts and relative in-plane angle (SI 8). Fourteen parameters against nine quantities, absolute azimuth not fitted, D4 and D4L not fitted at single-hole occupancy in this joint fit. This shows consistency of the model with the data, not a prediction; SI 8 says the parameters are not uniquely determined, the main text does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI 8
- **Would settle it:** a held-out prediction, for example D4/D4L with D3/D3L parameters.
- **Summary:** The fit reproduces one dot pair with more parameters than data.

### D-06: layer difference exceeds in-layer spread

**Check.** Upper gz spans 6.82-6.88 at single hole (6.1-6.9 over all occupancies and settings, Table S9) against 10.55-10.59 lower. Two dots per layer at single hole.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e, Table S9
- **Summary:** The gap between layers is far larger than any in-layer spread shown.

### D-07: thickness and proximity as design tools

**Claim (verbatim).** "pointing to the quantum-well thickness and the proximity to the gate electrodes as viable tools to engineer the out-of-plane g-factor." (Sec. III)

**Internal evidence.** Rests on D-04: two layers of one stack, where both named variables change together with strain and field.

**Alternatives.** As in D-04.

**Strongest reading.** Layers of a stack can have different gz; which design variable controls it is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Sec. III, SI 8
- **Would settle it:** gz against well width and cap thickness across wafers or in a single-variable model.
- **Summary:** Neither variable was varied alone.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
