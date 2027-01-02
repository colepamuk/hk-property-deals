import sys, json, html
sys.path.insert(0, '/home/user/hk-2026-deals')
from deals import DEALS, RECEIVERSHIP, LEASING, FOR_SALE
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

ORDER = ["Office", "Retail", "Industrial", "Hotel", "Student housing", "Serviced apartments", "Residential en bloc", "Development site"]
for d in DEALS:
    d.setdefault("per_unit", "")
    d.setdefault("year", 2026)   # deals signed in 2027 carry year=2027
YEARS = sorted({d["year"] for d in DEALS} | {2026, 2027}, reverse=True)
DEALS.sort(key=lambda d: (-d["year"], ORDER.index(d["sector"]), -(d["price"] or 0)))

# NEW / UPDATED badges: anything added or changed in the 7 days up to UPDATED.
from datetime import date, timedelta
UPDATED = date(2027, 1, 2)
CUTOFF = (UPDATED - timedelta(days=6)).isoformat()
for lst in (DEALS, RECEIVERSHIP, LEASING, FOR_SALE):
    for x in lst:
        x["badge"] = "new" if x.get("added", "") >= CUTOFF else "updated" if x.get("changed", "") >= CUTOFF else ""
def badge(x):
    return {"new": '<span class="new">NEW</span> ', "updated": '<span class="new upd">UPDATED</span> '}.get(x["badge"], "")
N_NEW = sum(1 for lst in (DEALS, RECEIVERSHIP, LEASING, FOR_SALE) for x in lst if x["badge"])

# ---------------- Market commentary (each point carries its source) ----------------
HEADLINE = ("2026 was a year of capitulation and recovery side by side: distressed sellers cleared assets at 40–70% "
            "below their peak prices, while cash-rich end-users, state-linked buyers, education operators and Southeast Asian capital bought.")
