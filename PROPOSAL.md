# Aotearoa Urban Mine Register

### Reclassifying New Zealand's hoarded electronics as a certified mineral reserve

*Submission to the Resource Renewal Initiative — New Zealand Environmental Health Organization Committee, 2026*

---

## 1. Project Overview

New Zealand recycles less than 2% of its electronic waste and is the only country
in the OECD without a regulated national e-waste scheme. The scheme designed to
fix this has been finished and waiting since 2023.

This proposal argues that the delay is not the only problem — the design itself
has a structural blind spot. New Zealand's largest and richest deposit of
recoverable electronic material is not in its landfills or its waste stream. It
is in household drawers, and the scheme currently on the table is, by
construction, incapable of reaching it.

The **Aotearoa Urban Mine Register** proposes a different instrument. Rather than
treating hoarded electronics as waste awaiting collection, it treats them as an
undeveloped mineral deposit and applies the reporting, classification and
financing machinery that New Zealand already uses for mineral reserves — the
**JORC Code**, which has been mandatory under NZX listing rules since 1992.

Four moves:

1. **Measure** the national household stock of electronic devices and its
   recoverable material content.
2. **Certify** that stock under an urban-mining adaptation of the JORC
   classification system, producing a reserve statement of known confidence.
3. **Finance** against the certified reserve, as mining companies routinely
   finance against ore they have not yet extracted.
4. **Mobilise** the stock by paying households directly for returned devices, at
   a price that is deliberately and steeply differentiated between devices that
   still work and devices that do not.

The economic analysis in Section 3.4 shows why the fourth step must be
differentiated. It is not a refinement. It is the difference between a scheme
that works and one that cannot pay enough to move anything.

---

## 2. Background and Problem Statement

### 2.1 New Zealand is the OECD outlier

| Indicator | Value |
|---|---|
| E-waste generated annually | ~80,000–99,000 tonnes (~20 kg per capita) |
| Recycled | **<2%** (~1,600 tonnes) |
| Landfilled | ~97,000 tonnes |
| Regulated national e-waste scheme | **None** — the only OECD country without one |
| Status of "priority product" declaration | Declared July 2020. Still not accredited, six years later |
| Domestic refining capacity | None. 19,000 t exported in 2020, 98% to South Korea |

New Zealand therefore pays to ship unrefined material offshore, and then pays
again to import the refined metal back. The Ministry for the Environment's own
position identifies a further obstacle: **there is no reliable data on the size
of the domestic e-scrap sector or the stock it might draw on.**

### 2.2 The problem is not intent, and it is not technology

New Zealand declared electrical and electronic products a priority product under
the Waste Minimisation Act in July 2020. TechCollect NZ was funded to design a
regulated product stewardship scheme and delivered its final reports in mid-2023.
The design has been complete for three years and is still awaiting government
endorsement, with no start date set.

The intent exists. The design exists. The technology to shred, separate and
refine electronics has existed for decades. What does not exist is a mechanism
that makes the recovery pay for itself without waiting on an appropriation.

### 2.3 The blind spot: an advance fee cannot reach an existing stock

The designed scheme is **user-pays**: a fee is added to the price of a new device
at the point of purchase, and that fee funds the device's eventual recovery.

This is a sound model for material entering the market from the day the scheme
starts. It has one unavoidable consequence:

> **Every device already in a New Zealand home is permanently outside the
> mechanism intended to recover it.** No fee was ever paid on it. The scheme has
> no funds attached to it and no claim over it.

This matters far more than it first appears, because of *which* devices those
are. International survey evidence consistently finds that obsolete small
electronics are hoarded rather than discarded — roughly 76–79% of households
report keeping unused smartphones, and over half keep more than one. Material
Focus finds the average household stockpile rising from 20 to 30 items in four
years. A European study found that 17% of all electrical items in households are
no longer in use.

And hoarded devices are not a random slice of the waste stream. **They are the
richest fraction of it.** Smartphones and laptops carry the highest
concentration of gold, palladium, silver and cobalt of anything in the category.
A tonne of end-of-life smartphones contains on the order of 141 grams of gold —
against typical gold ore at roughly 5 grams per tonne.

