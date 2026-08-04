# Aotearoa Urban Mine Register

**Reclassifying New Zealand's hoarded household electronics as a certified mineral reserve.**

📄 **[Read the proposal →](https://shivang-creator.github.io/aotearoa-urban-mine-register/)**

---

New Zealand recycles under 2% of its e-waste and is the only OECD country with no
regulated national scheme. A scheme has been designed and awaiting government
endorsement since 2023 — and it is funded by a fee on *new* purchases, which means
it has no claim on, and no funding for, any device already sitting in a New
Zealand home. That is where the richest material is.

This proposal certifies that household stock under a **JORC-derived reserve code**
— the reporting standard already mandatory in NZX listing rules since 1992 — so it
can be financed like any other mineral reserve, and the proceeds used to pay
households directly for what they return.

## The finding that shaped the design

```
US$8.96 M  ÷  2,670,790 devices  =  US$3.36 per device
```

The recoverable material in a hoarded handset is worth about three dollars.
Nobody empties a drawer for three dollars — which is why the redemption price has
to be split: roughly **NZ$60 for a device that still powers on, NZ$3 for one that
doesn't**. Reuse supports an 18× higher payment and avoids 28× more carbon than
material recovery. The household performs the triage because it is paid to.

## Reproducing the numbers

Every quantitative claim is computed in [`verify.py`](verify.py) from stated
inputs, with sources given in the proposal.

```
python3 verify.py
```

## Contents

| File | |
|---|---|
| [`index.html`](index.html) | The proposal as a web page |
| [`PROPOSAL.md`](PROPOSAL.md) | The same proposal in the five-section submission format |
| [`verify.py`](verify.py) | Reproduces every figure from stated inputs |

## Status

Prepared for the Resource Renewal Initiative 2026 (New Zealand Environmental
Health Organization Committee). All figures are published with their inputs so
they can be independently checked, disputed or improved. The household stock
estimate is explicitly *Inferred* under JORC terminology — replacing it with a
New Zealand survey figure is the first ask of the proposal.

## Licence

CC BY 4.0 — reuse freely with attribution.
