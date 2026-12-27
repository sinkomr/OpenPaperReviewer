# Group D: SEL energetics

### D-01: HOMO level weakly affected

**Claim (verbatim).** "The energy level of the highest occupied molecular orbital … is weakly influenced by the nature of the spacer, nor by the conformation of the azobenzene moieties." (abstract)

**Internal evidence.** ε0 means run from 0.77 to 1.1 eV (batch #2) and 0.68 to 1.0 eV (batch #1), with widths of 0.09 to 0.3 eV. Cis lies 0.06 to 0.22 eV above pristine. The paper states both.

**Literature.** No outside source needed.

**Alternatives.** ε0 could be biased by compliance truncation of cis traces or by the model's assumptions; TVS shows no maximum within ±1 V (Fig. S5), so ε0 rests on modest curvature.

**Standard practice.** Fit uncertainty carried with between-film spread (P-10, P-13).

**Strongest reading.** Within the single-level model, changes in ε0 are small compared with what would be needed to give current changes of two to three orders.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. 7, Fig. S9
- **Summary:** ε0 shifts are comparable to the distribution widths in both batches.

### D-02: pristine ε0 range

**Claim (verbatim).** "In the pristine state, ε0 is in the range of 0.77-0.81 eV" (p. 10)

**Internal evidence.** Fig. 5b and 5c give 0.88±0.16 eV (AZ2) and 0.88±0.13 eV (AZ3), outside the quoted 0.77-0.81 eV. Fig. 7 agrees with Fig. 5.

**Literature.** No source needed.

**Alternatives.** None.

**Standard practice.** Text and figure should agree (P-2).

**Strongest reading.** The pristine range is 0.77 to 0.88 eV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b, 5c, Fig. 7
- **Would settle it:** Correct the range.
- **Summary:** The figures show 0.88 eV for two of the four molecules.

### D-03: coupling up about a decade

**Claim (verbatim).** "For the TSAu-S-AZn/tip MJs with the molecules in the cis-state (Fig. 6 e-h), the coupling energy increases by roughly a decade (≈ 1-10 meV)" (p. 11)

**Internal evidence.** Table S5 cis/pristine ratios of Γ run from 4 to 68 in batch #2; cis values are 2.75 to 10.2 meV. A zero-bias check, G = N(8e²/h)Γ1Γ2/ε0², gives 0.17 nS for pristine AZ1 against 0.15 nS measured.

**Literature.** [31] treats only the combined coupling as determinable [C-001].

**Alternatives.** Γ absorbs N, contact area and tunnelling distance, so it is an effective prefactor.

**Standard practice.** The paper says the values are effective and for relative use only (P-13).

**Strongest reading.** With N fixed at 10, the fitted effective coupling is several to tens of times larger in cis.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S5, Fig. 6, Fig. S4
- **Summary:** Table S5 bears out the stated values for the effective coupling.

### D-04: both couplings rise together

**Claim (verbatim).** "Surprisingly, both the coupling at the bottom and top electrodes increase together … which can be related to a recently reported interface feedback effect" (p. 16)

**Internal evidence.** Eq. S4 sets the voltage division to Γ1/(Γ1+Γ2). For Γ ≪ ε0 it reduces to I = N(8e²/h)Γ1Γ2 V / {[ε0+ηeV][ε0-(1-η)eV]}, with η = Γ1/(Γ1+Γ2). I(-V) = -I(V) only if η = 1/2. So any symmetric I-V forces Γ1 ≈ Γ2 by construction; the magnitude fixes only the product Γ1Γ2. The reported joint rise follows from the model, not from the data.

**Literature.** [31] states that individual couplings cannot be extracted from such data, and that I-V stays symmetric even with unlike contacts [C-001]. It does not support reading fitted Γ1 and Γ2 separately.

**Alternatives.** A large change at one contact only, with a voltage division independent of the coupling ratio, gives the same symmetric curves.

**Standard practice.** Treat the voltage-division factor as independent, or report only Γ1Γ2 (P-13).

**Strongest reading.** The product Γ1Γ2, divided by ε0², rises strongly in cis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. S4 (SI p. 33), Fig. 6; C-001
- **Would settle it:** A measurement that separates the two contacts, such as changing the tip metal or the anchor.
- **Summary:** The model ties voltage division to the coupling ratio, so symmetric curves force Γ1 ≈ Γ2.

### D-05: sensitivity to N

**Check.** Current is proportional to NΓ² for equal couplings, so a factor 2 in N moves Γ by √2; Fig. S4 shows the same. A larger change in contacted molecules between isomers would scale the same way.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The factor of 1.4 follows from the model and is shown in Fig. S4.

## Group D summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