So the position New Zealand is heading toward is this: after a six-year delay, it
will stand up a scheme that on its first day of operation is blind to what is
probably its most valuable recoverable material, because that material was
purchased before the scheme existed.

### 2.4 Why the existing framing keeps producing the same answer

Every proposal currently in front of New Zealand policymakers is a **collection
logistics** proposal: more drop-off points, more collection events, a levy to pay
for the trucks. Collection logistics is the correct frame for material that is
*already moving*. It is the wrong frame for material that is *stationary by
choice*.

A drawer is not an access problem. A 2006 New Zealand survey found 85% of
respondents willing to take items to a neighbourhood collection point — the
willingness was already there twenty years ago, and the rate is still under 2%.
Adding a twelfth drop-off point to a town does not change the decision of someone
who has never once considered making the trip.

Stationary material needs a **price**, not a bin.

---

## 3. Proposed Solution

### 3.1 Architecture

```mermaid
flowchart TB
    subgraph MEASURE["1 · MEASURE"]
        A1["Device sales history<br/>(import & retail records)"]
        A2["Household survey panel"]
        A3["Device-model → material<br/>composition database"]
        A1 --> A4["National stock estimate<br/>by device class"]
        A2 --> A4
        A3 --> A4
    end

    subgraph CERTIFY["2 · CERTIFY"]
        A4 --> B1["Urban Mine Resource<br/><i>Inferred → Indicated → Measured</i>"]
        B1 --> B2["Urban Mine Reserve<br/><i>Probable → Proven</i><br/>economically recoverable fraction"]
        B2 --> B3["Reserve statement signed by<br/>a Competent Person<br/>(JORC-UM adaptation)"]
    end

    subgraph FINANCE["3 · FINANCE"]
        B3 --> C1["Forward sale of a fraction of<br/>certified tonnage to refiners"]
        B3 --> C2["Debt raised against the<br/>certified reserve"]
        C1 --> C3["Redemption Fund"]
        C2 --> C3
    end

    subgraph MOBILISE["4 · MOBILISE"]
        C3 --> D1{"Device returned<br/>— does it power on?"}
        D1 -->|"Yes"| D2["<b>High redemption price</b><br/>~NZ$50–60<br/>routed to refurbishment"]
        D1 -->|"No"| D3["<b>Floor price</b><br/>~NZ$3<br/>routed to material recovery"]
        D2 --> D4["Resale into domestic<br/>second-hand market"]
        D3 --> D5["Consolidation → export<br/>to refiner"]
    end

    D4 -.->|"revenue"| C3
    D5 -.->|"revenue"| C3
    D4 -.->|"device re-enters stock,<br/>updating the register"| A4
```

The dotted lines matter. Revenue from both output legs returns to the Redemption
Fund, so the scheme is self-sustaining after bootstrap rather than dependent on
an ongoing appropriation. And refurbished devices re-entering circulation are
written back to the register, so the reserve estimate improves rather than
degrades over time.

### 3.2 Instrument 1 — The Register (Measure)

The Register is a national estimate of the stock of electronic devices held in
New Zealand households, resolved by device class and translated into recoverable
material mass through a device-model composition database.

It is built from three independent sources, which is what allows confidence to be
graded rather than asserted:

- **Import and retail sales history**, giving the total quantity of each device
  class that has entered the country by year.
- **A household survey panel**, giving retention and hoarding rates by device
  class and region.
- **A device-model → material composition database**, mapping each model to its
  gold, silver, palladium, copper, cobalt, aluminium and rare-earth content.

Stock is then estimated as *devices sold* minus *devices already recovered* minus
*devices exported or destroyed*, cross-checked against survey-derived retention
rates.

This directly answers the data gap the Ministry for the Environment has itself
identified as a barrier.

### 3.3 Instrument 2 — JORC-UM Classification (Certify)

This is the core of the proposal, and the reason it is not merely another
inventory.

