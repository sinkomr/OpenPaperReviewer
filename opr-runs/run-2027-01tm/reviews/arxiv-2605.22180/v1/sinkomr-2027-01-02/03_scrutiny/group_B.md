# Group B

### B-01: Ranges of Meff and HK

**Check.** The five Meff points in Fig. 3a (747 to 467 emu/cm³) match the text. HK values are not plotted; no uncertainties, γ or g-factor are given (P-2, P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 3a
- **Summary:** Meff values match Fig. 3a.

### B-02: Why Meff drops at 5 nm

**Claim (verbatim).** "A drastic reduction of Meff down to 467 emu/cc for FeSn/Py(5 nm) is due to the large value of HK and could be due to the strong spin-orbit coupling" (p. 5)

**Internal evidence.** HK is at most 89 Oe. The Meff drop from about 869 to 467 emu/cm³ corresponds to 4πΔM ≈ 5.0 kOe, some fifty times HK. In Eq. (1) HK and Meff are separate fit parameters, and the paper's own Eq. (3) and Fig. 3a attribute the whole thickness dependence of Meff to a surface anisotropy KS.

**Literature.** The RhSi/Py study cited [C-011] reports a smaller Meff change (630 against 692 kA/m) and suggests interfacial anisotropy; it does not attribute it to the anisotropy field.

**Alternatives.** Interface anisotropy (KS), or a magnetically dead or intermixed layer. Nothing separates them.

**Standard practice.** Moment per area against thickness (magnetometry) would separate KS from a dead layer (P-9).

**Strongest reading.** Meff falls roughly as 1/t, as an interface term would give.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, Fig. 3a
- **Would settle it:** Magnetometry of moment per area against Py thickness.
- **Summary:** HK ≤ 89 Oe cannot account for a kOe-scale change in 4πMeff.

### B-03: Range of inhomogeneous broadening

**Check.** The FeSn/Py(5 nm) line of Fig. 2d runs from about 35 Oe at 2.5 GHz to 122 Oe at 8 GHz, so its zero-frequency intercept is −5 ± 2 Oe, outside the stated 2.5–10.2 Oe. The other four thicknesses (Fig. S1) fall in about the stated range. A negative intercept indicates that Eq. (2) does not describe the 5 nm data, which scatter about the line by up to ≈10 Oe (P-7).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Would settle it:** A table of ΔH0 and α with uncertainties for every film.
- **Summary:** The plotted 5 nm fit has a negative intercept.

### B-04: αeff of FeSn/Py

**Claim (verbatim).** "the values of αeff were determined to be in the range of [(17.1 ± 0.6) − (44.1 ± 0.2)] × 10−3 for FeSn/Py(15 − 5 nm) films" (pp. 5–6)

**Internal evidence.** The slopes of Figs. 2d and S1e–h give values close to the quoted 17–44 ×10⁻³ (with γ/2π ≈ 2.94 MHz/Oe, which is a reviewer assumption). The uncertainty at 5 nm does not agree: text 44.1 ± 0.2 ×10⁻³, while the error bar in Fig. 3b spans about ±2.4 ×10⁻³, and the Fig. 2d points scatter by up to ≈10 Oe about the line.

**Literature.** Not a literature claim.

**Alternatives.** Not applicable to the values; their interpretation is B-06.

**Standard practice.** Fit weighting, number of films and uncertainty method are not stated (P-2, P-6, P-7).

**Strongest reading.** The damping of FeSn/Py is two to six times that of the Py films, rising as Py thins.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 5–6, Figs. 2d, 3b, S1
- **Would settle it:** Fit covariance output for each film.
- **Summary:** Values agree with the plots; the 5 nm uncertainty is about ten times too small.

### B-05: αeff of the reference Py films

**Claim (verbatim).** "[(6.5 ± 0.3) − (8.7 ± 0.4)] × 10−3 for Py(15 − 5 nm) films." (p. 6)

**Internal evidence.** Slopes digitized from the plotted reference fits are 2.4 (8 nm), 1.8 (10 nm), 1.9 (12 nm), 1.75 (15 nm) and 2.4 Oe/GHz (5 nm). With the conversion that reproduces the FeSn/Py values (about 2.9–3.0 ×10⁻³ per Oe/GHz) these are about 5.1–7.1 ×10⁻³. The 10, 12 and 15 nm films lie below the stated minimum of 6.5 ×10⁻³, and none reaches 8.7 ×10⁻³.

**Literature.** None needed.

**Alternatives.** A different γ for the Py films would have to differ by 25% or more, which is not expected for one material. The plotted lines may not be the fits that gave the numbers.

**Standard practice.** A per-film table would remove the ambiguity (P-12).

**Strongest reading.** The reference damping is several times smaller than that of FeSn/Py.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, S1e–h
- **Would settle it:** Tabulated α for each reference film.
- **Summary:** Stated 6.5–8.7 ×10⁻³ against about 5–7 ×10⁻³ from the plotted lines.

### B-06: Damping increase assigned solely to spin pumping

**Claim (verbatim).** "A large increase in αeff for FeSn/Py(t nm) films compared to Py(t nm) films directly indicates a giant enhancement of the damping constant solely due to the spin pumping effect into the AFM FeSn layer." (p. 6)

**Internal evidence.** Damping of FeSn/Py clearly exceeds that of Py (Figs. 2d, S1) and grows roughly as 1/t (Fig. 3b). That shows an interface-related loss. Nothing measured separates spin pumping from other interface losses. The intercept αint = 2.8 ×10⁻³ lies below every measured Py film (B-09), and the 5 nm linewidth data are poorly described by a line (B-03).

**Literature.** Zhu, Ralph and Buhrman report that in Pt/ferromagnet bilayers two-magnon scattering, not spin pumping, can dominate the thickness dependence of α, and that neglecting it and spin memory loss gives unphysically large apparent g [C-003]. FeSn/Py shows strong interfacial exchange coupling: exchange bias up to 220 Oe at 5 K with an onset near 300 K, attributed to uncompensated Fe spins at the FeSn(0001) surface [C-005]; the cited earlier work also reports exchange bias in FeSn(30)/Py [C-006].

**Alternatives.** (1) Exchange coupling to uncompensated ferromagnetic Fe planes of an A-type antiferromagnet, fluctuating or laterally disordered at room temperature on a 2.24 nm rough surface: adds damping only on contact. (2) Two-magnon scattering from that roughness. (3) Spin memory loss or intermixing at FeSn/Py. The rise of HK from 35–37 Oe (Py) to 65–89 Oe (FeSn/Py) shows the interface changes the static magnetics. The Al spacer (Fig. 4) suppresses most of the excess, which these contact effects predict. In reply, the α-against-1/t points of Fig. 3b are close to linear, which argues against a dominant 1/t² two-magnon term over 5–15 nm, but exchange coupling and spin memory loss can also follow 1/t. Static exchange bias has nearly vanished at 300 K [C-005]; that does not rule out dynamic coupling below the ordering temperature (reviewer's inference).

**Standard practice.** Out-of-plane FMR or a wide frequency range with a two-magnon term, and a spacer with known transparency, are the usual tests (P-5, P-14). None was done.

**Strongest reading.** FeSn contact greatly raises the Py damping. How much of the rise is spin current absorbed by FeSn is not determined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 5–6, Figs. 2–4; C-003; C-005
- **Would settle it:** Angle-dependent (out-of-plane) and broadband FMR separating two-magnon and exchange contributions, above and below the exchange-coupling temperature.
- **Summary:** Enhanced interface damping is shown; that it is solely spin pumping is not.

### B-07: MS and KS from Meff against 1/t

**Claim (verbatim).** "For the FeSn/Py film, we found the value of MS = (869 ± 26) emu/cc and KS = (1.03 ± 0.01) erg/cm2 ." (p. 6)

**Internal evidence.** A straight-line fit of the five plotted points gives MS ≈ 886 ± 15 emu/cm³ and |KS| = 1.15 ± 0.07 erg/cm² (unweighted, reviewer calculation), near the quoted 869 ± 26 and 1.03; the weighting is not stated. The quoted ±0.01 erg/cm² (1%) is not compatible with the 3% uncertainty on MS and the scatter. Eq. (3) has the wrong sign as written: with KS > 0 and a plus sign Meff would rise as t falls, but it falls. The µ0 also does not belong with the cgs units used.

**Literature.** Standard form: Meff = MS − 2KS/(µ0 MS t) in SI (reviewer's statement).

**Alternatives.** None for the fitted numbers.

**Standard practice.** State weighting and sign convention (P-2, P-12).

**Strongest reading.** MS near 870–890 emu/cm³ and an interface anisotropy of magnitude about 1 erg/cm².

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6, Eq. 3, Fig. 3a
- **Would settle it:** Corrected equation and fit covariance.
- **Summary:** Magnitudes reproduce; Eq. (3) sign and the KS uncertainty are wrong.

### B-08: Agreement with SQUID MS

**Check.** No SQUID value is quoted. The arXiv v2 of ref. 16 has no SQUID MS, and gives µ0Meff = 1.06 T (about 840 emu/cm³) for FeSn/Py(8 nm) [C-006], against 647 emu/cm³ here (Fig. 3a), so the earlier films or analysis differ. The published version was not opened.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-006
- **Would settle it:** The measured magnetometry MS of these Py films.
- **Summary:** No magnetometry value is given here or in the version of ref. 16 read.

### B-09: Intercept αint

**Check.** An unweighted refit of Fig. 3b gives (3.1 ± 0.5) ×10⁻³, consistent with the quoted value. As a physical Gilbert damping of this Py it is not supported: every reference Py film has α of about 5–9 ×10⁻³ (B-05). An intercept below the bulk value is a warning that the single-mechanism 1/t model is incomplete [C-003] (P-9, P-14).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; pp. 5–7; C-003
- **Would settle it:** A fit with α0 fixed from the reference films, with a two-magnon term.
- **Summary:** The intercept reproduces but is below the damping of the reference Py films.

## Group B summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-04, B-06, B-07
- Registry changes made in this phase: none
