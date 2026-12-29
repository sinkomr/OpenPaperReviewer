# Group A

### A-01: Magnetization falls with Ta

**Check.** Fig. 1(d) gives 1650±150, 1437±230, 1478±105, 936±60, 710±45 kA/m for 0–0.4 nm. The overall fall is large; the step from 0.1 to 0.2 nm rises, within errors, so "monotonic" is not shown (P-15). The IP plateaus in Fig. 1(c) differ between positive and negative field by up to 240 kA/m, an offset the paper does not mention (P-22). Intermixing at CoFeB/Ta is reported in [C-004] and [C-005].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(c), 1(d)
- **Would settle it:** Repeat samples at 0.1 and 0.2 nm with offset-corrected magnetometry.
- **Summary:** Magnetization falls overall, but 0.1 and 0.2 nm are not resolved and the listed value rises between them.

### A-02: Effective thickness from a fixed Ms

**Claim (verbatim).** "Assuming a constant intrinsic saturation magnetization (Ms ), the effective magnetic thickness of the CoFeB layer (see Fig. S2) is estimated as teff = (Mmeasured /Mref ) × t." (Sec. II, p. 2; SI Sec. 2)

**Internal evidence.** The arithmetic reproduces Fig. S2 (936/1650 × 0.7 = 0.40 nm). The premise, that the live CoFeB keeps Ms = 1650 kA/m and only loses thickness, is assumed. Every DMI value uses it. The moment alone fixes only the product Ms × t.

**Literature.** Ta intermixing lowers magnetization in CoFeB/Ta [C-004]; there the magnetic field falls gradually as the Ta content rises, which is a lower Ms in a mixed layer rather than a sharp dead layer. [C-005] reports a dead layer in MgO/CoFeB/Ta (1–5 nm) structures (abstract only). The 1650 kA/m value is cited to a thesis that could not be opened [C-009]; Fig. 1(d) also plots 1650±150 for the 0 nm film.

**Alternatives.** (i) Full thickness with reduced Ms (alloying). (ii) A mixture of both. (iii) Thickness or area error. Nothing in the paper separates them: no thickness series, no interface profile.

**Standard practice.** A dead layer is normally obtained from moment per area against CoFeB thickness (P-4, P-7, P-22). Not done here; this is needed because D from BLS scales linearly with Ms.

**Strongest reading.** t_eff is a nominal bookkeeping thickness that holds if the live CoFeB keeps the control-film Ms.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II, Figs. 1(d), S2; C-004
- **Would settle it:** A CoFeB-thickness series at fixed Ta, or depth-resolved magnetometry such as polarized neutron reflectometry.
- **Summary:** The estimate rests on an untested choice between a dead layer and a diluted Ms, and absolute DMI values depend on it.

### A-03: PMA is minimized

**Check.** Fig. 1(d): Keff is lowest at 0.3 nm (106±12 kJ/m3) among 0.1–0.4 nm; no Keff is given for 0 nm. At 0.4 nm it is 213±25, yet the OOP loop there is slanted and hard-axis-like (Fig. 1(a)), and Hk = 2Keff/(μ0 Ms) from Fig. 1(d) values is about 480 kA/m while its IP loop saturates near 300 kA/m (read). The 0.4 nm value is therefore doubtful.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a), 1(c), 1(d)
- **Would settle it:** The Keff integration for each sample, with the 0 nm sample included.
- **Summary:** Keff has a minimum at 0.3 nm within 0.1–0.4 nm; the 0.4 nm value sits uneasily with its own loops and no reference value is given.

## Group A summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
