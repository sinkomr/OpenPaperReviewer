# Group E: Atomistic simulations

### E-01: EAM at ambient pressure

**Check.** Fig. 3a: 0.0028 against 0.0025 at 10 K and 0.0096 against 0.0080 at 295 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** Diamonds lie 14-20% above the data with a similar slope.

### E-02: one factor for MACE

**Claim (verbatim).** "After a single rescaling λ = 1/1.93, it describes the full temperature dependence [crosses in Fig. 3(a)]." (Sec. III B, Fig. 3a)

**Internal evidence.** Read from Fig. 3a: scaled MACE/data = 0.0019/0.0025 at 10 K, 0.0020/0.0025 at 40 K, 0.0025/0.0029 at 70 K, and about 0.95-1.0 from 160 K up.

**Literature.** Systematic softening of universal potentials is documented [C-006].

**Alternatives.** A frequency error s gives σ² ∝ 1/s at T → 0 and ∝ 1/s² at high T, so no single factor on σ² can fit both; the raw ratios 1.5 and 1.9 in the text show this.

**Standard practice.** Rescale the frequencies, not σ² (P-11). (P-11)

**Strongest reading.** The scaled result agrees within about 5-10% above 100 K and is about 20% low below 40 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Would settle it:** Replot with frequencies multiplied by one factor.
- **Summary:** The scaled crosses are about 20% below the data at 10-40 K.

### E-03: EAM fails for ω and β

**Claim (verbatim).** "An embedded-atom potential fails to stabilize ω and β" (Abstract; Sec. III E, V)

**Internal evidence.** The evidence is described as imaginary phonons and collapse in Monte Carlo "(SM)". None is in the main text.

**Literature.** The potential's abstract describes fitting to phase transitions [C-009]; it does not settle behaviour at 20-50 GPa.

**Alternatives.** Implementation or volume choice cannot be checked.

**Standard practice.** P-1: supply the phonon dispersions. (P-11)

**Strongest reading.** Not assessable.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Sec. III E
- **Would settle it:** The supplementary phonon dispersions and trajectories.
- **Summary:** The phonons and Monte Carlo runs are only in the missing supplement.

### E-04: MACE keeps all three structures

**Claim (verbatim).** "whereas the universal machine-learned potential MACE-MPA-0, after correction of its phonon softening, stabilizes all three phases" (Abstract; Sec. III E)

**Internal evidence.** Sec. III E: all six simulated structures stay intact in 2-ps MD at 295 K, no atom displaced more than 0.8 Å. The only correction described is a factor on σ² (λ, λMD), which changes no force or energy, so "after correction" does not apply to stability.

**Literature.** Universal potentials have systematic errors [C-006]. Sec. III E itself reports a weak long-wavelength shear instability in harmonic phonons of α at the 13.8 GPa volume, which a 2-ps run in a small cell need not show.

**Alternatives.** Metastability in a short, small run explains survival without the right relative stability; the same section reports that ω stays below β in enthalpy to 50 GPa (E-10).

**Standard practice.** Dynamical stability is shown by phonons or long MD, thermodynamic stability by free energies (P-11). (P-11)

**Strongest reading.** With no correction, MACE-MPA-0 keeps the hcp, ω and bcc structures intact in short MD runs at the experimental volumes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III E
- **Would settle it:** Phonon dispersions of the three phases and free-energy boundaries.
- **Summary:** The structures survive 2 ps of MD, which is not thermodynamic stability, and the named correction cannot affect stability.

### E-10: MACE reproduces phase stability

**Claim (verbatim).** "reproduces the phase stability and the magnitude of σ 2" (Sec. V, p. 5)

**Internal evidence.** Sec. III E states that the static enthalpies "keep ω below β up to 50 GPa", that the potential "lacks the driving force of the ω → β transition", and that it favors ω over α above about 10 GPa. The experiment puts β above about 35 GPa, and Sec. I quotes an equilibrium α-ω boundary near 2-3 GPa. The σ² half of the sentence is judged under E-05.

