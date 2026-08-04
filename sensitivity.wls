#!/usr/bin/env wolframscript
(* ::Package:: *)

(* Aotearoa Urban Mine Register
   Independent verification of every published figure, plus a sensitivity
   analysis on the refurbishable share -- the input the scheme hinges on.
   Run:  wolframscript -file sensitivity.wls                              *)

line[s_] := Print[ToString[s]];
fmt[x_, d_] := ToString[NumberForm[N[x], {20, d}]];
cnt[x_] := ToString[NumberForm[Round[N[x]], DigitBlock -> 3, NumberSeparator -> ","]];
rule = StringRepeat["-", 64];

(* ---------------- inputs (as published) ---------------- *)
households   = 1780527;                  (* Stats NZ 2023 Census        *)
perHousehold = 3/2;                      (* conservative vs 76-79% surveys *)
massEach     = Quantity[170, "Grams"];
auGrade      = 141;                      (* grams Au per tonne          *)
auPriceOz    = 4038.16;                  (* USD / troy oz, 3 Aug 2026   *)
cuFraction   = 1/10;
cuPriceTonne = 14368;                    (* USD / tonne, LME Aug 2026   *)
nzdRate      = 0.60;                     (* USD per NZD                 *)
processLoss  = 0.40;                     (* processing + freight        *)

(* ---------------- stock ---------------- *)
devices = households * perHousehold;
stockT  = UnitConvert[devices * massEach, "MetricTons"];

(* let Wolfram do the troy-ounce conversion rather than trusting a constant *)
auPriceG = auPriceOz / QuantityMagnitude[UnitConvert[Quantity[1, "TroyOunces"], "Grams"]];

auKg    = QuantityMagnitude[stockT] * auGrade / 1000;
auValue = QuantityMagnitude[stockT] * auGrade * auPriceG;
cuT     = QuantityMagnitude[stockT] * cuFraction;
cuValue = cuT * cuPriceTonne;
total   = auValue + cuValue;
perDev  = total / devices;

line[rule]; line["VERIFICATION OF PUBLISHED FIGURES"]; line[rule];
line[StringForm["Devices in drawers      `` ", cnt[devices]]];
line[StringForm["Total stock             `` t", fmt[QuantityMagnitude@stockT, 1]]];
line[StringForm["Troy oz -> g            `` g", fmt[QuantityMagnitude[UnitConvert[Quantity[1, "TroyOunces"], "Grams"]], 5]]];
line[StringForm["Gold price              US$`` /g", fmt[auPriceG, 2]]];
line[StringForm["Contained gold          `` kg", fmt[auKg, 1]]];
line[StringForm["Gold value              US$`` M", fmt[auValue/10^6, 3]]];
line[StringForm["Copper                  `` t  ->  US$`` M", fmt[cuT, 1], fmt[cuValue/10^6, 3]]];
line[StringForm["TOTAL                   US$`` M   (NZ$`` M)", fmt[total/10^6, 3], fmt[total/nzdRate/10^6, 2]]];
line[StringForm["Per device              US$``     (NZ$``)", fmt[perDev, 2], fmt[perDev/nzdRate, 2]]];
line[StringForm["Grade vs 5 g/t ore      ``x", fmt[N[auGrade/5], 1]]];
line[StringForm["Stock vs 1,600 t/yr     ``%", NumberForm[N[QuantityMagnitude[stockT]/1600*100], {4, 1}]]];

(* ---------------- the two pathways ---------------- *)
vDead = perDev * (1 - processLoss);      (* net material value, USD     *)
vWork = 60 * nzdRate;                    (* NZ$60 net refurb value      *)

line[""]; line[rule]; line["PATHWAY CEILINGS (USD)"]; line[rule];
line[StringForm["Dead device  v_d = US$``  (NZ$``)", fmt[vDead, 2], fmt[vDead/nzdRate, 2]]];
line[StringForm["Working      v_w = US$``  (NZ$``)", fmt[vWork, 2], fmt[vWork/nzdRate, 2]]];
line[StringForm["Ratio            ``x", fmt[N[vWork/vDead], 1]]];

(* ---------------- sensitivity: solved symbolically ---------------- *)
(* P[r] = maximum average redemption the reserve can support at
   refurbishable share r.  Linear in r, so invert it exactly.          *)
Clear[r, p];
P[r_] := r*vWork + (1 - r)*vDead;
rNeeded[p_] := r /. First@Solve[P[r] == p, r];

line[""]; line[rule]; line["SENSITIVITY: max supportable average redemption"]; line[rule];
line["   share r    US$/device   NZ$/device"];
Do[
  line[StringForm["   ``%        ``        ``",
    fmt[N[100 rr], 0],
    fmt[N@P[rr], 2],
    NumberForm[N[P[rr]/nzdRate], {5, 2}]]],
  {rr, {0, 0.10, 0.20, 0.25, 0.30, 0.35, 0.40, 0.50, 0.60}}];

line[""]; line["INVERTED -- share required to support a target payment:"];
Do[
  line[StringForm["   NZ$``  requires r = ``%",
    fmt[t, 0],
    NumberForm[N[100 rNeeded[t*nzdRate]], {4, 1}]]],
  {t, {10, 15, 20, 25, 30, 40}}];

(* ---------------- carbon ---------------- *)
kgPerDevice = 55; displacement = 0.7; auCO2perKg = 20000;
netCO2[r_] := devices*r*kgPerDevice*displacement/1000;
recovCO2 = auKg*auCO2perKg/1000;

line[""]; line[rule]; line["CARBON"]; line[rule];
line[StringForm["Reuse leg at r=35%      `` t CO2e", cnt[netCO2[0.35]]]];
line[StringForm["Recovery leg            `` t CO2e", cnt[recovCO2]]];
line[StringForm["Ratio                   ``x", NumberForm[N[netCO2[0.35]/recovCO2], {4, 1}]]];
line[StringForm["Cars off road (4.6 t)   ``", cnt[netCO2[0.35]/4.6]]];

(* ---------------- emit curve data for the figure ---------------- *)
pts = Table[{rr, N[P[rr]/nzdRate]}, {rr, 0, 0.6, 0.05}];
Export["sensitivity.json",
  <|"nzdPerDevice" -> pts,
    "assumed" -> {0.35, N[P[0.35]/nzdRate]},
    "floor"   -> {0.25, N[P[0.25]/nzdRate]},
    "vWorkNZD" -> vWork/nzdRate, "vDeadNZD" -> vDead/nzdRate|>, "JSON"];

line[""]; line["-> sensitivity.json written"];
