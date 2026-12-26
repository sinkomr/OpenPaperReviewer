# Review of "A new approach for the determination of the activation parameters of structural relaxation of metallic glasses"

| | |
|---|---|
| Paper | arXiv:2612.33165v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures isothermal creep viscosity in five metallic glasses at four temperatures and proposes to extract an activation entropy ∆S from the viscosity growth rate B and the shear modulus G0, reporting ∆S/kB = 2.1–5.1 and concluding that the entropy shortens relaxation times by one to two orders of magnitude. The growth of viscosity with time is measured and the arithmetic of the entropy formula reproduces. The entropy values themselves are not established (C-06). The main reason is that in Eq. 15 the only measured term is −ln(B/G0); the zero of ∆S is set by a constant A taken from a linear-heating model, an assumed attempt frequency f0 and an assumed annealing time t0. With f0 = 10¹³ Hz instead of 10¹² Hz the same data give −0.1 to 2.8.

**In plain language.** The authors want to know how much "disorder" (entropy) helps atoms rearrange in metallic glasses. Their formula gets that number by subtracting from a measurement several constants that have to be assumed. Changing those assumptions within reasonable limits changes the answer from large to roughly zero. The creep measurements may be useful, but they do not yet show how large the entropy effect is.

## 2. What the paper establishes

- Creep viscosity of the four plotted glasses grows approximately linearly at long times, with visible late-time curvature (B-02), and B/G0 falls monotonically with temperature in all five tabulated glasses (C-10).
- The shear modulus of Zr56Co28Al16 rises close to logarithmically above about 1000 s (B-04, A-05).
- The expression for ∆H in Eq. 10 follows from the Maxwell relation and the linear viscosity law (A-06).
- Using the room-temperature G0 in ln G0 costs only about 0.1 kB (B-06).
- The tabulated ∆S/kB, the ratios τH/τS and the t0 = 60 s range follow arithmetically from Eq. 15 and the stated inputs (D-01, C-12).
- The paper says that its estimates depend strongly on f0 and t0 and are rather crude.

## 3. Main problems

### 3.1 Critical

#### I-1: The size of ∆S is set by assumed constants and an unjustified matching (A-08, A-09, A-10, C-05, C-06)

Eq. 15 reads ∆S/kB = A/kB − ln f0 − ln t0 − ln(B/G0). With A = 3.17×10⁻³ eV/K, f0 = 10¹² Hz and t0 = 630 s the first three terms give 36.79 − 27.63 − 6.45 = 2.71. The measured term runs from −0.54 to 2.43.

- A is the slope of the characteristic activation energy under **linear heating**. It is equated (Eq. 14) to the enthalpy of an **isothermal** hold of length t0 after instantaneous heating. No reason is given why these two thermal histories should share one value (the 30–40 s heating transient of §5 does not supply one, since it is not the 630 s used as t0); the paper's own isothermal expression (Eq. 3) has a different form (A-09).
- A is cited to [24], which could not be read; its heating rate and attempt frequency are not given (A-08). In such a model A/kB ≈ ln(frequency × time), so a factor of ten in frequency moves it by 2.3 (derivation by this review).
- f0 = 10¹² Hz is one defensible choice, taken from boson-peak frequencies, but not a measurement of the attempt frequency (C-05).

| Change from the paper's inputs | ∆S/kB range |
|---|---|
| as published | 2.1 to 5.1 |
| f0 = 2.5×10¹² Hz | 1.3 to 4.2 |
| f0 = 10¹³ Hz | −0.1 to 2.8 |
| f0 = 10¹⁴ Hz | −2.4 to 0.5 |
| A lower by 5% (f0 = 10¹² Hz) | about 0.3 to 3.3 |

The temperature dependence of ∆H through the shear modulus is not treated. In [35], which uses a different (Arrhenius) analysis, ignoring it inflates ∆S/kB by about 2.2–3.3; the size of any such effect here is not known. Resolution: determine ∆H and the prefactor independently on the same glasses.

#### I-2: The claimed one-to-two-order reduction of τ does not follow (D-02, D-06)

exp(∆S/kB) compares two predictions at fixed ∆H = A T. The measured τ = η/G is the same however it is split. With ∆S = 0 the inputs predict about 9.5×10³ s where (B/G0) t0 is about 60–1100 s, and that gap is the reported "reduction". For f0 = 10¹³ Hz the factor is about 1–17, for 10¹⁴ Hz about 0.1–1.7. Activation entropy belongs in the transition-state expression, and the data do not say how large it is here. The paper states the dependence on f0 and still concludes that ∆S is a major parameter. Resolution: as I-1.

#### I-3: No relaxation time or enthalpy is independently determined (D-03, A-07)

