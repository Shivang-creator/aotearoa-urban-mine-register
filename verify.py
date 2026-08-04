from decimal import Decimal as D

def r(x, n=2): return round(float(x), n)

# --- Inputs (all cited in the submission) ---
households      = 1_780_527          # Stats NZ 2023 Census
phones_per_hh   = D("1.5")
mass_g          = D("170")
au_grade_g_t    = D("141")           # g gold per tonne handsets
au_usd_oz       = D("4038.16")       # 3 Aug 2026
troy_oz_g       = D("31.1034768")
cu_fraction     = D("0.10")
cu_usd_t        = D("14368")
nzd_rate        = D("0.60")          # USD per NZD

# --- Stock ---
phones = D(households) * phones_per_hh
mass_t = phones * mass_g / D(1_000_000)

# --- Gold ---
au_usd_g = au_usd_oz / troy_oz_g
au_kg    = mass_t * au_grade_g_t / D(1000)
au_value = mass_t * au_grade_g_t * au_usd_g

# --- Copper ---
cu_t     = mass_t * cu_fraction
cu_value = cu_t * cu_usd_t

total_usd    = au_value + cu_value
per_device   = total_usd / phones
ceiling_usd  = per_device * D("0.60")          # after 40% processing/freight
ceiling_nzd  = ceiling_usd / nzd_rate

print("=== STOCK ===")
print(f"Hoarded phones            {phones:,.0f}")
print(f"Total mass                {r(mass_t,1):,} t")
print("\n=== GOLD ===")
print(f"Gold price                US${r(au_usd_g)}/g")
print(f"Contained gold            {r(au_kg,1)} kg")
print(f"Gold value                US${r(au_value/D(1000000),3)} M")
print("\n=== COPPER ===")
print(f"Contained copper          {r(cu_t,1)} t")
print(f"Copper value              US${r(cu_value/D(1000000),3)} M")
print("\n=== TOTALS ===")
print(f"Total priced value        US${r(total_usd/D(1000000),3)} M   (NZ${r(total_usd/nzd_rate/D(1000000),2)} M)")
print(f"Per device                US${r(per_device)}   (NZ${r(per_device/nzd_rate)})")
print(f"Redemption ceiling, dead  US${r(ceiling_usd)}   (NZ${r(ceiling_nzd)})")

# --- Ratios ---
reuse_nzd = D("60")
print(f"\nReuse : recovery price     {r(reuse_nzd/ceiling_nzd,1)}x")
print(f"Grade vs 5 g/t ore         {r(au_grade_g_t/5,1)}x")
print(f"Stock vs annual recycled   {r(mass_t/D(1600)*100,1)}% of 1,600 t")

# --- Carbon ---
reuse_share  = D("0.35")
kg_per_phone = D("55")
displacement = D("0.7")
reused   = phones * reuse_share
gross_t  = reused * kg_per_phone / D(1000)
net_t    = gross_t * displacement
recov_t  = au_kg * D("20000") / D(1000)        # 20 t CO2e per kg primary gold

print("\n=== CARBON ===")
print(f"Devices to reuse          {reused:,.0f}")
print(f"Gross avoided (1:1)       {r(gross_t,0):,} t CO2e")
print(f"Net avoided (x0.7)        {r(net_t,0):,} t CO2e")
print(f"Recovery leg avoided      {r(recov_t,0):,} t CO2e")
print(f"Reuse : recovery carbon   {r(net_t/recov_t,1)}x")
print(f"Car equivalent (4.6 t/yr) {r(net_t/D('4.6'),0):,} cars")
