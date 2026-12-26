# Group B: Seebeck coefficient and conductivity

### B-01: positive Seebeck coefficient

**Check.** Read from Fig. 3: every point is positive.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All 28 film points in Fig. 3 lie between 266 and 406 µV/K.

### B-02: p-type conduction

**Check.** The inference is standard and agrees with sputtered SnS elsewhere [C-003]. Reference [31] is about YbB6, not SnS, and adds nothing to it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-003
- **Summary:** A positive Seebeck coefficient is the standard sign of hole conduction, and undoped SnS is normally p-type.

### B-03: comparator called undoped

**Claim (verbatim).** "Compared with undoped bulk SnS materials[32]" (Sec. 3, p. 6)

**Internal evidence.** The comparison curve in Fig. 4 has 69 x 10^3 S/m (690 S/cm) at 300 K, and Fig. 5 gives it a power factor of 31 µW/(cm K^2).

**Literature.** The abstract of [32] describes "hole-doped tin sulfide (SnS) crystals" and a power factor of about 30 µW/(cm K^2) at 300 K before Se is added [C-001], the value plotted here. An undoped SnS crystal has 0.18 S/cm [C-003], some 4000 times less than the plotted curve.

**Alternatives.** The authors may mean "not alloyed with Se". The word printed is "undoped".

**Standard practice.** P-6: the comparison should name composition and axis, because doping alone changes the Seebeck coefficient. A crystal with more holes has a lower Seebeck coefficient for that reason only. A strong doped crystal is a harder ZT target than undoped SnS, which favours the authors, but it removes the basis for reading the higher Seebeck coefficient as a size effect.

**Strongest reading.** The films are compared with a doped, high-performance SnS crystal, along an axis the paper does not state.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-003; paper: Fig. 4, p. 9
- **Would settle it:** The composition, crystal axis and figure in [32] from which the comparison curve was taken.
- **Summary:** Reference [32] reports hole-doped SnS crystals, and the plotted conductivity is thousands of times that of an undoped crystal.

### B-04: Seebeck above the crystal

**Check.** Read from Fig. 3 (±2 µV/K), interpolating the crystal curve. The 82 nm film is +55 µV/K at 300 K, +4 at 500 K, -7 at 550 K and -17 at 600 K, so "generally" is fair for the set.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Three films lie 53-107 µV/K above the comparison curve throughout; the 82 nm film does so up to 500 K and falls below it at 550-600 K.

### B-05: Seebeck rises with thickness

**Check.** Read from Fig. 3. The order holds at every temperature, with 616 and 813 nm within 10 µV/K. One film per thickness is measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** At 300 K the values are 266, 309, 318 and 314 µV/K for 82, 199, 616 and 813 nm; the last two are level.

### B-06: carrier concentration explains the thickness trend

**Claim (verbatim).** "the improved crystallinity and reduced carrier concentration associated with increased thickness favor an enhanced Seebeck coefficient" (Sec. 3, p. 8)

**Internal evidence.** No diffraction or Hall data are given. Nearly equal conductivities (Fig. 4) with different Seebeck coefficients could mean fewer, more mobile carriers in thick films.

**Literature.** Eq. (4) is the degenerate, metallic form; at 266-406 µV/K these films are non-degenerate, though the sign of the trend is the same.

**Alternatives.** Composition or phase varying with deposition time; strain; a different substrate share. None is excluded.

**Standard practice.** P-27: a Hall measurement is the ordinary test.

**Strongest reading.** The trend is consistent with fewer carriers in thicker films.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2, pp. 4-5, no diffraction or Hall data
- **Would settle it:** Hall carrier density and X-ray diffraction for each film.
- **Summary:** Plausible, but neither crystallinity nor carrier concentration was measured.

### B-07: high-temperature reversal

**Claim (verbatim).** "The rate of increase for the 82 nm sample slows down, while the 199 nm sample even shows a decline after 550 K." (Sec. 3, p. 8)

**Internal evidence.** For 82 nm the steps per 50 K are +4, +5, +5, +4, +6 and +13 µV/K: the last is the largest. For 199 nm the values are 361, 355 and 373 µV/K at 500, 550 and 600 K: the dip is between 500 and 550 K, followed by the largest rise of the curve.

**Literature.** None needed.