The method is presented as determining relaxation times with ∆S included, but τ = η/G is its input, no predicted τ is compared with data, and no ∆H values are tabulated. At t = t0, ∆H equals A T by construction. τ = η/G does follow from the measurements, but it is the Maxwell relation and involves no ∆S. Relatedly, the statement that ∆H was estimated from creep and modulus data overstates what they gave, as the EMAT kinetics do not enter the result (D-04, minor). Resolution: predict a relaxation time for data not used in the extraction, and tabulate ∆H or withdraw the statement.

### 3.2 Major

#### I-4: Trends in the extracted number are read as physics (C-10, C-11, C-13)

The rise of ∆S/kB by 1.1–1.7 from 0.80 to 0.89 Tg is the fall of ln(B/G0), a real measured trend, but assigning all of it to entropy relies on ∆H/kBT being fixed; the percentages (39–74%) depend on the assumed offset. "Enhanced structural disorder" has no structural measurement. The statement that the entropy effect fades with relaxation comes from changing the assumed t0, not from samples of different age. Resolution: ∆H(T) and ∆S at several real ageing times.

#### I-5: The comparisons with other entropy values do not corroborate the result (C-07, C-09)

Only four of the 20 values reach the quoted range 4–15 [35]; sixteen lie below it. The large uncertainties of [35] (for example 3.6 ± 2.1) allow some overlap, which the paper does not argue. The entropy per defect (18–32 kB as quoted, 10–20 kB in the abstract of [36]) is several times larger and, as the paper itself says, a different quantity; no relation is given that would make the two "consistent". Resolution: remove the statement or give a model relating the quantities.

## 4. Minor and cosmetic points

- The Table 1 caption gives t0 = 100 s; the values follow from 630 s (C-02).
- f0* = 3×10¹⁸ s⁻¹ disagrees with Eqs. 2 and 11, which give about 10¹³ s⁻¹ (C-03).
- Cu49Hf42Al9 is missing from Fig. 1 (B-03).
- Compositions in Table 1 differ from the Experimental section (Pd40Cu40Ni10P20 sums to 110; Zr50Cu40Ag4Al6 against Zr50Cu34Ag8Al8).
- Three Zr-Cu B/G0 entries (1.02, 0.62, 0.39) should be 0.93, 0.57, 0.36.
- The B slope of Zr56Co28Al16 at 0.89 Tg (9.3 GPa) is below that of the plotted fit (about 12 ± 1 GPa); ±0.1 GPa is unexplained (B-07).
- Linear fits show late-time departures of up to about 15% (B-02); the other g(t) curves are not shown (B-05).
- [36] is quoted as 18–32 kB; its abstract says 10–20 kB. [35] cites [36] for 18–32, so the full text, not read, may give it (C-08).
- "Cannot be used for isothermal tests" is too broad (A-02); "typically neglected" is stronger than shown (D-05); the entropy-detection and priority statements are unsupported or unchecked (C-14, C-15).
- [12] and [35] are the same paper. [5] has a published corrigendum and [10] an erratum (background use).

## 6. References

[35] supports the 4–15 range as quoted. [33] supports the boson-peak statements, from simulations, but does not fix an attempt frequency. [36], read as an abstract, supports a large defect entropy; whether its full text gives the quoted range is open. [24], the only source for A, and [21] could not be read.

## 7. Methods

Creep was run on a new sample per test with a stated stress, and the modulus was measured by two established techniques; the use of G0 is insensitive to its error. Gaps: fit windows, residuals, replicates and an error budget are not given. The decisive limitation is that one measured number per state cannot fix both ∆H and ∆S, so a model constant supplies ∆H. No data or code statement is given.

## 8. What would settle the open questions

The first two form the smallest set that would resolve the Critical findings.

