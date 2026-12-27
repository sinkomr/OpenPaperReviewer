# Methods deep-dive

## Topic 1: Coupon preparation and thermal history

**What the paper does.** Coupons follow the cavity recipes (Sec. II); PCT cooldown holds them 2-3 h at 85 K (p.7); no cavity cooldown is given.

**What standard practice requires.** Coupons standing in for cavity surfaces need matching hydride-relevant history, since hydride formation depends on the cooldown [C-002].

**Assessment.** Gap. It is the main obstacle to carrying coupon statistics to cavity performance.

**Claims affected.** B-02, D-04, E-02, E-06.

**What would close it.** Fast-cooled coupons, or the same coupon measured after fast and slow cooldowns.

## Topic 2: Tunneling statistics and classification

**What the paper does.** Maps of up to about 100 junctions, threshold "typically below 1.3 meV", one coupon per state (Figs. 3-12, Table II). Mapping at two scales and a repeat on a third coupon are sound features.

**What standard practice requires.** Stated counts, rejection rules, intervals and replicates.

**Assessment.** Gap. Text and Table II disagree (32/14% against 29/15%); counts are not listed; neighbouring junctions are correlated; a 29 against 15% difference on about 71 junctions has Fisher p ≈ 0.05 even treating junctions as independent.

**Claims affected.** C-02, C-03, C-04, C-05, C-09.

**What would close it.** A count table and at least three coupons per state.

## Topic 3: DOS modelling

**What the paper does.** Dynes fits for all maps; Usadel fits for reduced-gap spectra; Δ(T) for one junction of each kind.

**What standard practice requires.** A full statement of model, parameters and validity [C-001].

**Assessment.** Gap. Eqs. (3)-(4) are misprinted [C-001]; fitted parameters are not reported; map values for spectra that Dynes cannot fit are still Dynes values; Δ ≈ 0 points carry Γ/Δ = 100% (Fig. 5), which looks like a bound and enters the averages' spread.

**Claims affected.** B-03, D-01, D-03, E-03.

**What would close it.** Parameter tables and fit-quality measures.

## Topic 4: RF analysis

**What the paper does.** Q0(Eacc) and Rs(T) on 1.3 GHz cavities; fit with a constant prefactor (Eq. 5).

**What standard practice requires.** The BCS prefactor ∝ ln(kBT/ħω)/T [C-001].

**Assessment.** Data and Rres sound (refit reproduces Table I); Δ is model dependent by about 0.2 meV.

**Claims affected.** A-02, E-01, E-02.

**What would close it.** Mattis-Bardeen fits.

## Topic 5: Cross-technique correlations (Figs. 13, 14)

**What the paper does.** Plots RF quantities against coupon quantities, adding literature "Q-disease" values paired with the EP 200 µm coupon.

**What standard practice requires.** Matched pairs, every sample shown, x uncertainties.

**Assessment.** Gap, decisive for the correlation claims. The EP 200 µm numbers appear as Q-disease; the paper justifies this by the coupon cooldown, which the other coupons shared; its two-step state is omitted from Fig. 13; Fig. 14 includes an origin point.

**Claims affected.** E-06, E-08, E-09.

**What would close it.** Matched coupon-cavity sets.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Access to spectra and fit code, or enough detail to redo them.

**Assessment.** Gap.

**Claims affected.** C-02, D-01.

**What would close it.** Deposit spectra, positions and fits.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Uncertainties and counts | departs | C-02; Topic 2 |
| P-2 | All samples carried through | departs | E-06; Topic 5 |
| P-3 | Matched or replicated samples | departs | C-03, C-09 |
| P-4 | Alternatives to hydrides | departs | D-04 |
| P-5 | Numbers recompute | departs | E-04, E-09 |
| P-6 | Agreement across sections | departs | A-01, A-06, C-02 |
| P-7 | Competing DOS models | departs | D-01, D-03 |
| P-8 | Parameters and validity | departs | B-03, E-03 |
| P-9 | Matched cryogenic history | departs | B-02; Topic 1 |
| P-10 | Surface-resistance analysis | departs | A-02, E-02 |
| P-11 | Uniform minigap threshold | not enough detail to tell | C-02 |
| P-12 | Paired measured points | departs | E-06, E-09 |
| P-13 | Data and code | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