KPIS = [
    ("HK$47.5bn", "commercial investment, Jan–Nov 2026", "Colliers"),
    ("85%", "share of foreign capital from Southeast Asia (HK$9.3bn)", "Colliers"),
    ("+18.7%", "core Central Grade A rents, first 11 months of 2026", "JLL"),
    ("12.0%", "overall Grade A office vacancy, Nov 2026 (Central 6.6%)", "JLL"),
]
COMMENTARY = [
  ("Investment volume: the market reopened, on the back of distressed sales", [
    "Colliers counts HK$47.5bn of commercial deals in the first 11 months of 2026, already above all of 2025. Local investors put in HK$27.3bn; Southeast Asian buyers put in HK$9.3bn, 85% of the foreign total.",
    "Full-year estimates: Cushman & Wakefield puts 2026 non-residential deals over HK$100m at about HK$53.8bn (97 deals to 7 Dec, up about 33% on 2025's HK$40.4bn; Southeast Asian buyers 23%, hotels and rental housing about a quarter) and expects about HK$50bn in 2027 as fewer receivership assets come through. JLL counts HK$44.1bn of commercial deals of HK$50m or more, with H2 up 12.1% to HK$23.3bn. Midland: 4,320 registered IC&I transactions in Jan–Oct, up 15.1% YoY.",
    "CBRE puts Q3 at about HK$18.5bn (+83% QoQ) and HK$43.6bn year to date. JLL had Q2 at US$3.1bn, up 129% YoY and the fastest growth in APAC. The houses' totals differ because they use different deal-size thresholds.",
    "Receivership sales were the price-setters. Kingboard paid HK$2.7bn for NEO (about 70% below its 2017 cost); 299QRC went at about 71% off; Konnect at about 40% off; Harbourfront Landmark at about 72% off; Shimao's two Tung Chung hotels at 58% below the 2023 ask. SCMP reports lenders now push for exits rather than extensions.",
  ]),
  ("Office: prime Central is recovering fast, decentralised districts are not", [
    "JLL: core Central rents rose 18.7% in the first 11 months of 2026, the strongest gain in 15 years, and Central vacancy fell to 6.6% from 11% at end-2025. Overall Grade A vacancy is 12.0%, but Kowloon East is close to 20%.",
    "Capital values were still about 51% below their Q4 2018 peak in mid-2026 and rose only about 3.5% over the year. That leaves owner-occupiers buying below replacement cost: DBS (HK$17,238 psf at The Center), Dah Sing (Viva Place), the EAA and Laservall.",
    "Pricing is split two ways. Prime Central strata trades at HK$13,000–20,000 psf, and Far East Finance Centre was flipped at a 19% gain in six months. Distressed whole buildings outside the core clear at HK$4,000–9,300 psf.",
    "JLL's 2027 forecast: overall Grade A rents +5–10%, Central +10–15%, Kowloon East flat to −5%, capital values +5–10%. Office investment volume in H2 2026 was down about 24% on H1, as the receivership pipeline thinned.",
  ]),
  ("Retail: sales are up, but the investment market is still repricing", [
    "Retail sales rose 8.3% in the first nine months of 2026, with 16 straight months of YoY gains to August, and there were about 40.7m visitor arrivals over the same period. Deloitte forecasts full-year sales of HK$412bn (+8.4%).",
    "Rents have not followed. Cushman & Wakefield Q3 prime street rents: Causeway Bay HK$804, Tsim Sha Tsui HK$850, Mong Kok HK$363 psf/month, flat to slightly down. JLL expects prime mall and high-street rents to fall 0–5% in 2027.",
    "Asset values reset hard. Link REIT sold T.O.P for HK$2.3bn, more than 60% below cost; CK Asset sold a never-let mall at about HK$2,996 psf; Jardine and veteran investors sold 10–40% below valuation. Banks are reluctant to lend on retail, so buyers are mostly cash families (McDonald's shops at about 6% yields) and repositioning players.",
  ]),
  ("Industrial and logistics: values down, data centres are the bright spot", [
    "CBRE: warehouse rents fell 0.7% in Q3, their 11th straight quarterly decline, with a 2026 forecast of −3–5%. Vacancy improved to 11.6% in Q2 from a 15.6% peak at end-2023. Kwai Chung still has the most available space.",
    "Industrial values are about 30% below their 2019 peak, and some assets are down 50%. Nuveen's Cargo Consolidation Complex is in talks at about HK$1.4bn (51% below its 2022 cost), and 1 Hong Ting Road sold 53% below its 2017 price to an owner-occupier at about HK$1,720 psf.",
    "Data centres are the exception: AWS is buying Grand Ming's Fanling iTech Towers for up to HK$2.445bn, and the government sold the Sandy Ridge data centre site. Goodman is converting warehouses to data centres.",
  ]),
  ("Hotels and student housing: the most active and most competitive buying in 2026", [
    "Knight Frank: hotels were the only segment with a clear surge, at HK$11.3bn year to date by Q3. Colliers: education-related assets were a record 42% of Q3 investment. Savills: 15 of the 19 hotels and serviced-apartment buildings bought in the first nine months of 2026 are being converted to student housing.",
    "Most hotel buyers plan to convert to student beds: CapitaLand (ibis, HK$4.2m per key), Centaline (Regal Oriental, HK$3.06m per key), China Resources (Cozi Oasis), JD.com (Silka Seaview) and CMC REIT (Austin Avenue, The Quad at HK$2.58m per bed). Wee Hur is converting an office building (One Bedford Place).",
    "The drivers: the non-local student cap was raised to 50%, and the bed shortfall is estimated at 88,000 (Savills) to 94,000 (Colliers), heading towards about 150,000 by 2030 (JLL). Existing student housing is 98–100% occupied (JLL). The government has also started selling land zoned for student hostels.",
  ]),
  ("Residential sites and en bloc: developers are competing for land again", [
    "Kerry Properties paid HK$4.308bn for Fat Kwong Street (accommodation value HK$20,738 psf, 10 bids), the highest price for a Kowloon site in about 5 years. Tung Chung Lot 54 and Shau Kei Wan also cleared above expectations, a sign that developers are more confident in home prices.",
    "Developers are also buying distressed or long-stalled sites: Kerry bought a Kowloon Tong site from receivers at about 55% below its 2023 valuation, and Henderson won the first compulsory sale under the 2024 lower thresholds.",
    "En bloc residential and serviced-apartment deals are small (HK$200–400m) and mostly by private or Southeast Asian buyers targeting conversion or rental yield: Centurion's Yan Woo Building, Harn Len at 52 Hollywood Road and the Aveny sale in Central.",
  ]),
  ("Receiverships: banks are now forcing exits", [
    "At least nine receiver or mortgagee sales were agreed in 2026, worth about HK$8.6bn in total: NEO (HK$2.7bn), the Shimao Tung Chung hotels (HK$2.7bn), Konnect, One Bedford Place, 299QRC, the Harbourfront Landmark floors, a Kowloon Tong site and an Aoyuan Kwai Chung industrial property. Discounts to purchase price ran from about 40% to 72%, and several left lenders with shortfalls (e.g. about HK$1.8bn on the hotels).",
    "Evergrande's former Wan Chai headquarters (now YF Life Centre) is still unsold four years into receivership. After a change in the CITIC-led lending group, Deloitte replaced Alvarez & Marsal as receivers (Bloomberg, 9 Dec 2026). A fresh sale attempt is likely; at a reported value of about HK$4bn, the price would be well below the HK$7.6bn loan.",
    "Live cases to watch: results of the 86-90 Peak Road tender (closed 2 Dec), 57-59 Kwok Shui Road (closed 18 Aug), the Harbour Place podium administrator sale, the Global Building mortgagee floors, Worfu Mall (RSM) and the Shun Tak Centre shops. Banks are also crystallising losses on developer loans (Parkview, Dec 2026).",
  ]),
  ("Leasing: hedge funds and quant firms are driving the Central recovery", [
    "The biggest leases are trading firms: Jane Street at Central Yards (about 223,000 sq ft plus another floor), Qube at Two IFC (about 140,000 sq ft of former UBS space, signed Dec 2025), Point72 at The Henderson (about 100,000 sq ft), Susquehanna at Cheung Kong Center II (about 52,000 sq ft) and IMC at Two IFC. Savills counts 28 hedge-fund deals covering 149,000 sq ft in 2026.",
    "The biggest leases by area are moves to West Kowloon: HKMA is taking all of IGC Tower 3 (about 530,000 sq ft, 10 years from May 2027), UBS one IGC tower (about 465,000 sq ft), and JPMorgan 250,000 sq ft at Artist Square Towers, with AXA, Ping An and Santander also at IGC. On the Island, FWD's 330,000 sq ft at Taikoo Place was 2025's largest lease. (SCMP; Swire; Mingtiandi; Knight Frank)",
    "Education is the second engine: CUHK took about 110,000 sq ft in Sha Tin, and universities and student-housing operators are buying or leasing buildings across Kowloon.",
    "Savills sees no new Central office completions in 2028–2031, which supports JLL's forecast of 10–15% Central rent growth in 2027. Retail leasing is led by luxury and jewellery flagships on Canton Road (Chow Tai Fook, Rolex). Logistics take-up is mostly relocations (ATL: 166,800 sq ft in Q2).",
  ]),
  ("Pipeline: what is for sale now", [
    "Government: the only residential site on offer (Shek Mun STTL 626, about 960 flats) (per Colliers, the 7th site sold this financial year, taking land premiums to more than HK$10.2bn so far against a lowered target of about HK$18bn) went to CK Asset for just over HK$3.2bn (about HK$6,000 psf AV, 7 bids), in line with estimates: the developer read on 2027 is steady rather than hot. The first dedicated student-hostel site (Siu Lek Yuen, STTL 624, about 600 beds) is now in tender, closing 22 Jan 2027. No commercial land is offered in 2026-27, which supports existing office and retail values over time.",
    "Private and receivership: the largest items are the Evergrande tower (under new receivers), East Town Building (about HK$1.45bn), the Kwai Chung logistics complex (about HK$1.4bn), Wilson House in Central (JLL tender) and the Peak Road sites (about HK$1.6bn). Expect more lender-driven listings in early 2027.",
  ]),
  ("Looking back: 2024 in brief", [
    "2024 was the low point. CBRE put H1 investment at HK$23.1bn, the second-lowest half-year since 2008, with financially stressed assets 73% of it; Colliers expected about HK$30bn for the year. (CBRE; Colliers)",
    "The biggest deals were Nexxus Building (about HK$6.4bn, bought by entities linked to Trend Micro's Steve Chang from the Truong My Lan family) and Cheung Kei Center (HK$2.65bn to HKMU from receivers). 88WL in Sheung Wan sold for HK$700m after its owners paid HK$1.6bn, a marker of how far office prices fell. (Mingtiandi; Savills)",
    "Universities and banks started buying below replacement cost: HKMU, CityU, Chiyu Bank and DBS. Colliers counted only 5 notable hotel deals (HK$1.99bn, down 60%), including HKMU's Urbanwood, the first big hotel-to-student-housing conversion. (Cushman & Wakefield; Colliers; HKMU)",
  ]),
  ("Looking back: 2025 in brief", [
    "CBRE put 2025 commercial investment (deals over HK$77m, excluding land sales) at HK$44.5bn, up 3%, with Q4 at HK$20.3bn, the strongest quarter in three years. Savills counts HK$47.1bn of non-residential deals over HK$50m and JLL HK$31.6bn; the houses use different rules. (CBRE; Savills; JLL)",
    "Offices made up about 62–68% of volume. Two trophy purchases by occupiers led the year: Alibaba and Ant Group's HK$7.2bn for 13 floors of One Causeway Bay, and HKEX's HK$6.3bn for nine floors of One Exchange Square. JD.com took 50% of CCB Tower for about HK$3.5bn. (JLL; Savills; Caixin; Hongkong Land; CBRE)",
    "Mainland buyers spent about HK$17.3bn, 43% of the total (Cushman & Wakefield, via Caixin). Universities began buying offices and hotels: CityU at Festival Walk and Trinity Towers, HKUST in Admiralty, Hang Seng University in Sha Tin. (Caixin; SCMP)",
    "Colliers counted 11 notable hotel deals worth HK$3.95bn (its list may include Hotel Cozi Harbourview, which Cushman & Wakefield dates to Q2 2024). Several, including Hotel Ease Mong Kok, The Henry and The Nate, were bought for student housing conversion. Receivership sales began to clear at 40–70% discounts. (Colliers; Savills; Mingtiandi)",
  ]),
  ("Outlook for 2027", [
    "Expect the divide to persist. Prime Central office (rents +10–15% in JLL's forecast) and student housing should see the most competition and tightening yields. Decentralised offices, retail and older industrial stock should keep clearing at discounts as banks force sales.",
    "Cushman & Wakefield (9 Dec) forecasts 2027 office rents up 5–7% overall and 8–10% in Greater Central, investment volume of about HK$50bn, soft F&B rents, and 60,000–65,000 home sales with prices up to 5% higher if rates hold. JLL also expects prime assets to lead and mass residential prices to stay broadly flat.",
    "Watch for: the NEO completion (8 Jan 2027) and Grand Ming/AWS (Feb 2027); the outcome of the Kwai Chung logistics sale; more developer disposals (NWD has a HK$24.9bn rights issue and about HK$400bn of debt); and continued Southeast Asian buying, which Colliers expects to persist.",
  ]),
]

