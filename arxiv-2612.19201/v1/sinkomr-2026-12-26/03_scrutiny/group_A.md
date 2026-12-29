# Group A: Specimens, controls and test basics

### A-01: Basis of structural stiffness k

**Claim (verbatim).** "The force at 25% nominal compressive strain was extracted from the force–displacement response." (Materials and Methods, p.19)

**Internal evidence.** The methods give a 5 mm displacement amplitude for all tests, and Fig. S2 loops end near 5 mm. 25 % of 76.2 mm is 19.1 mm. So no force at 25 % strain exists in these data. Fig. S2a shows about 300 N at 5 mm, and 300/5 = 60 N/mm matches k = 60.65 for alpha; for beta (about 140-150 N at 5 mm, k = 20.27) the endpoint secant is about 29 N/mm, so no single endpoint rule reproduces all values.

**Literature.** ISO 7743 (ref. 36) was not opened.

**Alternatives.** A typing error for another strain level; nothing in the paper fixes which.

**Standard practice.** The extraction rule should be stated so it can be repeated (P-2).

**Strongest reading.** k values were extracted by some rule that is not the one stated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.19; paper: Fig. S2a
- **Would settle it:** The actual formula and fit window used for k.
- **Summary:** Loading stopped at about 5 mm (6.6 % strain), so the force at 25 % strain (19 mm) cannot have been measured; the definition behind the reported k values is unknown.

### A-02: Uncolonized lattices do not evolve

**Claim (verbatim).** "Their effective moduli remained within 0.5% of their initial values, indicating negligible time-dependent evolution of the printed frameworks" (p.5-6)

**Internal evidence.** Fig. S1j,l,n show one loop per architecture (1.548, 0.619, 0.754 MPa). The 30-day retest is stated but not shown, and no mass or density of an uncolonized lattice is reported, although Fig. 2q plots a "No biology" point at relative density 1.

**Literature.** None cited.

**Alternatives.** Not needed: the statement is plausible for TPU at 23 C.

**Standard practice.** A control used to exclude drift should show its end-point data (P-6).

**Strongest reading.** The authors report that the empty lattices did not change in modulus.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.5; paper: Fig. S1
- **Would settle it:** The day-30 loops and masses of the three uncolonized lattices.
- **Summary:** Only the initial uncolonized responses are shown; no day-30 values, masses or densities are given.

### A-03: Dimension tracking

**Claim (verbatim).** "Specimen dimensions were measured before each test to account for small changes caused by incubation and previous loading." (p.5)

**Internal evidence.** 93.51 cm^3 = 76.2 x 76.7 x 16.0 mm^3. All rows of Tables S1-S3, including Day 30, use it. p.4 itself says the density decrease is "net mass loss within a fixed external volume".

**Literature.** None.

**Alternatives.** Dimensions did not change to the printed precision; not stated.

**Standard practice.** Report measured dimensions if they are said to be measured.

**Strongest reading.** Densities are mass divided by nominal envelope volume.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables S1-S3
- **Would settle it:** The measured dimensions at each day.
- **Summary:** Every density uses the same 93.51 cm^3, the nominal envelope volume, so no dimensional change entered the densities.

## Group A summary

- Verdicts: 0 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