1. Determine ∆H and the prefactor separately, for example from isothermal rates at several temperatures and ageing times with the modulus correction, and compare with Eq. 15.
2. Test the derived parameters by predicting τ for a temperature or ageing time not used in the extraction.
3. Give the derivation of A with its frequency and heating rate, justify Eq. 14, and tabulate ∆S/kB over ranges of A, f0 and t0.
4. Publish creep curves, fit windows, replicates and the Cu-Hf-Al panel.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-10: Eq. 15 calculates ∆S | not established |
| C-06: ∆S/kB from 2.1 to 5.1 | not established |
| C-10: ∆S rises 39–74% toward Tg | established in part |
| D-02: ∆S cuts τ by one to two orders | not established |
| D-03: a method for relaxation time | not established |
| D-06: ∆S is major and essential | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | ∆S lowers barrier | 1 | Supported | none | High |
| A-02 | Not usable for isothermal tests | 2 | Partially Supported | Minor | Medium |
| A-03 | AES does not give f0* | 1 | Supported | none | Medium |
| A-04 | η grows linearly (literature) | 1 | Supported | none | Medium |
| A-05 | G grows logarithmically | 1 | Supported | none | Medium |
| A-06 | Eq. 10 | 2 | Supported | none | High |
| A-07 | Independent ∆H estimate | 2 | Unsupported | Major | High |
| A-08 | A = 3.17 meV/K | 2 | Cannot Evaluate | Major | Medium |
| A-09 | Match at t0 | 2 | Unsupported | Critical | High |
| A-10 | Eq. 15 gives ∆S | 2 | Unsupported | Critical | High |
| B-01 | Amorphous by XRD | 1 | Supported | none | Medium |
| B-02 | η linear in t | 1 | Partially Supported | Minor | High |
| B-03 | All glasses plotted | 1 | Contradicted | Minor | High |
| B-04 | g linear in ln t | 1 | Supported | none | High |
| B-05 | Same for other glasses | 1 | Cannot Evaluate | Minor | High |
| B-06 | Room-T G0 adequate | 1 | Supported | none | High |
| B-07 | B ±0.1 GPa | 1 | Partially Supported | Minor | Medium |
| C-01 | t0 = 630 s | 2 | Supported | none | Medium |
| C-02 | Caption t0 = 100 s | 1 | Contradicted | Minor | High |
| C-03 | f0* = 3×10¹⁸ s⁻¹ | 2 | Contradicted | Minor | High |
| C-04 | Brink: interstitials, boson peak | 1 | Supported | none | High |
| C-05 | f0 = 10¹² Hz reasonable | 2 | Partially Supported | Major | Medium |
| C-06 | ∆S/kB 2.1–5.1 | 2 | Unsupported | Critical | High |
| C-07 | Agrees with 4–15 | 2 | Contradicted | Major | Medium |
| C-08 | Defect entropy 18–32 kB | 1 | Cannot Evaluate | Minor | Medium |
| C-09 | Consistent with defect entropy | 2 | Unsupported | Major | High |
| C-10 | ∆S rises 39–74% | 2 | Partially Supported | Major | High |
| C-11 | Disorder role enhanced | 2 | Unsupported | Major | High |
| C-12 | t0 = 60 s: 4.5–7.4 | 1 | Supported | none | High |
| C-13 | Effect fades with relaxation | 2 | Unsupported | Major | High |
| C-14 | Detectable by entropy | 2 | Unsupported | Minor | High |
| C-15 | First mention | 2 | Cannot Evaluate | Minor | Low |
| D-01 | τH/τS ratios | 1 | Supported | none | High |
| D-02 | ∆S lowers ∆Φ, τ | 2 | Unsupported | Critical | High |
| D-03 | Method for relaxation time | 2 | Unsupported | Critical | High |
| D-04 | ∆H and ∆S estimated | 2 | Partially Supported | Minor | High |
| D-05 | ∆S typically neglected | 1 | Partially Supported | Minor | Medium |
| D-06 | ∆S major and essential | 2 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Afonin et al. 2024, [35] | full_text (preprint) | confirmed |
| C-002 | Makarov et al. 2021, [36] | abstract | confirmed |
| C-003 | Brink et al. 2016, [33] | full_text (preprint) | confirmed |
| C-004 | Khonik et al. 2000, [24] | metadata | unverified |
| C-005 | S.V. Khonik et al. 2008, [21] | metadata | unverified |
| C-006 | Khonik and Kosilov 1994, [16] | metadata | unverified |
| C-007 | Taub and Spaepen 1980, [18] | metadata | unverified |
| C-008 | V.A. Khonik 2000, [15] | metadata | unverified |
| C-009 | V.A. Khonik et al. 1998, [19] | metadata | unverified |
| C-010 | V.A. Khonik 2001, [20] | metadata | unverified |
| C-011 | Konchakov et al. 2023, [23] | metadata | unverified |
| C-012 | Corrigendum to [5], 2025 | metadata | unverified |
| C-013 | Erratum to [10], 2013 | metadata | unverified |
| C-014 | JCGM 100:2008 | none | unverified |

## Appendix C: Limits of this review

- [24] was not read after trying the publisher, Semantic Scholar, OpenAlex and arXiv; the value of A and its stated dependence could not be checked.
- [21], [16], [15], [18], [19] and [20] were not read. [23], cited for the EMAT method, was not used to judge any claim. The corrigendum to [5], the erratum to [10] and JCGM 100:2008 were not opened.
- [36] was read as an abstract only; [33] and [35] as preprints.
- Ad hoc checklist item P-13 and the standard-practice statements in methods Topics 1 and 4 rest on unverified judgement.
- Values read from Figs. 1 and 2 carry about ±5% reading uncertainty. Raw data were not available. The Cu-Hf-Al creep curves are not shown.