def fmt_price(p):
    return "" if p is None else (f"{p:,.0f}" if p >= 100 else f"{p:,.2f}")

# ---------------- Excel ----------------
wb = Workbook()
ws = wb.active; ws.title = "Transactions"
cols = [("New?",10),("Year",8),("Sector",14),("Date",18),("Property",42),("District",20),("Interest / asset",34),("Vendor",40),("Buyer",40),
        ("Price (HK$m)",13),("Area (sq ft)",13),("Area basis",28),("HK$ psf",11),("psf basis",22),("Per key / bed",20),
        ("Status",18),("Key details",70),("Sources",34)]
ink = "06222E"; pink = "FF2E7E"
hdr_fill = PatternFill("solid", fgColor=ink)
thin = Side(style="thin", color="C9D9DF")
ws.append([c for c,_ in cols])
for i,(c,w) in enumerate(cols,1):
    cell = ws.cell(row=1, column=i); cell.font = Font(bold=True, color="FFFFFF"); cell.fill = hdr_fill
    cell.alignment = Alignment(wrap_text=True, vertical="center")
    ws.column_dimensions[get_column_letter(i)].width = w
sect_fill = {"Office":"DFF1F7","Retail":"FDE7EF","Industrial":"EDEDED","Hotel":"FFF4DE","Student housing":"E8F5E9",
             "Serviced apartments":"EFE9FA","Residential en bloc":"EFE9FA","Development site":"E3ECF7"}