The JORC Code — the Australasian Code for Reporting of Exploration Results,
Mineral Resources and Ore Reserves — has been **incorporated into New Zealand
Stock Exchange listing rules since 1992**. It is not a metaphor imported from
another industry. It is an existing standard with existing legal force in New
Zealand, maintained by AusIMM, the AIG and the Minerals Council of Australia, and
it is the instrument that makes an undeveloped deposit financeable.

JORC's structure maps onto a household device stock with unusual precision:

| JORC concept | Urban-mining equivalent (JORC-UM) |
|---|---|
| **Mineral Resource** — material of intrinsic economic interest, in known quantity and grade | **Urban Resource** — total recoverable material in the national household stock |
| *Inferred* — estimated from limited sampling | Estimated from sales history and composition data alone |
| *Indicated* — confidence sufficient for planning | Sales history corroborated by a statistically valid household survey |
| *Measured* — highest confidence | Individually registered devices with confirmed model and location |
| **Ore Reserve** — the economically mineable part of a Resource | **Urban Reserve** — the fraction recoverable at a redemption price households will actually accept |
| *Probable* / *Proven* | Graded by the confidence of the underlying Resource and the demonstrated response to redemption pricing |
| **Modifying Factors** — mining, processing, infrastructure, economic, legal | Collection logistics, refurbishment capacity, export licensing under Basel, redemption price elasticity |
| **Competent Person** — a named, qualified professional who signs the statement and bears responsibility | A named, accountable signatory to the reserve statement, drawn from materials engineering and waste sector practice |

The consequence is the point. Once a stock is classified this way, it stops being
an estimate in a report and becomes **an asset with a defined confidence level
that a lender or an offtake partner can underwrite**. That is precisely the
function JORC performs for conventional mining, and it is the function no urban
mining programme anywhere currently has.

### 3.4 Instrument 3 and 4 — Financing and Redemption, and why the price must be split

Here the analysis produces its most important result, and it is not the one we
expected.

**Worked example: New Zealand's hoarded smartphone stock.**

*All assumptions are stated so the calculation can be checked and disputed.*

| # | Input | Value | Source / basis |
|---|---|---|---|
| 1 | NZ households | 1,780,527 | 2023 Census (conservative — uses 2023, not a 2026 projection) |
| 2 | Hoarded smartphones per household | 1.5 | Conservative against surveys showing 76–79% hoard ≥1 and >50% hoard multiple |
| 3 | **Hoarded smartphones, total** | **2,670,790** | 1 × 2 |
| 4 | Mass per handset | 170 g | Typical, battery included |
| 5 | **Total stock mass** | **454 tonnes** | 3 × 4 |
| 6 | Gold grade | 141 g/tonne | Conservative published figure for end-of-life smartphones; other studies cite up to 340 g/t |
| 7 | **Contained gold** | **64.0 kg** | 5 × 6 |
| 8 | Gold price | US$129.83/g | US$4,038.16/troy oz, 3 Aug 2026 |
| 9 | **Gold value** | **US$8.31 M** | 7 × 8 |
| 10 | Copper fraction | 10% by mass | Conservative; smartphones commonly cited at 10–15% |
| 11 | Copper price | US$14,368/tonne | LME, Aug 2026 |
| 12 | **Copper value** | **US$0.65 M** | 5 × 10 × 11 |
| 13 | **Total priced material value** | **US$8.96 M** *(≈ NZ$14.9 M at 0.60)* | 9 + 12 |

Silver, palladium, cobalt, aluminium and rare-earth elements are **excluded**
from this figure. The real number is higher.

Two results follow immediately.

**Result A — the stock is large relative to what New Zealand actually recovers.**
At 454 tonnes, the hoarded smartphone stock alone is **roughly 28% of the total
mass New Zealand currently recycles in an entire year** (~1,600 t) — and it is
vastly richer per tonne than the mixed stream that makes up that 1,600 t. It is
sitting still, and no proposed instrument touches it.

**Result B — and this is the finding that shapes the whole design — the material
value per device is far too small to mobilise anything.**

```
US$8.96 M  ÷  2,670,790 devices  =  US$3.36 per device
```

After processing, consolidation and freight — conservatively 40% — the material
value alone supports a redemption ceiling of roughly **US$2.00, about NZ$3.36 per
phone.**

