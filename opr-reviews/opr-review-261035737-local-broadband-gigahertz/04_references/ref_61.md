# Reference [61]: Davis, Kirtley, Moler, Sensors 20, 204 (2020), "Influence of Resonances on the Noise Performance of SQUID Susceptometers"

**Why it is on the reading list.** Main outside support for C-06 (probe self-resonances); ad hoc benchmark for P-27.

## 1. Record

Record check: mismatch (year: cited 2020; Crossref record 2019). The arXiv version says accepted 27 December 2019; volume 20 is the 2020 volume. A print-versus-online date difference, not an error that affects identification.
Notices on the source: none found.

## 2. Access

Level reached: full text (arXiv:1911.03836v2). Read at: https://arxiv.org/pdf/1911.03836

## 3. What the source reports

- System: Stanford scanning SQUID susceptometers (pickup loops and field coils).
- Method: JSPICE modelling of IVΦ characteristics with parasitic LC elements; noise calculations.
- Main results: anomalies in the IV characteristics are attributed to parasitic LC resonances driven by the Josephson oscillations; damping resistors reduce them.
- Limitations: qualitative reproduction.

Supporting quotation: "These sensors often have striking anomalies in their current–voltage characteristics, which we believe to be due to electromagnetic resonances." (abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "This effect is likely associated with an eigenmode of the SQUID tip, leading to particularly efficient absorption at this frequency 61" (SI 7.3) | probe eigenmodes give frequency-selective absorption | C-06 |

## 5. Alignment

- Same system: no; a planar susceptometer with coils, not a SQUID-on-tip with long leads.
- Same regime: GHz parasitic resonances, yes.
- Same quantity: the source concerns resonances excited internally by the Josephson oscillation, visible as IV anomalies; the paper uses it for resonant absorption of external microwave radiation by the probe. Related but not the same mechanism.
- No opposite result.

## 6. Citation verdict

Supports in part: the source establishes that SQUID sensors host GHz electromagnetic resonances, but does not show resonant absorption of external microwaves by a probe.

## 7. Consequence

C-06 stays Partially Supported on the paper's own evidence (see group C).

Citation id in the citations table: C-007
