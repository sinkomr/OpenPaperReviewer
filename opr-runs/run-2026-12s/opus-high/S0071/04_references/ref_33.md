# Reference [33]: Klein et al., Ab initio calculations of XUV ground and excited states for first-row transition metal oxides, JPCC 127, 1077 (2023)

**Why it is on the reading list.** High priority in Phase 1: basis of the excited-state BSE method. It is also the benchmark for checklist item P-25 (reflectivity conversion) and for the thermal-contribution point (B-06).

## 1. Record

Record check: matches (doi:10.1021/acs.jpcc.2c06548)
Notices on the source: none found

## 2. Access

Level reached: full text (arXiv preprint 2209.06347). Read at: https://arxiv.org/abs/2209.06347

## 3. What the source reports

- System: first-row transition-metal oxides (TiO2, Cr2O3, MnO2, Fe2O3, Co3O4, NiO, CuO, ZnO)
- Method: OCEAN BSE with modifications for photoexcited (state-filling) and thermally expanded states
- Conditions: M2,3 edges; ground, state-filling and thermally expanded spectra
- Main results:
  - BSE reproduces XUV ground states;
  - state-filling and thermal-expansion differentials are given separately;
  - for Cr2O3, where only a reflectivity spectrum existed, the OCEAN absorption was converted to a reflectivity before comparison;
  - in the oxides, thermal expansion arises on "10’s to 100’s of picoseconds".
- Limitations its authors state: polaron formation dominates in the oxides on 1–10 ps, so state-filling alone does not match late times

Supporting quotation: "the following Matlab code was used to calculate the reflectivity spectrum of Cr 2O3 from the OCEAN calculated absorption spectrum" (SI)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 6 and p. 8: BSE excited-state approach; state filling "33,34" | the method | B-03, C-02 |
| SI p. 18: "a modification to the OCEAN code discussed previously.14" | the method | A-10 |

## 5. Alignment

- Same system? No: oxides, not a chalcogenide cluster crystal. The method is general.
- Same regime? The method is meant for transient XUV.
- Same quantity? Yes, core-level spectra.
- Experiment or theory? Theory.
- Opposite or null? No. The source models thermal effects separately and converts to reflectivity when comparing with reflectivity, which the paper does not state that it did for the transient spectra (A-09).

## 6. Citation verdict

Supports: it is the excited-state BSE method the paper applies.

## 7. Consequence

None. It is the benchmark for A-09 (Minor) and for the thermal alternative noted in B-06.

Citation id in the citations table: C-007
