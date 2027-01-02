# Phase 3: Group D: Crystallization interpretation

### D-01: first real-time observation of fcc formation

**Claim (verbatim).** "we present the first real-time observation of the picosecond-scale arrangement of gold atoms into a face-centered cubic crystalline structure, initiated from the liquid phase." (Abstract)

**Internal evidence.** **Size** (assumes 'intensity' is the fitted integrated intensity and that regions add in proportion to their probe share). Only the coexistence region (10±5 % of the probe) can melt and refreeze; fully melted gold gives no Bragg signal and unperturbed solid is stated to be unchanged (p. 5). The plotted intensity swings from -0.24 (5.3 ps) to -0.47 (9.8 ps), 0.23 of the unpumped intensity. Even if that region's whole Bragg intensity went from zero to full, the swing could not exceed 0.10 (0.15). With the paper's own simulated swing for that region, at most about 0.16 (Fig. 4c; its solid fraction, Fig. 4e, swings similarly), the expected value is 0.10 x 0.16 ≈ 0.016: about 15 times (roughly 9-30 for 5-15 %) smaller than observed. A larger fraction does not rescue it: the c-Au baseline loss (0.41) with a region losing about 0.85 limits that fraction to about 0.48, giving at most 0.48 x 0.16 ≈ 0.08. The S(q) integral falls from 0.82 to 0.48, about 40 %, although the melted centre (45 %) is a steady liquid signal and a 10 % region could change the total by only a few per cent.

**Authors' likely reply.** A diffuse liquid signal in antiphase cannot come from tilt. But that signal is noisy (Fig. 3e-h) and too large for the coexistence region; the other regions do not cycle in the paper's simulations (Fig. 4d,f).

**Literature.** Mo et al. see coexistence in this regime without reporting cycling [C-003].

**Alternatives.** Coherent breathing changes the excitation error of single-crystal reflections and so their intensity with no phase change [C-002]; it can act on the whole weakly excited solid (about 40 % of the probe), and would be averaged out in a powder, as seen for p-Au. Nothing in the paper excludes it: no sub-melting fluence run, no tilt series. The simulated width test (SI 2.1) is kinematic and on an ideal periodic slab, so does not address film tilt or buckling.

**Standard practice.** P-4, P-5, P-11, P-12: a below-threshold c-Au control is the decisive missing measurement.

**Strongest reading.** Single-shot UED records a c-Au Bragg intensity and diffuse signal that vary on a 7-8 ps scale after FEL excitation; that this is crystallization is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 2f, Fig. 4c, SI Table 5; C-002
- **Would settle it:** Repeat on c-Au at a fluence too low to melt anywhere; an oscillation that persists is not crystallization.
- **Summary:** The oscillation is far larger than the melting region can produce, and a non-melting explanation is untested.

### D-02: 10-14 ps rise is evidence of crystallization

**Claim (verbatim).** "The rise in the electron diffraction peak between the 10 and 14 ps delays, concomitant with the attenuation of the liquid S(q) peak as shown in Fig. 3, represents the experimental evidence for picosecond crystallization in gold." (Conclusions, p. 11)

**Internal evidence.** The rise from 10 to 14 ps is -0.47 to -0.36 (0.11), with the S(q) integral from 0.82 to 0.48. 0.11 is about the whole share of the coexistence region (0.10, at most 0.15), and about seven times the 0.016 expected from the simulated swing. **Size** (assumes integrated intensity, added in proportion to probe share). Only the coexistence region (10±5 % of the probe) can melt and refreeze; fully melted gold gives no Bragg signal and unperturbed solid is stated to be unchanged (p. 5). The plotted intensity swings from -0.24 (5.3 ps) to -0.47 (9.8 ps), 0.23 of the unpumped intensity. Even if that region's whole Bragg intensity went from zero to full, the swing could not exceed 0.10 (0.15). With the paper's own simulated swing for that region, at most about 0.16 (Fig. 4c), the expected value is 0.10 x 0.16 ≈ 0.016: about 15 times (roughly 9-30 for 5-15 %) smaller than observed. A larger fraction does not rescue it: the c-Au baseline loss (0.41) with a region losing about 0.85 limits that fraction to about 0.48, giving at most 0.48 x 0.16 ≈ 0.08. The S(q) integral likewise swings by about half its value (0.82 to 0.48), while the melted centre (45 %) is a constant liquid signal.

**Literature.** none beyond D-01.

**Alternatives.** Excitation-error modulation by breathing [C-002]; sample-position scatter. The diffuse-signal change is itself noisy (C-08) and is too large for the coexistence region. The antiphase of the two signals, the authors' strongest point, therefore does not fit their own region shares.

**Standard practice.** P-4, P-7.

