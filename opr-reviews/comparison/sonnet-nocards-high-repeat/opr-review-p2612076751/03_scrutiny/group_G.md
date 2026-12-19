# Group G: Field-induced electronic-structure change and overall conclusions

### G-01: Field-induced modification of the electronic structure

**Claim (verbatim).** "suggesting a field-induced modification of the electronic structure near the crossover from the antiferromagnetic to the spin-polarized regime." (Abstract; Sec. III.B, p. 4-5; Sec. V)

**Internal evidence.** The abstract hedges ("suggesting"). What the data show is a field scale near 4 T at 2 K where the angular MR changes from two-fold to four-fold, C4 changes sign near 3.8 T (D-04) and the MR turns upward. That the scale lies near the suppression of AFM order and approach to polarisation is consistent with the heat-capacity map (anomaly gone by about 3-5 T) and M(7 T) of about 5.7 mu_B (A-06). That the cause is a change of the electronic structure is not shown: the same scale appears at 4 K, above T_N, where C4 is already positive and the 2-fold to 4-fold crossover is at 3-4 T (D-06); no probe of the Fermi surface is shown (no quantum oscillations, no ARPES); the Hall fit that would give band parameters fails its own consistency check (C-03); and the FM calculations are static (F-07). The paper's 4 K two-band parameters give an orbital MR of +19% at 2 T and +45% at 9 T with no field-induced change at all (see 07_verification.md), and field-dependent 4f scattering also produces an upturn.

**Literature.** [33] (C-021, abstract): spin textures in a related system are manipulated by the field through exchange, a statement about spin structure, not Fermi-surface reconstruction. [43] (C-019) and [44] (C-020) are abstracts of magnetotransport studies of related compounds; neither abstract reports a field-induced Fermi-surface change. [17] (C-001, full text) concludes that in GdPtBi the magnetotransport "cannot be solely explained by Weyl physics" and points to coupling with 4f moments.

**Alternatives.** Orbital MR with two carriers; field-dependent magnetic scattering by 4f moments (Zeeman splitting of CEF levels, suppression of spin-disorder scattering); a metamagnetic process inside the paramagnetic state; contact or sample geometry.

**Standard practice.** Direct evidence of an electronic-structure change: SdH or dHvA frequencies vs field, ARPES in field, or an angular MR calculation from field-dependent bands (P-6, P-7, P-12).

**Strongest reading.** Transport at 2 K shows a field scale of about 4 T, close to the suppression of AFM order, where the angular MR changes character and the MR turns upward; a band-structure change is one possible reading among several, none tested.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, Fig. 2(c), Fig. 3, Fig. S3, Fig. S4; C-001
- **Would settle it:** Quantum oscillations, ARPES in field, or an angular MR calculation from field-dependent bands.

### G-02: Fermi-surface reconstruction

**Check.** This names a specific mechanism, Fermi-surface reconstruction, where G-01 speaks of the electronic structure in general. No quantity in the paper measures the Fermi surface, and the authors write that the calculations "do not explicitly follow the evolution of the Fermi surface". The alternatives in G-01 (orbital MR, field-dependent 4f scattering) are not excluded. The word "likely" hedges, but the sentence is the paper's only stated mechanism and has no direct support.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** G-01
- **Basis:** paper: Fig. 2(c), Fig. 3, Sec. V

### G-03: Overall conclusion on governing factors

**Claim (verbatim).** "these observations show that the transport properties of DyPtSb are governed by the combined influence of multiband conduction and magnetic-field-induced evolution of the electronic states." (Sec. V, p. 10; Abstract, last sentence)

**Internal evidence.** "Show" and "governed by" are stronger than the abstract's "suggesting" and "closely tied". Multiband conduction is supported in a limited form (C-02: Hall nonlinearity below about 100 K); the second element depends on G-01, which stands only as a hedged suggestion. The only quantitative three-band model (S3, 2 K) fails to give the measured conductivity (6.6 times too high) or MR (+16% to +519% against -10% to +14%; C-03), so "governed by" is not tested with numbers. The paper itself says that multiband transport "does not by itself account for all of the magnetotransport behavior". No calculation or fit apportions the observed MR, Hall and angular MR between multiband orbital effects, magnetic scattering and band changes.

**Literature.** [17] (C-001, full text): in GdPtBi a simultaneous fit of the Hall and MR with two carriers describes the data, the electron parameters are "much less reliably determined", and the authors judge the magnetotransport not solely explained by Weyl physics, pointing to 4f interactions.

**Alternatives.** A nearly compensated two-band system with orbital MR plus magnetic scattering by 4f moments, with the field changing scattering, not the bands.

**Standard practice.** A test that a stated mechanism reproduces rho_xx, rho_xy and the angular MR together (P-5, P-10).

**Strongest reading.** Multiband transport is evident in the Hall data; a field-induced change of the electronic states as a governing factor is a hypothesis.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** G-01
- **Basis:** paper: Sec. III, Fig. S3, Sec. V; C-001
- **Would settle it:** A joint model fit of rho_xx, rho_xy and angular MR over the field range.

### G-04: Proximity to the trivial-inverted boundary

**Claim (verbatim).** "the present results suggest that it lies close to the boundary between trivial and inverted electronic structures" (Sec. V, p. 10)

**Internal evidence.** Supported by the paper's own calculations: GGA inverted at the lattice constant and trivial at 1% compression (F-03); MBJGGA trivial (F-02); FM MBJ partial inversion (F-04). The proximity is a calculated one and depends on the functional; no measured quantity (gap, dispersion) locates the compound. With inversion strength tied to lattice parameter in this family ([16]), proximity within 1% strain is plausible. The sentence says "the present results" where only the calculations bear on it.

**Literature.** [62] (C-003) and [16] (C-004, abstract) both describe this family as sensitive to the potential and lattice parameter.

**Alternatives.** Not applicable.

**Standard practice.** Compare with a measured quantity (P-27).

**Strongest reading.** By calculation, the compound lies within a percent of strain of a trivial-to-inverted change; the real position is not measured.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Fig. S7; C-003
- **Would settle it:** not applicable

### G-05: Novelty

**Check.** A search of OpenAlex and Crossref for DyPtSb returned a 1974 structure paper and no transport or optics study on the compound; the related HoPtSb (Ciesielski et al., J. Alloys Compd. 829, 154467, 2020, C-018, abstract read) is not cited in this paper and concerns an adjacent compound. The novelty claim is plausible; a search of two indexes cannot rule out unindexed work.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-018

### G-06: Broader Sb-based claim

**Check.** One Sb compound is studied. Low carrier density and magnetism are measured; the strong influence of small changes of polarisation rests on calculations (F-06, F-04) and on the unproven reading of the 4 T scale (G-01). "Sb-based half-Heusler compounds" as a class goes beyond one compound; the related compounds cited (DyPdBi, DyPtBi, TmPdSb: C-008, C-022, C-025) are Bi- or Pd-based.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV-V; C-022; C-025

## Group G summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-01
- Registry changes made in this phase: none