**Nobody empties a drawer for three dollars.**

This is, we believe, the actual reason every pure-recycling scheme fails to
mobilise household hoards, and it is not a problem that better collection
logistics can solve. The economics of material recovery simply cannot generate a
payment large enough to change a household's behaviour.

The reuse pathway can. A working second-hand smartphone sells in the New Zealand
market for NZ$80–250; net of refurbishment, testing and data sanitisation, a
conservative net recovery is **NZ$60 (US$36) per device.**

| Pathway | Net value per device | Supportable redemption price |
|---|---|---|
| Material recovery (dead device) | US$3.36 | ~NZ$3.36 |
| Reuse / refurbishment (working device) | US$36.00 | ~NZ$50–60 |

**The reuse pathway supports a redemption price roughly 18× higher.**

A scheme that treats every returned device identically is forced to price at the
lower ceiling, because it cannot tell the two apart at intake. It therefore
offers NZ$3, and mobilises nothing. **Differentiated redemption pricing is
therefore not a feature of this proposal — it is the mechanism that makes it
solvent.**

It also produces the correct environmental outcome as a side effect. Because the
working device is worth more to the household, the price signal itself routes
functional devices into reuse without requiring anyone to sort, inspect or
enforce. The household performs the triage, because it is paid to.

**Financing.** With a certified JORC-UM reserve, the Redemption Fund can be
capitalised in two ways used routinely in conventional mining: a **forward sale**
of a fraction of the certified tonnage to an offtake refiner at a discount to
spot, and **debt raised against the reserve statement**. Both are ordinary
instruments. What has been missing is not the instrument but the certified
reserve to apply it to.

### 3.5 Sensitivity: what the scheme can actually afford to pay

The refurbishable share is the one input that cannot yet be sourced from New
Zealand data, and the entire design rests on it. Rather than assert 35% and move
on, the model is solved across its whole range.

Let *r* be the share of returned devices that still function. The maximum average
redemption the reserve can support is

> **P(r) = r · v_w + (1 − r) · v_d**,  where v_w = NZ$60 and v_d = NZ$3.36

| Refurbishable share *r* | Max average redemption | of which, from metal |
|---|---|---|
| 0% | NZ$3.36 | NZ$3.36 |
| 10% | NZ$9.02 | NZ$3.02 |
| 20% | NZ$14.69 | NZ$2.69 |
| **25%** *(claimed floor)* | **NZ$17.52** | NZ$2.52 |
| 30% | NZ$20.35 | NZ$2.35 |
| **35%** *(assumed)* | **NZ$23.18** | NZ$2.18 |
| 40% | NZ$26.01 | NZ$2.01 |
| 50% | NZ$31.68 | NZ$1.68 |
| 60% | NZ$37.34 | NZ$1.34 |

The metal contribution never grows. It is NZ$3.36 at best, and it *falls* as the
share rises, because a device routed to reuse does not have its material
recovered in the same period. **Essentially the entire payment capacity comes
from reuse, at every value of *r*.**

Inverting P(r) gives the planning numbers directly:

| Target average redemption | Refurbishable share required |
|---|---|
| NZ$10 | 11.7% |
| NZ$15 | 20.6% |
| NZ$20 | 29.4% |
| NZ$25 | **38.2%** |
| NZ$30 | 47.0% |
| NZ$40 | 64.7% |

Two consequences worth stating plainly. First, a NZ$25 average redemption
requires a 38.2% share — **above the 35% this proposal assumes**. The assumption
does not cover that price point, and a business case built on it should not claim
otherwise. Second, below roughly a 21% share the scheme cannot support even NZ$15
per device, at which point the design must change rather than simply be re-costed.

This converts the proposal's weakest assumption into a specific, falsifiable
target for the regional trial proposed in Section 6 — which is the honest way to
carry an assumption of this weight.

*Every figure in this document, including this section, was computed and verified
independently in Wolfram Language. The script is published as `sensitivity.wls`
and reproduces the assay, the pathway ceilings, the sensitivity curve and the
carbon analysis from the stated inputs.*

