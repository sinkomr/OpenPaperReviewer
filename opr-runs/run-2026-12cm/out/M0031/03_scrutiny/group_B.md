# Phase 3: Group B

### B-01: Measured Au 4f shift

**Claim (verbatim).** "The fitted binding energies, Ebin (4f7/2), are 84.13 and 83.92 eV, respectively, corresponding to a positive binding-energy shift of +0.21 eV." (p. 4; Fig. 1c)

**Internal evidence.** 84.13 − 83.92 = 0.21 eV, visible in Fig. 1c. No uncertainty is given (P-2).

**Literature.** No outside source needed.

**Alternatives.** The surface is Ba-rich with carbonate (apparent Au/Ba 0.68 against 1.91 by EDX), so the Au signal comes from under or within a degraded layer (P-13). The paper states this and argues that Au segregation would lower, not raise, the shift.

**Standard practice.** One spectrum per material is shown (P-10); a cleaved-in-vacuum or sputter-checked surface would be better but is optional for reporting the value.

**Strongest reading.** On the surface measured, Au 4f7/2 sits 0.21 eV above that of the Au reference.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; Fig. S6
- **Summary:** The two fitted spectra show a shift of 0.21 eV on the fractured surface.

### B-02: Charging check

**Check.** Fermi-edge fits give E0 = −0.096 and −0.093 eV, a difference of 3 meV against a 210 meV shift (Fig. S4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S4
- **Summary:** Both Fermi edges coincide to within a few meV.

### B-03: Earlier positive shifts

**Claim (verbatim).** "positive Au 4f core-level shifts have previously been observed in compounds of Au with electropositive metals [24,25]." (p. 5)

**Internal evidence.** Asserted by citation; Table S1 quotes +0.54 eV (AuZn) and +0.75 eV (AuMg), attributed to ref. [25].

**Literature.** The abstract of [25] reports core-level shifts for AuZn and AuMg without signs [C-002]. It reads the transfer on alloying as charge leaving Au 6p-character states for 5d and 6s, which is worth discussing against the 6p occupation proposed here. The abstract of the CsAu surface study [24] does not mention core-level shift signs [C-003].

**Alternatives.** None apply to a citation statement.

**Standard practice.** Quote the values and signs from the source.

**Strongest reading.** Au 4f shifts in Au compounds with electropositive metals have been studied in these works.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-002; C-003
- **Would settle it:** The full text of refs. [24] and [25].
- **Summary:** The two cited works could not be read beyond abstracts that do not state the sign of the Au 4f shift.

### B-04: Z+1 agreement

**Claim (verbatim).** "The quantitative agreement between experiment and calculation indicates that the positive core-level shift is compatible with the anionic character of the Au honeycomb" (p. 5)

**Internal evidence.** Calculated 0.13 eV is 62% of the measured 0.21 eV. Benchmark errors are +0.14 eV (AuZn) and −0.20 eV (AuMg), comparable with the BaAu2 shift itself. The SI calls the agreement 'reasonable', the main text 'quantitative' (P-8).

**Literature.** Johansson and Mårtensson give the Z+1 complete-screening method, with good agreement for elemental metals [C-004].

**Alternatives.** A positive shift can come from screening, coordination and hybridization, so agreement tests the calculation and not the anionic picture.

**Standard practice.** No uncertainty on either value (P-2).

**Strongest reading.** The calculation reproduces a positive shift of the right order, so the data do not conflict with the computed charge state.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1; Fig. 1d
- **Would settle it:** Core-hole (ΔSCF) calculations with an estimated method uncertainty, compared for several ionic and non-ionic Au compounds.
- **Summary:** Sign and order of magnitude agree, but 0.13 against 0.21 eV is not quantitative and benchmark errors reach 0.2 eV.

### B-05: Population analysis

**Check.** The quoted Bader charges balance (1.32 − 2×0.66 = 0); the Löwdin charges do not (2.04 − 1.86 = 0.18 e), as the paper notes. These are calculated quantities (P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Summary:** Two partitioning schemes give Ba to Au transfer.

### B-06: Charge transfer (abstract)

**Claim (verbatim).** "X-ray photoemission spectroscopy and first-principles calculations support substantial charge transfer from Ba to Au." (Abstract)

**Internal evidence.** Bader and Löwdin analyses give Au −0.66 e and −0.93 e. The XPS shift is opposite to the simple electrostatic expectation; the paper says it is compatible with anionic Au on the strength of a Z+1 calculation (p. 5). The SI also reports a Ba modified Auger parameter (1377.2 eV against 1381.6 eV for Ba metal) typical of cationic Ba, but says surface BaCO3 prevents an unambiguous reading (SI p. 10).

**Literature.** Jansen reviews auride chemistry [C-007]; the positive-shift precedents could not be checked [C-003].

**Alternatives.** A positive Au 4f shift also occurs in gold with no electropositive partner: the goldene (single-atom-layer gold) study reports a 0.88 eV increase [C-009]; its abstract does not give the cause. So the sign does not identify an anion. Surface carbonate is a further caveat.

**Standard practice.** One independent line (calculation) supports the transfer; the Au 4f result is a consistency check and the Auger result is compromised by the surface (P-7). The body's "compatible" is accurate; the abstract's "support" gives XPS more weight.

**Strongest reading.** DFT indicates substantial Ba to Au charge transfer, and the measured Au 4f shift is compatible with that result.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 4-5; SI pp. 10-11; C-009
- **Would settle it:** A spectroscopy that tracks Au valence count (for example Au L-edge absorption) on a clean surface or bulk probe.
- **Summary:** The transfer rests on DFT population analysis; XPS is compatible with it but does not independently show it.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-06
- Registry changes made in this phase: none