**Literature.** Published diffraction gives ω→β at 35 GPa [C-001].

**Authors' best reply.** "Phase stability" means that the three structures stay stable, as in the abstract's "stabilizes all three phases", in contrast to the EAM potential. In ordinary usage it means which phase is stable where, and Sec. III E says the potential "lacks the driving force of the ω → β transition"; the narrower meaning is what E-04 judges.

**Alternatives.** Static enthalpy omits entropy, which could shift a boundary; no free energy is given that would restore it. The α–ω crossover near 10 GPa is close to observed onsets [C-003], so the contradiction rests mainly on ω→β.

**Standard practice.** Compare computed with measured boundaries (P-11). (P-5, P-11)

**Strongest reading.** The potential does not reproduce the measured phase sequence; it only keeps the three structures metastably intact.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III E
- **Would settle it:** Free-energy boundaries against 2-3 GPa and about 35 GPa.
- **Summary:** The paper reports ω below β to 50 GPa and ω favoured over α only above 10 GPa.

### E-05: MACE σ² magnitude

**Claim (verbatim).** "gives the right magnitude of σ 2" (Abstract; Sec. III E, Fig. 4a)

**Internal evidence.** λMD = 0.71 is fixed at 2.1 GPa, so that star agrees by construction. Read from Fig. 4a, simulation/data - 1: -24% (13.8), -21% (20.4), -35% (31.6), -16% (37.2), -28% (50.4). Dividing the stars by 0.71 gives the unscaled MD: +41% (2.1), +7% (13.8), +11% (20.4), -8% (31.6), +18% (37.2), +1% (50.4).

**Literature.** Not applicable.

**Alternatives.** The one-point calibration is not needed for the order of agreement: away from 2.1 GPa the unscaled values are closer to the data than the scaled ones. The claim therefore does not rest on the fitted factor.

**Standard practice.** Quote the deviations and MD error bars (P-11); this is a note.

**Strongest reading.** Simulated σ² is within about 35% of the data after scaling, and within about 40% without it, which is the right magnitude. It says nothing about the pressure trends, judged in E-06 to E-08.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** Simulated and measured σ² agree within about 35% after scaling and 40% without.

### E-06: MACE sign of softening

**Claim (verbatim).** "and the sign, but not the size, of the α softening" (Abstract; Sec. III E)

**Internal evidence.** Harmonic MACE predicts a 22% decrease of σ² from 2.1 to 9.7 GPa (data: increase). MD gives +7% from 2.1 to 13.8 GPa (data +40%). No statistical uncertainty, cell size or equilibration is given for 2-ps runs.

**Literature.** Not applicable.

**Alternatives.** A +7% difference may be sampling noise; not tested.

**Standard practice.** Error bars from block averages or repeated seeds (P-11). (P-11)

**Strongest reading.** One of the two MACE calculations gives an increase of the right sign and about a fifth of the size.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III E, Fig. 4a
- **Would settle it:** MD at all four α pressures with statistical errors.
- **Summary:** Only anharmonic MD gives the sign, by +7% with no uncertainty; harmonic phonons give the opposite sign.

### E-07: MACE misses ω trend

**Claim (verbatim).** "and misses the ω anomaly" (Abstract; Sec. III E)

**Internal evidence.** Stars fall from 0.0063 to 0.0057 while data rise from 0.0080 to 0.0087 Å².

**Literature.** Not applicable.

**Alternatives.** MD noise could be of order the 10% but would not restore agreement in level.

**Standard practice.** No MD uncertainty. (P-11)

**Strongest reading.** MD does not reproduce the flat or rising ω σ².

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** MD σ² falls 10% where the data rise.

### E-08: MD β stiffening

**Check.** 0.0064 to 0.0043 (-33%) against 0.0076 to 0.0060 (-21%): same direction, simulation steeper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** Stars and data both fall, by about 33% and 21%.

### E-09: MACE enthalpies

**Check.** Evidence is only in Supplemental Fig. S2, which was not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III E
- **Would settle it:** the missing supplementary material.
- **Summary:** The enthalpy figure was not available.

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