**Alternatives.** A single low point at 550 K is what scatter of about 3% would give.

**Standard practice.** P-3: no uncertainty is given for the Seebeck data.

**Strongest reading.** One film shows a 6 µV/K dip at 550 K; no film declines at the top of the range.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3, p. 7
- **Would settle it:** Corrected text, or repeat runs showing whether the 550 K point of the 199 nm film is reproducible.
- **Summary:** In Fig. 3 the 82 nm film rises fastest above 550 K and the 199 nm film rises, not falls, after 550 K.

### B-08: bipolar contribution

**Claim (verbatim).** "contributes significantly to this decline" (Sec. 3, p. 8)

**Internal evidence.** A bipolar contribution should lower the Seebeck coefficient more at 600 K than at 550 K and raise conductivity. Fig. 3 and Fig. 4 show the opposite for the 199 nm film.

**Literature.** SnS has a relatively wide gap, about 1.2 eV [C-009]; at 600 K (kT = 52 meV) that is about 23 kT, so intrinsic excitation is weak.

**Alternatives.** Measurement scatter.

**Standard practice.** P-7.

**Strongest reading.** No bipolar signature is visible in these data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: Fig. 3, p. 7
- **Would settle it:** Seebeck and conductivity data to higher temperature, with repeats.
- **Summary:** The decline it explains is one 6 µV/K dip that reverses at 600 K, whereas bipolar conduction grows with temperature.

### B-09: largest Seebeck coefficient

**Check.** Fig. 3 reads 406 ± 2 µV/K for the 616 nm film at 600 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The figure shows the same value; no uncertainty is given.

### B-10: conductivity below the crystal

**Check.** Read from Fig. 4: 31-35 against 69 x 10^3 S/m at 300 K, and 11-15 against 17 x 10^3 S/m at 600 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** True at every temperature in Fig. 4: about half at 300 K, 65-90% at 600 K.

### B-11: much lower mobility

**Claim (verbatim).** "This results in carrier mobility that is far lower than that of the bulk material" (Sec. 3, p. 8)

**Internal evidence.** From the plotted data and the weighted-mobility formula [C-005], at 300 K: 82 nm, 322; 199 nm, 498; 616 nm, 610; 813 nm, 596; crystal, 356 cm^2/(V s). For 616 nm: resistivity 2.92 mΩ cm, S/(86.3 µV/K) = 3.685, so 331/2.92 x exp(1.685) = 610.

**Literature.** Sputtered SnS films have measured Hall mobilities of 2.3 and 13 cm^2/(V s), against about 90 for undoped crystals [C-003].

**Alternatives.** Lower conductivity follows equally from fewer carriers, which the higher Seebeck coefficient suggests: in the non-degenerate limit exp((318-211)/86.2) = 3.5 times fewer in the 616 nm film for equal band parameters. Fewer carriers alone would then cut conductivity 3.5 times, not the 2 times observed, so mobility or mass must also be more favourable in the film, not less. Weighted mobility includes the effective mass, so a much heavier mass could hide a lower mobility; the paper shows no evidence for one.

**Standard practice.** P-27. Weighted mobility above that of a good single crystal in a columnar polycrystalline film is itself surprising and needs explaining (P-14).

**Strongest reading.** The films conduct less than the crystal. Whether from fewer or slower carriers is not shown; the data lean to fewer.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3 and 4, pp. 7 and 9; C-005
- **Would settle it:** Hall mobility of each film.
- **Summary:** No mobility was measured, and the weighted mobility from the paper's own data is higher in three films than in the crystal.

### B-12: conductivity falls with temperature

**Check.** Exponents from the 300 and 600 K points: -1.14, -1.51, -1.54 and -1.43 for 82, 199, 616 and 813 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Every curve in Fig. 4 falls monotonically, roughly as T to the power -1.1 to -1.5 for the films.

### B-13: conductivity values of the 616 nm film

**Check.** S²σ from the text values is 34.6 and 19.5 µW/(cm K²) at 300 and 600 K, against 34.6 and 19.8 plotted. "Most sensitive" is by a hair: the 199 nm film falls by 2.84 times and this one by 2.90.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** The values agree with Fig. 4 and reproduce the plotted power factor.

## Group B summary

- Verdicts: 8 Supported, 0 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04, B-05, B-12
- Registry changes made in this phase: none