---

## 4. Innovation Highlights

**1. It creates a new asset class rather than a new waste service.**
Every existing e-waste intervention — collection networks, advance recycling
fees, take-back mandates, drop-off events — treats the material as a liability to
be managed at cost. Classifying it as a reserve makes it an asset that can be
measured, audited, financed and traded. That is a category change, not an
improvement.

**2. It maps onto a standard that already has legal force in New Zealand.**
JORC has been mandatory in NZX listing rules since 1992. Proposing a JORC-UM
adaptation borrows an existing, regulator-recognised, capital-market-trusted
framework instead of inventing a new certification nobody has reason to believe.
The Resource/Reserve split and the Inferred/Indicated/Measured confidence ladder
transfer to a household device stock almost without modification — including the
Competent Person requirement, which supplies accountability that voluntary
e-waste reporting has never had.

**3. It solves the funding deadlock rather than joining the queue for it.**
New Zealand's scheme has been designed and waiting for government endorsement
since 2023. A reserve-backed instrument raises its own capital from the value of
the material, and does not require an appropriation to begin.

**4. It reaches the material that the designed scheme structurally cannot.**
An advance recycling fee has no claim on a device purchased before the scheme
existed. A redemption payment has no such limitation — it is paid on presentation
of the device, regardless of when it was bought. This is the only mechanism we
are aware of that addresses the legacy stock directly.

**5. The pricing structure performs the sorting.**
Differentiated redemption prices make the household the sorting mechanism. Every
conventional design pays for inspection and triage at a facility; this one pays
the household to do it at the point of return, and pays less in total for a
better outcome. Section 3.4 shows this is not an optimisation — without it the
scheme cannot pay enough to function at all.

**6. It converts an admitted data gap into an asset.**
The Ministry for the Environment names lack of data as a barrier. Under this
proposal, the act of closing that gap does not merely inform policy — it produces
the certified reserve statement that the financing depends on. The data
collection is the first productive step, not a precondition to it.

---

## 5. Sustainability Impact Analysis

### 5.1 Carbon impact

The dominant environmental benefit is **avoided manufacturing**, not avoided
mining. Smartphone manufacture accounts for roughly 80% of a handset's lifecycle
emissions, conservatively 55 kg CO₂e per device.

| Assumption | Value |
|---|---|
| Hoarded stock | 2,670,790 devices |
| Share still functional and refurbishable | 35% (conservative — most devices are drawered while working) |
| Devices routed to reuse | 934,777 |
| Manufacturing emissions avoided per device | 55 kg CO₂e |
| Gross avoided emissions (1:1 displacement) | 51,400 t CO₂e |
| **Displacement factor applied** | **0.7** (refurbished sales do not displace new sales one-for-one) |
| **Net avoided emissions** | **≈ 36,000 t CO₂e** |

For comparison, the material-recovery leg — 64 kg of gold recovered rather than
mined, at roughly 20,000 kg CO₂e per kg of primary gold — avoids approximately
**1,300 t CO₂e.**

> **The reuse leg delivers roughly 28 times the carbon benefit of the recovery
> leg.** This is the quantitative justification for reuse-first redemption
> pricing, and it points the same direction as the economic analysis in Section
> 3.4. Both say: pay more for the working device.

36,000 t CO₂e is approximately equivalent to removing **7,800 cars** from New
Zealand roads for a year.

### 5.2 Toxicity and environmental health

Approximately 97,000 tonnes of New Zealand e-waste is landfilled annually.
Lithium-ion cells — present in essentially every hoarded phone and laptop —
represent both a leachate risk and a documented and growing cause of fires in
waste collection vehicles and transfer stations. Mobilising the hoarded stock
through a controlled channel removes cells from the residual waste stream at the
point where they are most concentrated and most hazardous.

### 5.3 Resource sovereignty

New Zealand currently exports unrefined e-scrap — 98% of it to South Korea — and
repurchases the refined metal at a premium. The reuse leg does not export at all:
a refurbished device retains its full material content inside New Zealand and
delivers its value domestically. Every device diverted to reuse is a unit of
material that does not leave the country and does not have to be bought back.

