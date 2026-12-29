# Group E: Processing window and durability

### E-01: Persistence over the processing window

**Claim (verbatim).** "parahydrophobicity persists across a broad laser-processing window" (Abstract)

**Internal evidence.** Fig. 4 shows CA about 129–145° at all settings; the caption states pinning under full inversion throughout. The ranges are moderate for some parameters (power 46–54 %, water 2.6–3.25 mm) and wide for line density (200–700 lpi). Pinning data per setting are not shown.

**Literature.** Not needed.

**Alternatives.** Error bars of ±4–10° would hide changes of that size.

**Standard practice.** State the limits at which the state is lost.

**Strongest reading.** As written, for the ranges in Fig. 4; "broad" should be read as those ranges.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract
- **Summary:** CA stays 130–145° over every tested range.

### E-02: Tunable resistance and decoupling

**Claim (verbatim).** "sheet resistance remains tunable, demonstrating partial decoupling of wetting and electrical responses" (Abstract)

**Internal evidence.** At or next to the default setting the six panels of Fig. 4 give Rs of about 63, 46.5, 38.5, 40, 30.5 and 47 Ω/sq (±1 reading; quoted bars ±2 to ±13). That spread equals the whole line-density tuning range (24 to 46.5 Ω/sq). Against power, speed, PWM and water level there is no consistent trend beyond the scatter (only the 80 mm/s point sits lower). Passes change Rs by more than the bars (30.5, 48.5, 40 Ω/sq) but not monotonically. Line density gives a monotonic rise within one series, with CA flat (Fig. 4c). Fig. 4f's middle point is at 2.92 mm, not exactly 3 mm. The wording "while sheet resistance remains tunable" therefore rests mainly on Fig. 4c.

**Literature.** Fluence changes both conductivity and wetting in air-written LIG [C-001]; the paper shows no air series over the same ranges.

**Alternatives.** Batch-to-batch drift of laser power or water depth; probe placement on a heterogeneous surface.

**Standard practice.** Replicate the default condition across series and show it agrees, or interleave settings (P-3, P-18).

**Strongest reading.** Within one series, line density changes Rs about twofold while CA and pinning stay unchanged.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-001
- **Would settle it:** Line-density series repeated on independent days with a common reference sample, with the same series in air.
- **Summary:** Only line density tunes Rs clearly; nominally identical settings differ by a factor of two.

### E-03: Line density effect

**Check.** Fig. 4c is monotonic with error bars of 2–5 Ω/sq. One series; see E-02 for series-to-series spread.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4, p. 8; Fig. 4c
- **Summary:** Monotonic rise from 24 to 46 Ω/sq in Fig. 4c.

### E-04: Retention after stress tests

**Claim (verbatim).** "The surface also retains its high-adhesion wetting behavior following mechanical loading, thermal treatment, solvent washing, repeated operational cycling" (Abstract)

**Internal evidence.** Fig. S8a,b show CA before and after each test; after acetone and 2-propanol it rises (about 135 → 148° and 138 → 147°). Pinning at 180° is stated for all tests, and Fig. S8d shows drops after cycling. Strain was 2 %, and abrasion one 35 mm stroke at 200 g.

**Literature.** Not needed.

**Alternatives.** Abrasion may not reach the pore surfaces.

**Standard practice.** Number of samples per test (P-15); harsher limits would be optional.

**Strongest reading.** As written, for these test conditions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract
- **Summary:** CA before and after agree within bars or rise; drops stay pinned.

### E-05: Four months of storage

**Check.** Fig. S10 shows CA about 130–136° throughout and states pinning.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.4, p. 9; Fig. S10
- **Summary:** CA flat from day 1 to month 4.

### E-06: Ten fabrication runs

**Check.** Fig. S11 shows the ten values. This concerns wetting; it does not show that Rs reproduces (see E-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.4, p. 9; Fig. S11
- **Summary:** Ten runs shown, all 132–145°.

### E-07: Chemistry after methanol

**Check.** Fig. S9d shows the larger O 1s peak; the table sums to 100 at.%. One measurement each.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4, p. 9; Fig. S9
- **Summary:** Spectra and table agree.

### E-08: Intrinsic property

**Claim (verbatim).** "the parahydrophobicity of UW-LIG is not a transient surface state but an intrinsic property rooted in its water-mediated morphology and oxygen-deficient chemistry" (Sec. 2.4, p. 9)

**Internal evidence.** The state survives washing and storage (Figs. S8, S10).

**Literature.** The water contact angle of metal-supported graphene rises with air exposure and saturates at 92–98° [C-004]; this is attributed to airborne contaminants.

**Alternatives.** Re-adsorbed hydrocarbons after washing and during storage would also give persistence; samples are not measured freshly cleaned under vacuum or inert gas.

**Standard practice.** C 1s of adventitious carbon is hard to separate on graphene; a heat or UV-ozone clean followed by immediate and aged CA would test it (P-9).

**Strongest reading.** The wetting state is stable under the tested handling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4, p. 9; C-004
- **Would settle it:** CA immediately after a mild UV-ozone or anneal clean, then against air exposure.
- **Summary:** Persistence is shown; its origin in intrinsic chemistry is not.

### E-09: Contrast with solvent-sensitive surfaces

**Claim (verbatim).** "Unlike previously reported parahydrophobic LIG surfaces, which lose their high-adhesion wetting state after mild solvent exposure [53]" (Sec. 2.4, p. 9)

**Internal evidence.** One reference is cited.

**Literature.** [53] reports that adding a solvent such as ethanol changes its LIG surface from pinning to rolling [C-003]. It does not show that other reported pinning LIG surfaces do the same.

**Alternatives.** Not applicable.

**Standard practice.** Word the comparison as to the study cited.

**Strongest reading.** Unlike the surface of [53], UW-LIG keeps pinning after the solvents tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** Say "the surface of Ref. [53]", or cite further cases.
- **Summary:** [53] shows this for one kind of LIG surface, not for reported surfaces in general.

## Group E summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