for d in DEALS:
    ws.append([d["badge"].upper(), d["year"], d["sector"], d["date"], d["property"], d["district"], d["interest"], d["vendor"], d["buyer"],
               d["price"], d["area"], d["area_basis"], d["psf"], d["psf_basis"], d["per_unit"], d["status"], d["notes"], d["source"]])
    r = ws.max_row
    for c in range(1, len(cols)+1):
        cell = ws.cell(row=r, column=c)
        cell.alignment = Alignment(wrap_text=True, vertical="top"); cell.border = Border(bottom=thin)
    ws.cell(row=r, column=3).fill = PatternFill("solid", fgColor=sect_fill[d["sector"]])
    if d["badge"]: ws.cell(row=r, column=1).font = Font(bold=True, color=pink)
    ws.cell(row=r, column=10).number_format = '#,##0.0'
    ws.cell(row=r, column=11).number_format = '#,##0'
    ws.cell(row=r, column=13).number_format = '#,##0'
ws.freeze_panes = "F2"
ws.auto_filter.ref = f"A1:{get_column_letter(len(cols))}{ws.max_row}"
ws.row_dimensions[1].height = 30

# Summary sheet with formulas
sm = wb.create_sheet("Summary by sector")
hdr = ["Sector"]
for y in YEARS: hdr += [f"{y} deals", f"{y} value (HK$m)", f"{y} largest (HK$m)"]
sm.append(hdr)
NC = len(hdr)
for c in range(1,NC+1):
    sm.cell(row=1,column=c).font = Font(bold=True, color="FFFFFF"); sm.cell(row=1,column=c).fill = hdr_fill
