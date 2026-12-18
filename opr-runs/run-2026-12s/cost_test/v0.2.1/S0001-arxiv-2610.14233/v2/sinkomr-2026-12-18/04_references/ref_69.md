# Reference [69]: Xu et al., Extended Kohler's Rule of Magnetoresistance, Phys. Rev. X 11, 041029 (2021)

**Why it is on the reading list.** High priority in Phase 1: theoretical basis of the method used for a headline claim

## 1. Record

Record check: matches. Crossref: "Extended Kohler's Rule of Magnetoresistance", Physical Review X 11(4), article 041029, issued 10 Nov 2021, 15 authors, first author Xu, licence CC BY 4.0. The arXiv record (arXiv:2109.08089) lists journal_ref "Phys. Rev. X 11, 041029 (2021)". Matches the paper's reference [69].
Notices on the source: none found (Crossref no update-to; no other check possible).

## 2. Access

Level reached: full text, with one caveat. Read at: https://arxiv.org/pdf/2109.08089 (version v1, 46 pages including supplementary information and figures; text and Figs. 1-2 inspected). The published PRX page was not fetched (journals.aps.org returned a challenge page), so wording in the published version may differ from v1.

## 3. What the source reports

- System, material or population: single crystals: the type-I Weyl semimetal TaP (two crystals), BaFe2(As1-xPx)2 (x = 0.25, 0.5), and undoped narrow-gap InSb. No thin films, no weak-localization regime.
- Method: MR = [rho(H) - rho_0]/rho_0 is replotted against H/(n_T rho_0). "In practice, we scale all the MR curves to the T = 300 K curve [i.e., n_T = 1 for MR(300K)] by varying n_T for each curve." The collapse is judged by eye on log-log plots (Fig. 2c); no numerical criterion, residual or uncertainty on n_T is given.
- Conditions or regime: n_T is defined as describing "the relative change induced by thermal excitation in the carrier density, with n_T = 1 denoting the original Kohler's rule" (Introduction). The rule is expected to be violated where carrier density is low enough that thermal excitation changes it, and to hold where density is high: "Kohler's rule should hold in materials where the carrier density is high enough such that its thermally-induced change is experimentally indiscernible". Conventional metals (10^28-10^29 m^-3) are given as such a case; TaP has about 5x10^24 m^-3. Derivation: for a compensated two-band system, MR = a_mu/e^2 [H/(n rho_0)]^2, so the rule holds if a_mu = (mu_h/mu_e)/(1+mu_h/mu_e)^2 is temperature independent; for low-mobility anisotropic single-band and multiband systems MR is approximately alpha [H/(n rho_0)]^2 (Eqs. S10, S15), i.e. quadratic, low-field.
- What the authors say n_T represents: "We expect n_T to reflect the temperature dependence of the carrier density in (1) single band (or one dominant band) systems and (2) in two-band and multi-band materials whose carrier density and mobility in all bands have the same or similar temperature dependence ... The temperature behavior of the thermal factor n_T depends on that of both carrier density and mobility, if a system ... has different temperature dependences for the carrier density and mobility in each band." For BaFe2(As1-xPx)2 the rule "is inconclusive in understanding the temperature dependence of n_T". They state that "other mechanisms can also cause violations of Kohler's rule".
- Main results: TaP: collapse onto the 300 K curve over MR from about 0.1 percent to 10^5 percent (Fig. 2c), with a single exponent m = 1.6; n_T falls monotonically from 1 at 300 K to 0.45 at 2 K, roughly proportional to T^2, and matches the Fermi-Dirac electron density calculated from the band structure (Fig. 3). InSb: n_T follows the intrinsic carrier density, "nearly indistinguishable" from the Hall density n_H (Fig. S11a), with a fitted band gap. BaFe2(As1-xPx)2 (MR up to 2 percent at 9 T): collapse works with n_T changing character near 50 K, attributed possibly to a transition (n_T described by a pseudogap form).
- Does n_T correspond to the Hall density? Only in InSb (n_H and n_i agree because mu_e/mu_h > 100). In the semimetal TaP the authors state "there is no reliable way to obtain the values of n in a semimetal from transport measurements" (Fig. S2: n_H differs from n in compensated systems).
- Range of the source's examples: TaP: MR up to 10^5 percent at 2 K and 9 T, rho_0 from about 2x10^-8 ohm m (2 K) to about 3x10^-7 ohm m (300 K) (read from Fig. 1, so RRR is about 15); BaFe2(As1-xPx)2: MR up to 2 percent at 9 T (the closest to the paper's regime); InSb: MR up to about 10^3 percent at T >= 240 K.
- Limitations its authors state: "Further work on more materials is needed to ultimately determine the limitations of our extended Kohler's rule."

