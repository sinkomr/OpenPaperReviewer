# Reference [sinclair2022]: Sinclair et al. 2022, Proc. SPIE 12190, 121900W

**Why it is on the reading list.** High priority: firmware method basis

## 1. Record

Record check: matches
Notices on the source: none found

## 2. Access

Level reached: full text (relevant sections). Read at: https://arxiv.org/abs/2208.07465v1
Version read: arXiv:2208.07465v1, published version not opened
Open copies searched for: OpenAlex listed the arXiv copy (or the work is on arXiv).

## 3. What the source reports

- System, material or population: RFSoC ZCU111 readout design for CCAT
- Method: Design and RF loopback
- Conditions or regime: 512 MHz per channel, four channels of 1000 tones
- Main results: DDR4 waveform memory; 500 kHz bins reused; fine down-conversion by complex multiply with a pre-calculated waveform; phase PSD defined; one PCA template removed
- Limitations its authors state: Preliminary loopback only; CORDIC is not mentioned

Supporting quotation: "This waveform is the complex conjugate of the beat frequency between a tone and its corresponding FFT bin center frequency" (§3.3.5)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| §3.1, §3.2 | DDR4 waveform; approach for down-conversion | B-03, B-04 |

## 5. Alignment

Related system and quantity; differences in conditions are noted above. No null or opposite result for the cited use unless stated in the verdict.

## 6. Citation verdict

Supports in part: DDR4 and channelization are supported; the CORDIC step is not in the preprint.

## 7. Consequence

B-04 Partially Supported

Citation id in the citations table: C-002