n = ws.max_row
Y, S, P = f"Transactions!$B$2:$B${n}", f"Transactions!$C$2:$C${n}", f"Transactions!$J$2:$J${n}"
for s in ORDER:
    r = sm.max_row + 1
    row = [s]
    for y in YEARS:
        row += [f'=COUNTIFS({S},$A{r},{Y},{y})', f'=SUMIFS({P},{S},$A{r},{Y},{y})', f'=_xlfn.MAXIFS({P},{S},$A{r},{Y},{y})']
    sm.append(row)
    for c in range(2,NC+1):
        if (c-2) % 3: sm.cell(row=r,column=c).number_format = '#,##0'
r = sm.max_row + 1
tot = ["Total"]
for k in range(len(YEARS)):
    cl = [get_column_letter(2+3*k+m) for m in range(3)]
    tot += [f"=SUM({cl[0]}2:{cl[0]}{r-1})", f"=SUM({cl[1]}2:{cl[1]}{r-1})", f"=MAX({cl[2]}2:{cl[2]}{r-1})"]
sm.append(tot)
for c in range(1,NC+1):
    sm.cell(row=r,column=c).font = Font(bold=True)
    if c > 1 and (c-2) % 3: sm.cell(row=r,column=c).number_format = '#,##0'
sm.column_dimensions["A"].width = 22
for c in range(2,NC+1): sm.column_dimensions[get_column_letter(c)].width = 16
sm.append([]); sm.append(["Note: totals only count deals with a disclosed price, and include agreed and in-negotiation deals. Mixed deals are filed under their main use."])

