# Group D scrutiny

### D-01: no significant excess

**Claim (verbatim).** "After unblinding, we find no significant excess: the local discovery significance peaks at 1.33σ at 82 meV" (p.9; abstract)

**Internal evidence.** Fig. 3 shows no peak in any on-focus channel relative to the off-focus median. The 1.33σ maximum is stated, not plotted; 82 meV lies in the single counting bin.

**Literature.** No outside source needed.

**Alternatives.** A signal absorbed far less efficiently than assumed (B-01) would also give no excess; that affects limits, not the null.

**Standard practice.** Blinding was used (P-3).

**Strongest reading.** No on-focus excess beyond channel-to-channel variation. This does not depend on the efficiency estimate.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; p.9
- **Summary:** on-focus and off-focus spectra show no localized excess

### D-02: on-focus spectra agree with background model

**Claim (verbatim).** "the on-focus spectra agree with the background model within its uncertainty (Fig. 3)." (p.9)

**Internal evidence.** The ratio panel of Fig. 3 lies mostly inside the 95% band, but one channel runs 20–40% high and others about 25% low between 14 and 30 meV. In Fig. 4 the unconstrained limit lies below the −1σ sensitivity edge from 13 to about 40 meV (read from a 300 dpi crop), so the data fell below the model there. The power constraint masks this.

**Literature.** PCL at −1σ is the recommended convention [C-014].

**Alternatives.** On-focus (central) pixels may differ systematically from a median that includes edge and unlensed pixels (C-03).

**Standard practice.** A deficit of this size is normally noted and the background model tested on off-focus four-channel groups (P-7).

**Strongest reading.** No excess; agreement is at the level of 25–40% per channel.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Fig. 4 left
- **Would settle it:** The same limit computed on many off-focus four-channel sets, to show how often it falls below −1σ.
- **Summary:** broadly within the band, with channel offsets and a downward deviation at low mass not discussed

### D-03: strongest χ constraints 13–90 meV

**Claim (verbatim).** "setting the strongest constraints on the hidden photon kinetic mixing parameter χ over the mass range of 13–90 meV/c2" (abstract; p.9)

**Internal evidence.** Fig. 4 puts the v1 curve below the solar-dark-photon line by about 7 at 13 meV, 20 at 50 meV and only 1.1 at 90 meV.

**Literature.** The comparison line matches the XENON1T S2-only solar limit reproduced in [36] [C-005].

**Alternatives.** A limit 3 times weaker (B-01, this review's estimate) would no longer beat that line above roughly 70 meV, though it would still do so over part of the range.

**Standard practice.** A record comparison needs a validated efficiency (P-5, P-9).

**Strongest reading.** v1 as computed would lead the compared limits; the authors' notice withdraws support for the efficiency, so no corrected curve exists.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: v2 notice; Fig. 4; C-001; C-005
- **Would settle it:** Corrected limits with a validated angular efficiency.
- **Summary:** rests on an efficiency the notice puts in doubt, with no angular-acceptance factor

### D-04: χ = 1.5e-12 at 50 meV

**Claim (verbatim).** "reaching 1.5 × 10−12 at 50 meV/c2" (abstract; Fig. 4)

**Internal evidence.** The value matches Fig. 4 (about 1.45e-12). It depends on ηtot(50 meV) = 0.22 through a Gaussian constraint of 18% relative width.

**Literature.** See B-01 [C-001].

**Alternatives.** With ηtot reduced by 5–10 (B-01 estimate) the value would be about 3e-12 to 5e-12.

**Standard practice.** The statistical construction (toy-based PLR, PCL, stated coverage) follows convention (P-10); the input efficiency does not meet P-9.

**Strongest reading.** A limit of this form exists for whatever efficiency is correct; its value is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: v2 notice; Eq. 8; C-001
- **Would settle it:** Recomputed limit with corrected ηtot.
- **Summary:** the value scales as the inverse square root of an efficiency that is not established

### D-05: more than 20× above 90 meV

**Check.** The v2 notice (https://arxiv.org/abs/2607.19319v2) reports a numerical problem in efficiency estimation. In v1 the gap to QROCODILE, read from Fig. 4, is about 55× or more (smallest near 400–450 meV). A two-fold weakening of χ would leave about 28× and a three-fold one about 19×, so the factor has some margin but cannot be confirmed without a corrected efficiency.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: v2 notice; Fig. 4
- **Would settle it:** Corrected limits above 90 meV.
- **Summary:** the ratio depends on the withdrawn efficiency

### D-06: first with discovery potential below keV

**Claim (verbatim).** "This makes it the first terrestrial experiment with discovery potential to sub-keV hidden-photon DM, rather than one able to set only upper limits." (p.4)

**Internal evidence.** The design argument is on/off-focus pixels.

**Literature.** Ref. [12] [C-002] searched 20–30 µeV hidden photons with a dish and reference subtraction and evaluated local and look-elsewhere-corrected discovery significance. 20–30 µeV is sub-keV.

**Alternatives.** The sentence might mean 'first counting experiment in this band'; it does not say so.

**Standard practice.** Priority claims need the exact scope (P-5).

**Strongest reading.** This design has discovery potential; it is not the first terrestrial one below a keV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Restrict the wording to the intended mass range and technique.
- **Summary:** the group's cited 2023 search already subtracted a reference and tested discovery significance at 20–30 µeV

### D-07: coverage verified

**Check.** Asserted; code is referenced but was not run in this review.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.18
- **Would settle it:** A coverage plot against true χ.
- **Summary:** no coverage results shown

### D-08: on/off design gives data-driven background

**Check.** Off-focus pixels taken simultaneously give a background model and allow an excess to be tested; the caveats on pixel equivalence are in C-03 and D-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 3; p.8
- **Summary:** the design provides an in-situ background sample

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