Supporting quotation: "n_T describing the temperature dependence of the carrier density" (abstract); "Kohler's rule should hold in materials where the carrier density is high enough" (Introduction).

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "temperature-dependent carrier density, multiple carrier contributions, or more than one relevant scattering time [68,69]" (Results, p. 11-12) | causes of Kohler violation | E-02 |
| "We use the extended Kohler's rule as proposed by Xu et al. [69] where an additional factor of 1/n_T is used to account for the temperature-dependent carrier density." Eq. 4: MR = f(H/(n_T rho_0)) (p. 12) | the rule and its n_T | E-03, E-04 |
| "n_T can reflect the temperature dependence of the carrier density when the densities or mobilities of the contributing bands have the same or similar temperature dependence; otherwise n_T contains contributions from the temperature dependences of both the carrier densities and mobilities [69]" (p. 12) | n_T's meaning | E-03, E-04 |
| "determine n_T empirically, by collapsing each MR curve onto the 250 K data in the window 0-9 T with no assumed exponent or equating it with n_Hall" and Table I (p. 13); abstract "approximate collapse ... using an empirical temperature-dependent scaling factor" | the method of [69] (scaling each curve onto a reference curve) | E-04 |
| "n_T only rescales the field axis and cannot account for different slopes of the MR curves" (p. 12) | not from [69] directly; consistent with [69]'s requirement that curves be parallel in log-log | E-08 |

## 5. Alignment

- Same system, material or population? No. [69] uses bulk crystals (TaP, BaFe2(As,P)2, InSb), none a polycrystalline degenerate p-type film. The paper's films have n_Hall of 2.5-5.5x10^20 cm^-3 (2.5-5.5x10^26 m^-3), a high-density metallic regime in which [69] says Kohler's rule should hold with n_T near 1.
- Same regime? Not the same. [69]'s collapses cover MR of 0.1 to 10^5 percent over several decades of H/rho_0 in TaP, and the BaFe2(As,P)2 example reaches only 2 percent at 9 T; the paper's MR is 0.2-0.35 percent at 9 T, with RRR 1.1-1.4 (rho_0 nearly temperature independent over 20-250 K) and H/rho_0 spanning about one decade at each temperature, so the shape of each curve is a weak test of the collapse. In the paper, n_T values are 0.45-2.55 (non-monotonic for the 100 and 200 C films) while n_Hall is "close to unity". [69] interprets n_T as carrier density only where the bands' densities and mobilities share a temperature dependence; with n_Hall flat, the paper's own result implies, in [69]'s terms, that n_T is dominated by mobility or multi-band effects, which [69] describes as the case needing "detailed information on the carrier densities and mobilities of all bands". The paper states this caveat itself (p. 12) but its conclusion calls n_T an "empirical thermal scaling factor".
- Same quantity? n_T is defined and used identically (H divided by n_T rho_0, referenced to a chosen temperature; [69] uses 300 K, the paper 250 K, equivalent). The paper's free-parameter approach (one n_T per temperature, no independent check) matches [69]'s procedure for TaP, but [69] then checks n_T against independent theory (band-structure calculation, TaP) or independent data (n_H, InSb). The paper's own independent check (n_Hall) fails, so n_T has no independent confirmation.
- Experiment or theory, and does the paper treat it as the right one? Experiment plus derivation; the paper treats it as an empirical tool, appropriately in wording.
- Does the source report the opposite, or a null result? No. [69] does not state a collapse criterion, does not caution specifically about thin films, small MR or near-constant rho_0, and says the rule's limits are not yet known. A free per-temperature factor n_T on curves that are all power laws of the same shape H^m reduces to matching amplitudes (n_T proportional to A(T)^(-1/m), the paper's own algebra on p. 12), so a "collapse" is then guaranteed and shows nothing about carrier density (my inference, not a statement in [69]).

## 6. Citation verdict

Supports in part. [69] defines the rule and the factor n_T as the paper describes, and states the caveat on n_T the paper reports. But [69] demonstrates the rule in bulk crystals with large MR and an independent check of n_T, and it does not cover a degenerate metallic film with MR of 0.2-0.35 percent and RRR of 1.1-1.4. The paper's collapse of curves therefore does not carry over [69]'s physical reading of n_T.

## 7. Consequence

None made in the Phase 3 files. Claims affected: E-04 (headline: "approximate collapse ... using an empirical temperature-dependent scaling factor"): the collapse is reported honestly as empirical and approximate, but the source does not support reading it as evidence about the carrier density, and the weak shape constraint means the collapse is not a test; a narrower wording (an empirical amplitude rescaling) is supported. E-03 ("Hall carrier density alone is insufficient") is consistent with [69] (n_T may include mobility terms; Hall density in non-single-band systems is not n). E-02 (Kohler violation) is consistent with [69]. E-08 (n_T only rescales the field axis) matches [69]'s construction (only a horizontal shift in log-log), so it stands as a statement about the method.

Citation id in the citations table: C-016