# Commentary sheet
cm = wb.create_sheet("Market commentary")
cm.column_dimensions["A"].width = 130
cm.append(["Hong Kong commercial property: 2026 market commentary and 2027 outlook (as at 16 Dec 2026)"]); cm["A1"].font = Font(bold=True, size=14, color=ink)
cm.append([HEADLINE]); cm["A2"].alignment = Alignment(wrap_text=True); cm["A2"].font = Font(italic=True)
cm.append([])
cm.append(["Key figures: " + " | ".join(f"{v} {l} ({s})" for v,l,s in KPIS)]); cm.cell(row=cm.max_row,column=1).alignment=Alignment(wrap_text=True)
for title, pts in COMMENTARY:
    cm.append([]); cm.append([title]); cm.cell(row=cm.max_row, column=1).font = Font(bold=True, size=12, color=pink)
    for p in pts:
        cm.append(["• " + p]); cm.cell(row=cm.max_row, column=1).alignment = Alignment(wrap_text=True, vertical="top")

def table_sheet(name, rows, headers, widths):
    sh = wb.create_sheet(name)
    headers = [("New?","badge")] + headers; widths = [("",10)] + widths
    sh.append([h for h,_ in headers])
    for i,(h,w) in enumerate(widths,1):
        c = sh.cell(row=1,column=i); c.font = Font(bold=True,color="FFFFFF"); c.fill = hdr_fill; c.alignment = Alignment(wrap_text=True)
        sh.column_dimensions[get_column_letter(i)].width = w
    for r in rows:
        sh.append([r[k].upper() if k == "badge" else r[k] for _,k in headers])
        if r["badge"]: sh.cell(row=sh.max_row, column=1).font = Font(bold=True, color=pink)
        for c in range(1,len(headers)+1):
            sh.cell(row=sh.max_row,column=c).alignment = Alignment(wrap_text=True,vertical="top")
            sh.cell(row=sh.max_row,column=c).border = Border(bottom=thin)
    sh.freeze_panes = "D2"; sh.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{sh.max_row}"
    return sh
RH = [("Stage","stage"),("Property","property"),("District","district"),("Type","type"),("Borrower / owner","borrower"),("Lender","lender"),("Receivers","receivers"),("Price / status","price"),("Latest update","update"),("Sources","source")]
table_sheet("Receiverships & distress", RECEIVERSHIP, RH, [("",22),("",40),("",14),("",20),("",30),("",34),("",34),("",18),("",80),("",30)])
LH = [("Year","year"),("Sector","sector"),("Date","date"),("Tenant","tenant"),("Property","property"),("District","district"),("Area","area"),("Notes","notes"),("Sources","source")]
FH = [("Group","group"),("Asset","item"),("Type","kind"),("Size","size"),("Guide / asking","guide"),("Timing / status","timing"),("Notes","notes"),("Sources","source")]
table_sheet("For sale & upcoming", FOR_SALE, FH, [("",20),("",46),("",30),("",28),("",26),("",34),("",44),("",28)])
LEASING.sort(key=lambda r: (-r["year"], -r["sqft"]))
table_sheet("Key leasing deals", LEASING, LH, [("",12),("",8),("",22),("",34),("",40),("",14),("",24),("",60),("",30)])
wb.move_sheet("Market commentary", offset=-(len(wb.sheetnames)-2))