**Strongest reading.** Bragg and diffuse signals change in opposite directions between 10 and 14 ps.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 2f, 3i, 4c; p. 5; C-002
- **Would settle it:** Spatially select the coexistence annulus (small probe or annular pump) and include a below-threshold control.
- **Summary:** The rise needs nearly the whole 10 % coexistence region to reorder, far more than the paper's simulation gives.

### D-03: liquid nuclei form fcc on ps scale, demonstrated

**Claim (verbatim).** "We have demonstrated through an unprecedented experimental approach, corroborated by large-scale simulations, that liquid nuclei embedded in a nanometric slab of c-Au can organize themselves to form an fcc crystalline structure on a picosecond time scale." (Conclusions, p. 10)

**Internal evidence.** The experimental support is D-02, which is not established. The simulations (Figs. 4, 5, 7) do show liquid nuclei in the bulk of a c-Au slab disappearing on compression, embedded in solid, so this is regrowth within a crystal rather than nucleation from a melt.

**Literature.** Homogeneous and heterogeneous melting near threshold are expected from this model class [C-006].

**Alternatives.** See D-01.

**Standard practice.** P-7, P-8.

**Strongest reading.** In TTM-MD simulations, small liquid regions inside a gold crystal refreeze during the compression phase; the experiment has not demonstrated this.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2f, 4, 7
- **Would settle it:** The control of D-01.
- **Summary:** Holds for the simulation only; the experiment does not demonstrate it.

### D-04: first-order transitions in 3.8 ps

**Claim (verbatim).** "The breathing period in the c-Au sample is measured as 7.6 ps, indicating that first order phase transitions in the c-Au sample could occur in just 3.8 ps." (Conclusions, p. 10)

**Internal evidence.** 3.8 ps is half the fitted period. Half a period is a property of the imposed oscillation, not a measured transition time; delay points after 10 ps are 3-10 ps apart.

**Literature.** none.

**Alternatives.** See D-01.

**Standard practice.** P-13.

**Strongest reading.** If phase changes followed the breathing, each half-cycle would last about half a period.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: p. 10, p. 15
- **Would settle it:** Dense sampling of several periods after D-01 is settled.
- **Summary:** It assumes the unestablished recrystallization and is half of a fit period.

### D-05: no periodic crystallization in p-Au

**Claim (verbatim).** "we have observed that periodic ultrafast crystallization does not occur in polycrystalline gold." (Conclusions, p. 11)

**Internal evidence.** Model A does not improve the p-Au fits and the p-Au points are smooth (SI Tables 3-4). Sampling is about 5 ps after 7 ps and ends near 25 ps. The simulated p-Au solid fraction also evolves without oscillation (Fig. 5b).

**Literature.** none.

**Alternatives.** Smaller oscillation than the noise; a 20 nm film has a different period.

**Standard practice.** P-10.

**Strongest reading.** No oscillation is resolved in p-Au within the noise and delay sampling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Tables 3-4
- **Would settle it:** Quote an upper limit on the p-Au oscillation amplitude.
- **Summary:** Non-detection within noise, not proof of absence.

### D-06: single crystal is prerequisite

**Claim (verbatim).** "employing monocrystalline gold samples, which sustain coherent acoustic modes throughout the probed volume, is an essential prerequisite for achieving the picosecond recrystallization described in this study." (Conclusions, p. 11)

**Internal evidence.** p-Au and c-Au differ in grain structure, thickness (20 vs 15 nm), support, supplier and data sampling; only one of each was measured. The paper's simulations are a more controlled comparison: at 0.18 MJ/kg the simulated p-Au film shows a smooth solid fraction and c-Au an oscillating one (Fig. 5, p. 9), for one grain structure.

**Literature.** none.

**Alternatives.** Orientation averaging in a powder would hide an excitation-error oscillation [C-002]; thickness and damping differences.

**Standard practice.** P-4.

**Strongest reading.** In the simulations, one nanocrystalline film shows no cyclic recrystallization where the single crystal does; in experiment the oscillation was seen only in the single-crystal foil.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, p. 9, Fig. 5b, p. 11
- **Would settle it:** Films of equal thickness and controlled grain size at several fluences.
- **Summary:** Simulations support a contrast for one grain structure; they and one foil of each kind do not show single crystals are required.

### D-07: p-Au broadening from grain shrinkage

**Check.** Grain shrinkage is read from simulated snapshots (Fig. 6); the paper says simulated p-Au peaks are too noisy to analyse (p. 9), so the simulation does not show the broadening, and no grain size or Scherrer estimate is given. Plausible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** A Scherrer estimate of the grain-size change from the measured 11 % width change.
- **Summary:** Plausible mechanism; no computed or measured width or grain-size comparison.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
