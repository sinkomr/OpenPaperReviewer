# Scrutiny, Group C: Electrical conductivity and power factor

### C-01: sigma below bulk

**Check.** Every film curve lies below the comparator at all temperatures; the margin shrinks from about a factor 2 at 300 K to 1.1-1.6 at 600 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** All films are below the comparator in Fig. 4.

### C-02: Cause of low sigma

**Claim (verbatim).** "The confined grain size and high density of lattice defects in the films cause strong carrier scattering. This results in carrier mobility that is far lower than that of the bulk material" (Sec. 3)

**Internal evidence.** Neither mobility nor n is measured, for the films or the comparator. Eq. (5) cannot separate them.

**Literature.** Ref. [30] was reached only as a bibliographic record with no abstract [C-014].

**Alternatives.** A lower hole concentration in the films would also give lower sigma together with higher S, which is what Figs. 3-4 show.

**Standard practice.** P-15: Hall measurement.

**Strongest reading.** Lower sigma may come from lower mobility, lower n or both.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3-4, Eq. (5)
- **Would settle it:** Hall mobility of films and comparator.
- **Summary:** No mobility data; lower carrier concentration explains the same pattern.

### C-03: Metal-like sigma(T)

**Check.** Every film and the comparator fall monotonically from 300 to 600 K (films by factors 2.2-2.9).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Monotonic decrease in all series.

### C-04: Phonon scattering lowers mobility

**Claim (verbatim).** "This occurs because increased temperature intensifies lattice vibrations and enhances phonon scattering." (Sec. 3; Sec. 4)

**Internal evidence.** Consistent with sigma(T), but n(T) is unmeasured and grain-boundary transport would more often give mobility rising with T.

**Literature.** Refs. [46-48] were not read; their titles concern Bi2Te3 and SnS calculations or samples.

**Alternatives.** A fall in n(T) or irreversible changes on heating would also lower sigma.

**Standard practice.** P-15: n(T), mu(T) and a heating-cooling cycle.

**Strongest reading.** Phonon-limited mobility is a plausible cause.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Hall n(T) and mu(T) with a cooling branch.
- **Summary:** Plausible and standard, but n(T) and mu(T) are not separated.

### C-05: 616 most sensitive

**Claim (verbatim).** "the 616 nm thick SnS film is most sensitive to temperature changes. Its electrical conductivity drops substantially from 34.2" (Sec. 3, Fig. 4)

**Internal evidence.** Ratios sigma(300)/sigma(600): 616 nm 34.2/11.8 = 2.90; 199 nm 31/10.9 = 2.84; 813 nm about 35/13 = 2.7; 82 nm 33/15 = 2.2. The absolute drops are about 22.4, 20 and 22 x10^3 S/m. The 616 nm lead over 199 and 813 nm is within reading and unstated measurement uncertainty.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-1: uncertainty on sigma.

**Strongest reading.** 616 nm is among the three films with the largest drop.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Uncertainty on sigma.
- **Summary:** The ranking over 199 and 813 nm is a near-tie.

### C-06: 82 and 199 PF minima

**Check.** Fig. 5 reads 13.8 and about 15.3 uW cm-1 K-2 at 600 K. PF = S^2 sigma from Figs. 3-4 reproduces every plotted PF within 0.2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Values match Fig. 5 and recompute from S and sigma.

### C-07: 800 nm PF at 500 K

**Check.** 813 nm reads 29.8 at 500 K, and (377e-6)^2 x 21e3 = 2.98e-3 W m-1 K-2 = 29.8 uW cm-1 K-2 (calculation).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Value agrees with Fig. 5 and with S and sigma.

### C-08: PF non-monotonicity

**Check.** PF is S^2 sigma, so its shape is by construction the product of the two curves; for 813 nm from 450 to 500 K, S^2 rises 11% and sigma falls 5% (calculation). The bump in the thick films is about 3 uW cm-1 K-2 with no stated uncertainty, so it may not be significant.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3-5
- **Summary:** Follows from PF = S^2 sigma; the bump's significance is unshown.

### C-09: PF above bulk

**Claim (verbatim).** "the PF values of the 199 nm, 616 nm, and 813 nm SnS films are generally higher than those of the bulk material" (Sec. 3, Fig. 5)

**Internal evidence.** 616 and 813 nm are above the comparator at all seven temperatures (+9 to +47%). 199 nm is about 5%, 13% and 4% below at 300, 550 and 600 K and 4-12% above from 350 to 500 K (comparator interpolated).

**Literature.** Comparator: hole-doped crystals [C-001].

**Alternatives.** Differences of 5-15% are comparable to typical S and sigma uncertainties, none of which is given.

**Standard practice.** P-1: uncertainties.

**Strongest reading.** The two thick films exceed the comparator; 199 nm straddles it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5; C-001
- **Would settle it:** Uncertainties on PF and repeat films.
- **Summary:** Holds for 616 and 813 nm; 199 nm is below the comparator at three of seven temperatures.

### C-10: Filtering breaks trade-off

**Claim (verbatim).** "at the nanoscale, optimizing the band structure[49] and leveraging the energy filtering effect[50] can effectively break the trade-off between thermoelectric parameters, thereby yielding thermoelectric performance superior to that of bulk materials" (Sec. 3)

**Internal evidence.** The thinnest film, where nanoscale effects should be strongest, has PF 14-26% below the comparator at every temperature. No trade-off analysis (S against n) is possible without n.

**Literature.** Refs. [49, 50] concern half-Heusler and related alloys, read only as records.

**Alternatives.** Differences in doping level between sputtered films and crystals move S and sigma in opposite directions along the usual trade-off.

**Standard practice.** P-16: Pisarenko plot.

**Strongest reading.** The two thick films have higher PF than the crystal comparator; why is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5, 82 nm series
- **Would settle it:** S against n at fixed T compared with the single-band expectation.
- **Summary:** Thinnest film is below bulk PF; no evidence the trade-off is broken.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