notes = wb.create_sheet("Notes & method")
notes.column_dimensions["A"].width = 130
for line in [
  "Scope: Hong Kong office, retail and industrial deals from 2024 to 2027, plus hotels, student housing, serviced apartments, en bloc residential and development sites. Compiled 16 Dec 2026; updated daily (last 2 Jan 2027).",
  "Sources: press and agency research (SCMP, Mingtiandi, The Standard, EdgeProp, HKEX/SGX filings, Lands Department, Centaline, JLL, CBRE, Colliers, Cushman & Wakefield, Knight Frank, Savills, HVS), found via web search. Paywalled and research PDFs could not be opened directly, so the figures are as reported in search results.",
  "psf basis: 'reported' = figure quoted by press or agents; 'derived' = price divided by reported area, calculated here. Area bases differ (GFA, saleable, lettable), so compare psf with care.",
  "Status: several deals are agreed but not completed (e.g. NEO, Grand Ming/AWS); the Kwai Chung Cargo Consolidation Complex deal is still under negotiation.",
  "This is not a complete record of every registered transaction. Small strata deals are only included as examples. Check key deals against the Land Registry or the filings before relying on them.",
  "Excluded: the One Exchange Square (2025) and Island One Centre (2025) deals, and Singapore deals such as Paragon and Asia Square Tower 2 that some Hong Kong reports mention.",
]:
    notes.append([line]); notes.cell(row=notes.max_row,column=1).alignment = Alignment(wrap_text=True)

wb.save("/home/user/hk-2026-deals/HK_2026_Commercial_Transactions.xlsx")

# ---------------- HTML ----------------
data_js = json.dumps([{k: d[k] for k in ["sector","date","property","district","interest","vendor","buyer","price","area","area_basis","psf","psf_basis","per_unit","status","notes","source","badge","year"]} for d in DEALS])
sector_tot = {}
for d in [x for x in DEALS if x["year"] == 2026]:
    sector_tot.setdefault(d["sector"], [0, 0]); sector_tot[d["sector"]][0] += 1; sector_tot[d["sector"]][1] += d["price"] or 0
mx = max(v[1] for v in sector_tot.values())
bars = "".join(f'<div class="bar"><span class="bl">{html.escape(s)} <small>{sector_tot[s][0]} deals</small></span><span class="bt"><i style="width:{sector_tot[s][1]/mx*100:.1f}%"></i></span><b>HK${sector_tot[s][1]/1000:,.1f}bn</b></div>' for s in ORDER if s in sector_tot)
d25 = [d for d in DEALS if d["year"] == 2025]
d27 = [d for d in DEALS if d["year"] == 2027]
ytd = (f'<p style="margin:14px 0 0"><b>2027 so far:</b> {len(d27)} deal{"s" if len(d27) != 1 else ""}, HK${sum(d["price"] or 0 for d in d27)/1000:,.2f}bn disclosed. Pick 2027 in the year filter below to see them.</p>'
       if d27 else '<p style="margin:14px 0 0"><b>2027 so far:</b> no deals recorded yet. New 2027 deals will appear at the top of the table.</p>')
d24 = [d for d in DEALS if d["year"] == 2024]
ytd += (f'<p style="margin:8px 0 0"><b>2025:</b> {len(d25)} deals, HK${sum(d["price"] or 0 for d in d25)/1000:,.1f}bn disclosed. Pick 2025 in the year filter below to see them.</p>' if d25 else '')
ytd += (f'<p style="margin:8px 0 0"><b>2024:</b> {len(d24)} deals, HK${sum(d["price"] or 0 for d in d24)/1000:,.1f}bn disclosed.</p>' if d24 else '')
kpis = "".join(f'<div class="k"><b>{html.escape(v)}</b><span>{html.escape(l)}</span><small>{html.escape(s)}</small></div>' for v,l,s in KPIS)
comm = "".join(f'<section class="c"><h3>{html.escape(t)}</h3><ul>' + "".join(f"<li>{html.escape(p)}</li>" for p in pts) + "</ul></section>" for t,pts in COMMENTARY)
def _topbars(y):
    top = sorted([d for d in DEALS if d["price"] and d["year"] == y], key=lambda d: -d["price"])[:10]
    if not top:
        return f'<p style="margin:10px 0">No {y} deals recorded yet. They will appear here as they are signed.</p>'
    tmax = top[0]["price"]
    return "".join(f'<div class="bar"><span class="bl">{badge(d)}{html.escape(d["property"].split(",")[0])} <small>{html.escape(d["sector"])} · {html.escape(d["buyer"].split("(")[0].strip())}</small></span><span class="bt"><i style="width:{d["price"]/tmax*100:.1f}%"></i></span><b>HK${d["price"]/1000:,.2f}bn</b></div>' for d in top)
