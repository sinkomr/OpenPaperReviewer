# Group F: J-E characteristics

### F-01: Schottky emission and barrier heights

**Claim (verbatim).** "Electric field dependent charge transport properties obeyed the Schottky emission mechanism, yielding electrode and sample interface barrier height of 0.27 – 0.74 eV" (Abstract; Sec. 3.6.2; Fig. 12)

**Internal evidence.** Slope s = sqrt(q/(4 pi eps0 eps_r))/(kT/q). At 300 K, s = 0.0210 gives eps_r = 0.0049, and Table 5 lists 1.5e-3 to 9.7e-3. Table 5 barriers are 0.65 to 0.74 eV; the lower value in the abstract, 0.27 eV, is not tabulated. A relative permittivity below 1 is unphysical; for eps_r = 5 the slope would be 6.6e-4, about 20 to 30 times smaller than observed. The slopes are close to those of the power law of Fig. 11 alone (d ln J / d sqrt(E) = 2m/sqrt(E)): BM 200 K 0.0205 against 0.0208, B09E01 300 K 0.0147 against 0.0158, B08E02 300 K 0.0142 against 0.0149. Schottky slopes should also grow 1.5 times from 300 to 200 K; observed forward-branch ratios are about 0.96 to 1.2 (B10E02: 0.46).

**Literature.** [C-004] describes the electrode-limited analysis; it does not rescue an unphysical parameter.

**Alternatives.** Near-ohmic bulk conduction (m mostly 1.1 to 1.5), which needs no barrier. With 0.5 mm samples the field is a bulk field; an interface barrier would be set by the voltage across the depletion layer, not E = V/t.

**Standard practice.** P-12.

**Strongest reading.** J rises slightly faster than linearly with E. The barrier values come from intercepts of an inapplicable model.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table 5, Figs. 11 and 12
- **Would settle it:** Thickness and electrode-metal dependence of J at fixed field.
- **Summary:** The fitted permittivity is below 0.01, which rules out the model used.

### F-02: Poole-Frenkel trap barrier

**Claim (verbatim).** "and the Poole–Frenkel emission mechanism, providing trap barrier height of 0.18 - 0.40 eV." (Abstract; Sec. 3.6.2; Fig. S3)

**Internal evidence.** Table 5 eps_r = 0.29 to 1.57, five of six below 1. Sec. 3.6.2 concludes that "P-F mechanism is not a suitable mechanism to explain the J-E characteristic at higher electric fields", yet the abstract reports its barrier as a result, and p.22 again says bulk conduction "is affected by Poole–Frenkel emission". Table 5 permittivities match r = 1 in eq. 3 (checked on BM from Fig. S3); r up to 2 would lower them further. Table 5 gives 0.28 to 0.34 eV; the abstract range 0.18 to 0.40 eV is not tabulated.

**Alternatives.** Near-ohmic conduction.

**Standard practice.** P-12.

**Strongest reading.** No trap depth is established from the J-E curves.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 3.6.2, Table 5
- **Would settle it:** Temperature-dependent PF analysis giving a permittivity consistent with an independent measurement.
- **Summary:** The body says Poole-Frenkel is not suitable, and its permittivities are mostly below 1.

### F-03: Power-law exponents and SCLC

**Check.** Fig. 11 gives 0.63, 0.77, 0.77, 0.99 on reverse branches and 1.10 to 1.68 elsewhere; the paper notes the sub-unity values in the next sentence. Mostly m is near 1, which indicates near-ohmic conduction rather than space-charge limitation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 11
- **Summary:** Several reverse-branch exponents are below 1.

### F-04: Switching and inductive-capacitive transition

**Claim (verbatim).** "The J-E hysteresis loops and resistive switching behaviors undergo a transition from inductive (memristive) to capacitive polarization characteristics depending on the measuring temperature and Eu/Ba ratio in the material." (Conclusions; Sec. 3.6.2; Fig. 10)

**Internal evidence.** One sweep at one rate (2 kV/m/s). Loop offsets and minima away from E = 0 are present. The class of samples said to have no loop at 100 K (BM, B09E01, B10E02) has no 100 K data in Fig. 10. Charging current estimate for eps_r = 100 (assumed): C = 68 pF, dV/dt = 1 V/s, J about 2e-6 A/m2, comparable to the smallest currents measured.

**Alternatives.** Dielectric charging and relaxation, pyroelectric or thermal drift, self-heating; none excluded.

**Standard practice.** Switching claims need retention and endurance (P-3, P-7).

**Strongest reading.** J-E loops show hysteresis whose size and shape depend on sample and temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 10, Sec. 2.2
- **Would settle it:** Sweep-rate dependence, repeated cycles, and set/read retention tests.
- **Summary:** Temperature-dependent hysteresis is shown; switching states and their nature are not.

### F-05: Barrier from work-function mismatch

**Claim (verbatim).** "resulted in Schottky barrier formation and exhibited non-linear increase of current density at higher electric fields." (Sec. 3.6.2, p.21)

**Internal evidence.** A 1.5 to 2.7 eV mismatch with Ag (4.26 eV) against fitted 0.65 to 0.74 eV barriers; for the claimed p-type material the relevant hole barrier would be larger still. No electrode variation.

**Alternatives.** Bulk conduction.

**Strongest reading.** Ag contacts were used.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.4, Table 5
- **Would settle it:** Vary the electrode metal.
- **Summary:** The quoted work functions would imply barriers far from those fitted.

## Group F summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
