# Phase 3: Group A, samples and characterisation

### A-01: porosity by sample

**Claim (verbatim).** "samples 1–3 show rather similar porosity of 12.6–13.6 %; given standard deviations of 3–4 %, the differences between them are not significant. Sample 4 is markedly more porous (18.7 ± 1.5 %)." (§3.1, Table 2, p. 9)

**Internal evidence.** Table 2 area ratios recompute: 15.98/117.85 = 13.56 %, 4.85/38.55 = 12.58 %, 4.20/31.93 = 13.15 %, 4.07/21.78 = 18.69 %. S4 minus S3 is 5.5 points against SDs of 1.5 and 3.2.

**Literature.** No outside source is needed for this check.

**Alternatives.** The S4 excess could depend on which fields were imaged (S4 has the smallest analysed area, 21.8 mm²).

**Standard practice.** A field count and a test or interval are needed to call differences significant or not (P-11, P-14).

**Strongest reading.** Sample 4 has the highest measured porosity; samples 1–3 are close to one another.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2, p. 9
- **Would settle it:** Report the number of cross-section fields per sample and the per-field values.
- **Summary:** Means and ratios recompute, but the number of images behind each ± is not given, so significance cannot be judged.

### A-02: anneal above Af

**Check.** Quoted Af of up to 105.2 °C and the Fig. 2b heating peaks ending below about 110 °C give a margin of roughly 45 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Af of at most 105.2 °C leaves about 45 K margin.

### A-03: room-temperature phase state

**Claim (verbatim).** "The DSC curves of the four deposits nearly coincide, so that the transforming NiTi matrix is martensitic at room temperature in all of them" (§3.2, p. 10)

**Internal evidence.** Table 3, measured at room temperature, gives B2 austenite of 48.0, 43.2, 27 and 39.5 wt% beside 39.9, 25.8, 39 and 26.0 wt% B19′. So B2 is the larger NiTi phase in samples 1, 2 and 4. Fig. 14b is an austenite [100] pattern from sample 1, and p. 27 speaks of "retention of B2 at room temperature". The sentence says the "transforming" matrix, and p. 27 ties retained B2 in the sample 1 lamella to a Ni-rich matrix, so B2 that does not transform falls outside the claim as worded. What the sentence cannot carry is a common room-temperature phase state for the deposits: B19′ is 45, 37, 59 and 40 % of the NiTi (B2 + B19′) in samples 1–4.

**Literature.** No outside source is needed for this check.

**Alternatives.** Coinciding DSC curves show that the fraction which transforms does so at similar temperatures. They say nothing about B2 that does not transform (for example Ni-enriched regions).

**Standard practice.** The phase state at test temperature is taken from XRD at that temperature, with the DSC cycle history stated, since a first heating and a cooled state can differ (P-5).

**Strongest reading.** The part of the NiTi that transforms may be martensitic at room temperature; each deposit also holds much B2, in differing proportion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 3, p. 10; §3.8 and Fig. 14b, pp. 26–27
- **Would settle it:** XRD or EBSD phase fractions on the indented surfaces, in the as-tested thermal state.
- **Summary:** At best true of the transforming fraction: XRD gives 27–48 wt% B2 at room temperature, in differing proportions, so the deposits do not share a martensitic state.

### A-04: Ni depletion explains the upward shift

**Claim (verbatim).** "The upward shift is consistent with a depletion of Ni in the NiTi matrix during spraying [8]." (§3.2, p. 10)

**Internal evidence.** The direction is right in principle (less matrix Ni raises transformation temperatures). But the only matrix composition reported (p. 27, Fig. 15b) is "Ni-rich" for sample 1, about 52 at.% Ni, within EDX accuracy of equiatomic.

**Literature.** Reference [8], read as its arXiv version, is a different process (HVAF) and reports that internal oxidation leaves the NiTi matrix Ni-enriched and suppresses Ms [C-005]. It also reports Ni loss by vaporization. It does not support the sentence as used.

**Alternatives.** Oxygen pickup, precipitation (Table 3 lists Ti2Ni and Ni4Ti3) and residual stress can also shift transformation temperatures; none is excluded.

**Standard practice.** A matrix composition measurement with stated accuracy, ideally for powder and all four deposits.

**Strongest reading.** The deposits transform at higher temperatures than the powder; the cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.8, p. 27; C-005
- **Would settle it:** WDS or ICP composition of powder and deposits, with oxygen content.
- **Summary:** No matrix composition shows depletion; the paper's TEM reports a Ni-rich matrix and the cited preprint reports Ni enrichment of the matrix.

### A-05: spray gas flows and chamber pressure

**Claim (verbatim).** "Chamber pressure: 15 Pa, standoff distance: 34 mm, Central gas Ar: 10 sccm, Carrier gas Ar: 8 sccm, pre-heat time: 60 s" (Table 1 caption, p. 5)

**Internal evidence.** No other place in the paper repeats these values. No sheath gas is listed.

**Literature.** A companion study by overlapping authors on the same system lists "Ar (sheath gas, 35, Central, 10) + H2 (1.0)" without units [C-004]; the paper's table omits the sheath gas and H2.

**Alternatives.** —

**Standard practice.** Full gas composition and flows with units. From general experience of RF-ICP torches (recollection, not checked), flows are of order slpm and chamber pressures of order kPa to 100 kPa, so "sccm" and "Pa" may be unit slips.

**Strongest reading.** Not judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Table 1, p. 5; C-004
- **Would settle it:** The torch log for the four runs.
- **Summary:** The units look unlikely for an RF-ICP torch and no sheath gas is listed; this cannot be checked from the paper.

### A-06: phase fractions

**Claim (verbatim).** "Table 3 displays the quantitative evaluation of various phases in the plasma-sprayed samples." (§3.2 and Table 3, p. 10)

**Internal evidence.** Labelled "SemiQuant % (w/w)". Columns sum to 99.9–100.1. Mass balance (moles from Ni 58.69, Ti 47.87 g/mol, NiTi taken as 50/50): sample 3 (66 % NiTi, 34 % Ti2Ni) gives 0.840 mol Ni per 1.899 mol atoms = 44 at.% Ni; sample 2 (69 % NiTi, 30.6 % Ni4Ti3, 0.5 % Ti) gives 0.971/1.872 = 52 at.% Ni. The feedstock is 50 at.% Ni. Fig. 3 has no legend symbol for Ni4Ti3, although Table 3 assigns it 30.6 % of sample 2. For sample 3 the Fig. 3 pattern is dominated by a B2 peak with weak B19′ peaks, while Table 3 gives more B19′ (39) than B2 (27).

**Literature.** No outside source is needed for this check.

**Alternatives.** Preferred orientation, overlapping reflections or unfitted amorphous material can bias semi-quantitative fractions. Spraying can shift overall composition, but 6 at.% would be a very large loss of Ni.

**Standard practice.** Rietveld refinement with the fit and residual shown, all phases marked, and a composition check (P-19).

**Strongest reading.** B2 and B19′ NiTi and at least one secondary phase are present; the amounts are not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 3, p. 10; Fig. 3, p. 11; §2.1, p. 4
- **Would settle it:** Rietveld fits for all four patterns plus bulk chemical analysis of the same deposits.
- **Summary:** No quantification method or uncertainty, no Ni4Ti3 reflection marked in Fig. 3, and the fractions imply 44–52 at.% Ni from a 50 at.% powder.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03, A-06
- Registry changes made in this phase: none