TOPDEF = 2026 if not any(d["year"] == 2027 and d["price"] for d in DEALS) else 2027
tabs = "".join(f'<button role="tab" id="tt{y}" aria-controls="tp{y}" aria-selected="{str(y == TOPDEF).lower()}" tabindex="{0 if y == TOPDEF else -1}">{y}</button>' for y in YEARS)
panels = "".join(f'<div role="tabpanel" id="tp{y}" aria-labelledby="tt{y}"{"" if y == TOPDEF else " hidden"}>{_topbars(y)}</div>' for y in YEARS)
topbars = f'<div class="toptabs" role="tablist" aria-label="Year">{tabs}</div>{panels}'

def esc(x): return html.escape(str(x))
rec_rows = "".join(f'<tr><td>{esc(r["stage"])}</td><td>{badge(r)}<b>{esc(r["property"])}</b><br><small>{esc(r["district"])} · {esc(r["type"])}</small></td><td>{esc(r["borrower"])}<br><small>Lender: {esc(r["lender"])}</small></td><td>{esc(r["receivers"])}</td><td><b>{esc(r["price"])}</b></td><td>{esc(r["update"])}<br><small>{esc(r["source"])}</small></td></tr>' for r in RECEIVERSHIP)
sale_rows = "".join(f'<tr><td>{esc(r["group"])}</td><td>{badge(r)}<b>{esc(r["item"])}</b><br><small>{esc(r["kind"])}</small></td><td>{esc(r["size"])}</td><td><b>{esc(r["guide"])}</b></td><td>{esc(r["timing"])}</td><td>{esc(r["notes"])}<br><small>{esc(r["source"])}</small></td></tr>' for r in FOR_SALE)
lease_rows = "".join(f'<tr data-y="{r["year"]}" data-s="{esc(r["sector"])}" data-b="{1 if r["badge"] else 0}"><td>{r["year"]}</td><td>{esc(r["sector"])}</td><td>{esc(r["date"])}</td><td>{badge(r)}<b>{esc(r["tenant"])}</b></td><td>{esc(r["property"])}<br><small>{esc(r["district"])}</small></td><td>{esc(r["area"])}</td><td>{esc(r["notes"])}<br><small>{esc(r["source"])}</small></td></tr>' for r in LEASING)
page = open('/home/user/hk-2026-deals/template.html').read()
page = (page.replace("__DATA__", data_js).replace("__BARS__", bars + ytd).replace("__YEAROPTS__", "".join(f"<option>{y}</option>" for y in YEARS)).replace("__KPIS__", kpis)
            .replace("__COMM__", comm).replace("__HEADLINE__", html.escape(HEADLINE)).replace("__TOP__", topbars)
            .replace("__N__", str(len(DEALS))).replace("__NNEW__", str(N_NEW)).replace("__REC__", rec_rows).replace("__LEASE__", lease_rows).replace("__LEASEYEARS__", "".join(f"<option>{y}</option>" for y in sorted({r["year"] for r in LEASING}, reverse=True))).replace("__LEASESECS__", "".join(f"<option>{s}</option>" for s in sorted({r["sector"] for r in LEASING}))).replace("__SALE__", sale_rows))
open('/home/user/hk-2026-deals/index.html','w').write(page)
print("ok", len(DEALS))