### 5.4 Economic sustainability of the scheme itself

| Property | Assessment |
|---|---|
| Capital requirement | Raised against the certified reserve, not appropriated |
| Ongoing funding | Both output legs return revenue to the Redemption Fund |
| Dependence on political timing | None after bootstrap — the reason the current scheme has stalled |
| Behaviour required of households | A single transaction with immediate cash return |
| Scaling | The register improves with use; refurbished devices are written back to it |

### 5.5 Equity and access

The redemption payment is worth proportionally more to lower-income households,
which reverses the distributional effect of the advance-fee model. An advance
recycling fee is a flat charge on the purchase of a new device and is therefore
regressive. A redemption payment on return is progressive. For New Zealand's
dispersed rural population — where drop-off density is worst — a payment large
enough to justify the trip is the only instrument that plausibly reaches them at
all.

### 5.6 Limitations and honest risks

- **The stock estimate is Inferred until surveyed.** The 1.5 devices/household
  assumption is drawn from UK, US and European survey data, not New Zealand data.
  The first task of the Register is to replace it with a domestic figure — and
  under JORC-UM the estimate is explicitly labelled with that lower confidence
  rather than presented as fact.
- **The 35% refurbishable share is the single most sensitive input.** The scheme's
  solvency depends on it, because the reuse leg subsidises the recovery leg.
  Section 3.5 quantifies this exactly: the assumption supports an average
  redemption of NZ$23.18, a NZ$25 average would require 38.2% — more than we
  assume — and below roughly 21% the scheme cannot support even NZ$15 per device.
- **Refurbishment capacity is a real constraint.** New Zealand's existing
  refurbishment sector is small. Scaling it is a prerequisite, and is a slower
  process than building collection points.
- **Commodity price exposure.** The reserve is valued at spot. Forward sales
  hedge part of this by design, but not all of it.
- **Basel Convention compliance.** The residual export leg is subject to
  transboundary movement controls currently under consultation in New Zealand,
  which may tighten. This affects the smaller of the two legs, and reinforces the
  case for prioritising the domestic reuse pathway.

---

## References

1. *Electronic waste in New Zealand* — Wikipedia. Tonnage, recycling rate, export destinations, scheme history.
2. TechCollect NZ — *E-Product Stewardship, Aotearoa New Zealand.* https://techcollect.nz/e-waste-product-stewardship-new-zealand/
3. RNZ, *Why we send our precious e-waste offshore.* https://www.rnz.co.nz/news/thedetail/571731/why-we-send-our-precious-e-waste-offshore
4. NZ Ministry for the Environment — *Transboundary movement control of all e-waste under the Basel Convention* (consultation). https://consult.environment.govt.nz/waste/e-waste/
5. NZ Ministry for the Environment — *Waste and Resource Efficiency Work Programme 2024–2026.*
6. Greenbox New Zealand — *Addressing New Zealand's Great E-Waste Problem.* https://www.greenbox.co.nz/2024/07/26/addressing-new-zealands-great-e-waste-problem/
7. JORC — *The JORC Code, 2012 Edition.* https://www.jorc.org/docs/jorc_code2012.pdf
8. AusIMM — *Codes and Standards.* NZX incorporation of the JORC Code since 1992.
9. UNDP — *There is more gold in a tonne of phones than a tonne of gold ore.*
10. Material Focus (UK) — household electronics stockpiling surveys.
11. SellCell / SellMobile — *Electronics Hoarding Survey*, 2025.
12. Stats NZ — *2023 Census population, dwelling and housing highlights*; *National population estimates, 31 March 2026.*
13. Trading Economics — gold and copper spot prices, August 2026.
14. Kasulaitis et al. / Massey University — *Is Voluntary Product Stewardship for E-Waste Working in New Zealand? A Whangarei Case Study.* https://doi.org/10.3390/su11113063

---

*All quantitative claims in this document are shown with their inputs and sources
so that they can be independently checked, disputed or improved. Where New
Zealand-specific data does not exist, international figures have been used and
labelled as such, and the conservative end of the published range has been taken
in every case.*
