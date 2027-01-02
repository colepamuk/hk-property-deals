# Hong Kong 2026 commercial property transactions (office, retail, industrial)
# Compiled from press reports and agency research found via web search, as at 16 Dec 2026.
# psf_basis: "reported" = psf figure as reported; "derived" = price / area calculated by us.

DEALS = [
  # ---------------- OFFICE ----------------
  dict(sector="Office", date="Dec 2026", property="NEO, 123 Hoi Bun Road", district="Kwun Tong (Kowloon East)",
       interest="Whole building (Grade A office tower)",
       vendor="PwC as receivers (owner LVGEM China Real Estate; lender Bank of China)",
       buyer="Kingboard Holdings (reported; one source names a different buyer)",
       price=2700, area=612000, area_basis="GFA, derived from reported psf", psf=4410, psf_basis="reported",
       notes="Won after China Resources' exclusive talks lapsed. About 70% below 2017 purchase cost; bank debt above HK$5bn. Tender run by Savills and Colliers. Completion slated for 8 Jan 2027.",
       status="Agreed", source="SCMP; Longbridge; Colliers (tender notice)"),
  dict(sector="Office", date="Apr 2026", property="The Center, 99 Queen's Road Central (6 floors)", district="Central",
       interest="Six office floors (strata)",
       vendor="Entities linked to Hui Wing Mau (Shimao Group founder)",
       buyer="DBS Bank (Hong Kong)",
       price=2619, area=151934, area_basis="GFA", psf=17238, psf_basis="reported",
       notes="Biggest corporate office purchase of 2026. DBS held mortgages over the floors (HK$2.78bn loan, 2024). About 48% below the vendor's cost; The Center traded at about HK$33,000 psf in 2018. DBS now owns 14 floors.",
       status="Agreed / registered", source="SCMP; Mingtiandi; The Standard; IndexBox"),
  dict(sector="Office", date="Dec 2025 (agreed) / 2026 (completion)", year=2025, property="Festival Walk Tower, 80 Tat Chee Avenue", district="Kowloon Tong",
       interest="Whole office tower (4 storeys above the mall)",
       vendor="Mapletree Pan Asia Commercial Trust (MPACT)",
       buyer="CityU Ltd, a City University of Hong Kong subsidiary (reported)",
       price=1960, area=213982, area_basis="Lettable area", psf=9160, psf_basis="reported",
       notes="Price in line with the 30 Nov 2025 valuation. Part of a run of education buyers taking office space. MPACT keeps the retail mall. Agreed in Dec 2025; included because completion falls in 2026.",
       status="Agreed late 2025", source="Mingtiandi; EdgeProp; IPE Real Assets"),
  dict(sector="Office", date="Mar 2026", property="Viva Place, 36 Heung Yip Road (10 floors + G/F shop)", district="Wong Chuk Hang",
       interest="10 office floors + G/F retail unit, 20 car parks, naming and signage rights",
       vendor="Reward Investment Ltd",
       buyer="Dah Sing Bank (Dah Sing Financial)",
       price=838.7, area=117672, area_basis="Area of the floors + shop (reported)", psf=None, psf_basis="derived",
       notes="Owner-occupier purchase for back-office use. Price includes car parks and naming rights, so the psf figure overstates the floor value. Floors 6 and 18 are let until 2030 and 2031.",
       status="Agreed", source="HKEX filing via TipRanks; JSM; Mingtiandi"),
  dict(sector="Office", date="Jun 2026 (agreed) / Oct 2026 (completed)", property="Konnect, 303 Jaffe Road", district="Wan Chai",
       interest="Whole commercial building (25 storeys) + 12 car parks",
       vendor="Receivers for China CITIC Bank International (asset seized from Kailong Group)",
       buyer="Yonggang Science & Technology Innovation Centre (Ning Shing Holdings, a Ningbo state-owned group)",
       price=800, area=86214, area_basis="Commercial floor area", psf=9279, psf_basis="reported (excl. parking)",
       notes="More than 40% below Kailong's 2017 price and less than half the HK$1.85bn asking price of 2022. Agent: Savills. A state-linked buyer picking up a distressed asset.",
       status="Completed", source="Mingtiandi; SCMP; IndexBox"),
  dict(sector="Office", date="Jun 2026", property="One Bedford Place, Tai Kok Tsui", district="Tai Kok Tsui",
       interest="Whole building (26-storey Grade A office)",
       vendor="Receivers for Bank of East Asia",
       buyer="Wee Hur Holdings (Singapore)",
       price=748.5, area=184041, area_basis="GFA (Squarefoot; Mingtiandi gives about 144,000)", psf=None, psf_basis="derived",
       notes="Reported prices range from HK$720m to HK$750m. To be converted to a 500-bed student hostel opening in 1H 2028. Office-to-student-housing conversion play.",
       status="Completed", source="EdgeProp; Mingtiandi; Squarefoot"),
  dict(sector="Office", date="Apr 2026", property="299QRC, 287-299 Queen's Road Central", district="Sheung Wan",
       interest="Whole building (25-storey office)",
       vendor="Receivers appointed by ICBC (Macau) (owner Tenacity International)",
       buyer="Company controlled by Fang Shin and Alex Fang",
       price=611.4, area=94416, area_basis="GFA (2018 record; listing sites show about 104,000)", psf=6476, psf_basis="derived",
       notes="About 71% below the HK$2.1bn paid in 2018. At 104,000 sq ft the price works out to about HK$5,879 psf. Registered 8 Apr 2026.",
       status="Completed", source="Mingtiandi; SCMP; Squarefoot / 28Hse"),
  dict(sector="Office", date="Jan 2026", property="Admiralty Centre Tower 1 (large unit)", district="Admiralty",
       interest="Office unit, 21,318 sq ft",
       vendor="Not disclosed",
       buyer="Luck Ring (owned by Wah Mei Co, BVI)",
       price=292.17, area=21318, area_basis="Area per agents", psf=13705, psf_basis="reported",
       notes="Early-2026 sign of a tentative recovery in Grade A strata sales.",
       status="Completed", source="SCMP"),
  dict(sector="Office", date="Jun 2026 (agreed) / Oct 2026 (completed)", property="The Center, 58/F (6 units)", district="Central",
       interest="Six office units on one floor",
       vendor="Yuzhou Group",
       buyer="Golden Sunny Ltd / Xin Yao Co (linked to Xu Yanling)",
       price=268.8, area=13442, area_basis="Area per Mingtiandi", psf=None, psf_basis="derived",
       notes="Forced sale by a distressed mainland developer to repay debt; loss of about HK$83m against book value. A partial leaseback to Yuzhou was under discussion. Completed 2 Oct 2026.",
       status="Completed", source="HKEX filings; Mingtiandi; Futu"),
  dict(sector="Office", date="Jul 2026", property="Far East Finance Centre, 37/F unit", district="Admiralty",
       interest="Office unit",
       vendor="Investor (bought about 6 months earlier)",
       buyer="Not confirmed (reports differ: a local family or a mainland consortium)",
       price=108, area=5400, area_basis="Area per agents", psf=20000, psf_basis="reported (about)",
       notes="A rare short-term flip at about a 19% gain, read as a sign that prime pricing has bottomed.",
       status="Completed", source="SCMP; IndexBox"),
  dict(sector="Office", date="2026", property="OTB Building, Wan Chai (office)", district="Wan Chai",
       interest="Office space (end-user)",
       vendor="Not disclosed",
       buyer="Estate Agents Authority",
       price=70, area=None, area_basis="", psf=9533, psf_basis="reported",
       notes="Compares with HK$11,839 psf in 2019. Statutory body buying as an end-user.",
       status="Completed", source="Press reports via search"),
  dict(sector="Office", date="Jul 2026", property="Admiralty Centre Tower 1, 13/F unit", district="Admiralty",
       interest="Office unit", vendor="Not disclosed", buyer="Not disclosed",
       price=66.9, area=5080, area_basis="Area (Centaline land search)", psf=13169, psf_basis="derived",
       notes="Strata comparable; registered 20 Jul 2026.", status="Registered", source="Centaline OIR"),
  dict(sector="Office", date="Jun 2026", property="Admiralty Centre Tower 1, 9/F unit", district="Admiralty",
       interest="Office unit", vendor="Not disclosed", buyer="Not disclosed",
       price=62.6, area=6228, area_basis="Area (Centaline land search)", psf=10051, psf_basis="derived",
       notes="Strata comparable; registered 24 Jun 2026.", status="Registered", source="Centaline OIR"),
  dict(sector="Office", date="Dec 2026", property="Kowloon Bay office building (3 units)", district="Kowloon Bay",
       interest="Three vacant Grade A office units", vendor="Descendant of the founder of Liu Chong Hing Bank (bought in 2021)", buyer="Laservall (tech manufacturer, owner-occupier)",
       price=35.56, area=None, area_basis="", psf=5048, psf_basis="reported",
       notes="43% below the seller's 2021 cost per sq ft. Part of a trend of occupiers switching from renting to buying.", status="Completed", source="IndexBox; JournalArta"),
  dict(sector="Office", date="Jan 2026", property="Hong Kong Diamond Exchange Building, 15/F", district="Central",
       interest="Whole floor", vendor="Not disclosed", buyer="Not disclosed",
       price=26.8, area=2869, area_basis="Area per Centaline", psf=9341, psf_basis="reported",
       notes="Small Central whole-floor comparable.", status="Completed", source="Centaline Office Sketch, Feb 2026"),

  # ---------------- RETAIL ----------------
  dict(sector="Retail", date="Oct 2026", property="T.O.P (This is Our Place), 700 Nathan Road", district="Mong Kok",
       interest="Whole retail and office property",
       vendor="Link REIT", buyer="Han Bliss Global Ltd",
       price=2300, area=None, area_basis="", psf=None, psf_basis="",
       notes="More than 60% below Link's HK$5.91bn purchase price; Link expects a loss of about HK$372m against book. Link gets 20% of any resale gain above HK$2.3bn within 5 years and stays on as property manager. Agreement dated 30 Oct 2026.",
       status="Agreed", source="HKEX filing; WRE News; BigGo"),
  dict(sector="Retail", date="Oct–Nov 2026", property="Harbourfront Landmark podium (3/F, 5/F, 6/F), Hung Hom", district="Hung Hom",
       interest="Three commercial podium floors",
       vendor="Receivers for Bank of Communications (HK) (Schroders / Pamfleet fund asset)",
       buyer="Local company controlled by mainland investor Lai Mun Zhong",
       price=323, area=77021, area_basis="Combined area (reported)", psf=None, psf_basis="derived",
       notes="About 72% below the HK$1.16bn purchase price; about 51% haircut on the debt. A 2024 JLL auction at about a HK$1bn valuation was called off.",
       status="Agreed", source="Mingtiandi; Homedash; The Standard"),
  dict(sector="Retail", date="2026 (H2)", property="67-71 Argyle Street (old commercial building)", district="Mong Kok",
       interest="Whole building",
       vendor="Lai Wing-to (veteran investor)", buyer="Entity linked to Hip Shing Hong Holdings",
       price=340, area=None, area_basis="", psf=None, psf_basis="",
       notes="43% below the HK$600m asking price and HK$90m (21%) below Lai's assembly cost of HK$430m. One report gives HK$350m.",
       status="Completed", source="Mingtiandi; Homedash"),
  dict(sector="Retail", date="H2 2026", property="Cheung Lee Commercial Building + Wing Lee Building podium, Kimberley Road", district="Tsim Sha Tsui",
       interest="Whole commercial building + retail podium",
       vendor="Long-term investor (Ng family, held for 40+ years)", buyer="Not disclosed",
       price=202.8, area=21871, area_basis="Area (reported)", psf=9273, psf_basis="reported",
       notes="About 40% below valuation; the seller accepted a lower psf because the bundle was hard to sell to one buyer. Agent: CBRE.",
       status="Completed", source="EdgeProp; SCMP; CBRE"),
  dict(sector="Retail", date="H2 2026", property="Shops 6-10, Wing Lee Building, Kimberley Road", district="Tsim Sha Tsui",
       interest="Ground-floor shops", vendor="Same vendor as the deal above", buyer="Not disclosed",
       price=54, area=2731, area_basis="Area (reported)", psf=19773, psf_basis="reported",
       notes="Ground-floor frontage priced at about twice the upper-floor bundle psf.", status="Completed", source="EdgeProp"),
  dict(sector="Retail", date="Oct 2026", property="Seaside Sonata mall + car parks, Hai Tan Street", district="Sham Shui Po",
       interest="Whole mall (never leased) + parking",
       vendor="CK Asset Holdings", buyer="Assets Master Ltd",
       price=179.77, area=None, area_basis="", psf=2996, psf_basis="reported (retail portion)",
       notes="Analysts called the price 'exceptionally cheap'. The mall was completed about 5 years ago and never let. Buyer expected to hold long term.",
       status="Completed", source="SCMP; Futu; IndexBox"),
  dict(sector="Retail", date="2026", property="10-22 Market Street (McDonald's)", district="Tsuen Wan",
       interest="Shop property", vendor="McDonald's", buyer="Keen Charm Holdings",
       price=120, area=None, area_basis="", psf=None, psf_basis="",
       notes="Part of McDonald's disposal programme. SCMP describes 'old money' returning to retail.",
       status="Completed", source="SCMP; Investing.com"),
  dict(sector="Retail", date="Dec 2025 signed / Jan 2026 reported", year=2025, property="McDonald's Building, 46-54 Yee Wo Street (1/F-2/F + 3 podium units)", district="Causeway Bay",
       interest="Shop floors", vendor="McDonald's", buyer="Evergreen Capital Partners",
       price=118.7, area=10270, area_basis="Area (reported)", psf=11558, psf_basis="reported",
       notes="Leased back at about HK$597k a month, a yield of about 6%. Evergreen's third McDonald's purchase (about HK$300m in total).",
       status="Completed", source="The Standard; The Star"),
  dict(sector="Retail", date="Jun 2026", property="Shop 1, Park Vale, King's Road", district="Quarry Bay",
       interest="Shop", vendor="McDonald's", buyer="Uni Investment Development",
       price=110.08, area=None, area_basis="", psf=14000, psf_basis="reported (about)",
       notes="Sold outside McDonald's original 8-shop disposal plan.", status="Completed", source="Caproasia; Dimsum Daily"),
  dict(sector="Retail", date="Feb–Mar 2026", property="Mount Sterling Mall shop", district="Mei Foo (Lai Chi Kok)",
       interest="Shop near MTR exit", vendor="McDonald's", buyer="Huge Power (China) Ltd (Kwok family)",
       price=93.5, area=6915, area_basis="Area (reported)", psf=13500, psf_basis="reported (about)",
       notes="Cash-rich local family buying an income-producing shop.", status="Completed", source="SCMP; Caproasia"),
  dict(sector="Retail", date="H2 2026", property="Street shop", district="Causeway Bay",
       interest="Street shop held 50+ years", vendor="Jardine Matheson", buyer="Not disclosed",
       price=80, area=None, area_basis="", psf=6822, psf_basis="reported",
       notes="About 11% below the HK$90m valuation used when it was marketed in April.", status="Completed", source="SCMP"),
  dict(sector="Retail", date="H2 2026", property="Ground-floor shop, Arbuthnot Road", district="Central",
       interest="G/F shop held 55 years", vendor="Hip Shing Hong", buyer="Heir of the Triumph underwear family (Swiss)",
       price=None, area=None, area_basis="", psf=None, psf_basis="",
       notes="Described as a 'rare' purchase by a foreign private buyer. Price not found.", status="Completed", source="SCMP"),

  # ---------------- INDUSTRIAL / LOGISTICS / DATA CENTRE ----------------
  dict(sector="Industrial", date="Sep 2026 (agreed)", property="iTech Tower 3.1 & 3.2 (data centres)", district="Fanling",
       interest="Two data centre buildings",
       vendor="Grand Ming Group", buyer="Amazon Data Services Hong Kong (AWS; already the tenant)",
       price=2445, area=186000, area_basis="GFA (about)", psf=None, psf_basis="derived (at maximum price)",
       notes="Minimum HK$2.18bn, up to HK$2.445bn with earn-outs (about HK$11,720–13,145 psf). Grand Ming books a disposal loss of about HK$1.09bn. Shareholder vote on 16 Dec 2026; completion targeted for 26 Feb 2027. Earlier talks with Actis and Bain fell through.",
       status="Agreed, pending approval", source="HKEX filing via TipRanks; Mingtiandi; DCD"),
  dict(sector="Industrial", date="Dec 2026 (in negotiation)", property="Cargo Consolidation Complex, 43 Container Port Road", district="Kwai Chung",
       interest="Whole logistics building",
       vendor="Asia-Pacific Cities Fund (Nuveen-managed)", buyer="Not disclosed",
       price=1400, area=293000, area_basis="Area (reported)", psf=None, psf_basis="derived",
       notes="Price agreed but deal NOT yet signed; due diligence under way. 51.4% (HK$1.48bn) below the HK$2.88bn paid in 2022.",
       status="Under negotiation", source="Guandian via PiQ / Wisevoter"),
  dict(sector="Industrial", date="Jun 2026", property="1 Hong Ting Road", district="Sai Kung",
       interest="Whole 4-storey industrial / warehouse building",
       vendor="Well Harbour HK Ltd (family of the late 'Shop King' Tang Shing-bor); one report says bank-controlled",
       buyer="Able Engineering Holdings (owner-occupier)",
       price=173, area=100577, area_basis="Total floor area (9,344 m²)", psf=1720, psf_basis="reported (about)",
       notes="About 53% below the HK$368m paid in 2017. Abandoned nursing-home conversion plan. Sister buildings at Nos. 2 and 9 are back on the market at about 40% of their original prices.",
       status="Completed", source="Mingtiandi; HongKongBuzz; HKEX"),
  dict(sector="Industrial", date="Feb 2026", property="Fook Cheong Building (KT), 7/F & 8/F units", district="Kwun Tong",
       interest="Industrial floors (strata)", vendor="Not disclosed", buyer="Not disclosed",
       price=31.86, area=7714, area_basis="Area (Centaline)", psf=4130, psf_basis="reported",
       notes="Kowloon East industrial strata comparable; registered 13 Feb 2026.", status="Registered", source="Centaline OIR"),
]

EXTRA = [
  # ---------------- HOTEL ----------------
  dict(sector="Hotel", date="Oct 2026", property="Sheraton Hong Kong Tung Chung + Four Points by Sheraton Tung Chung", district="Tung Chung",
       interest="Two hotels (1,219 keys)",
       vendor="AlixPartners as receivers for Shimao Group", buyer="Oceanfront Hong Kong Ltd (vehicles of ParkCity Group, Malaysia)",
       price=2700, area=610000, area_basis="Derived from reported HK$4,426 psf", psf=4426, psf_basis="reported",
       per_unit="HK$2.21m per key", notes="58% below the HK$6.5bn Shimao sought in 2023 and about 40% below the debt. Largest hotel deal of 2026. Completed 30 Nov 2026 per Shimao announcement; net proceeds went to the lenders.",
       status="Completed", source="Mingtiandi; SCMP; The Standard; AlixPartners; Shimao HKEX announcement"),
  dict(sector="Hotel", date="Sep 2026", property="ibis Hong Kong Central & Sheung Wan", district="Sheung Wan",
       interest="Whole hotel (550 keys)", vendor="Butterfly Hospitality (HK) Ltd", buyer="CapitaLand Investment",
       price=2300, area=None, area_basis="", psf=10600, psf_basis="reported (market sources)",
       per_unit="HK$4.2m per key", notes="Hotel closed 6 Dec 2026 for conversion to student housing. CapitaLand's biggest HK purchase in about 12 years.",
       status="Completed / reported", source="HVS; IREI; Dimsum Daily; 36Kr"),
  dict(sector="Hotel", date="Mar 2026 (completed Apr)", property="Regal Oriental Hotel, Kowloon City", district="Kowloon City",
       interest="Whole hotel (494 rooms), sold via share sale", vendor="Regal REIT", buyer="Subsidiary of Centaline (Blue Sky Properties)",
       price=1518, area=None, area_basis="", psf=None, psf_basis="",
       per_unit="HK$3.06m per key", notes="About 7.8% below the HK$1.65bn appraisal. To be converted into student accommodation.",
       status="Completed", source="Regal REIT / Paliburg HKEX filings; SCMP; CoStar"),
  dict(sector="Hotel", date="Feb–Mar 2026", property="Hotel Cozi Oasis, Kwai Chung", district="Kwai Chung",
       interest="Whole 4-star hotel", vendor="Stan Group (family office of the late Tang Shing-bor)", buyer="CR Longdation (China Resources)",
       price=953, area=None, area_basis="", psf=None, psf_basis="",
       per_unit="over HK$1.6m per key", notes="To be converted into student housing with about 900 beds. Agent: CBRE.",
       status="Completed", source="SCMP; Mingtiandi; The Standard"),
  dict(sector="Hotel", date="Jul 2026", property="Silka Seaview Hotel, Yau Ma Tei", district="Yau Ma Tei",
       interest="Whole hotel (268 rooms), mostly already student housing", vendor="Far East Consortium International", buyer="JD.com unit",
       price=750, area=None, area_basis="", psf=None, psf_basis="",
       per_unit="about HK$2.8m per room (derived)", notes="FEC books a HK$423m gain and uses HK$630m to repay a bank loan. Seller manages the property under a 3-year leaseback. All rooms to be student beds by 2H 2026.",
       status="Agreed", source="Caixin; Mingtiandi; The Standard; DealStreetAsia"),
  dict(sector="Hotel", date="Mar 2026", property="Southside by Ovolo, Wong Chuk Hang", district="Wong Chuk Hang",
       interest="Whole hotel", vendor="Not disclosed (Ovolo-operated)", buyer="Southeast Asian consortium (first HK investment)",
       price=500, area=None, area_basis="", psf=None, psf_basis="",
       per_unit="HK$3.09m per key", notes="Possible future conversion to student accommodation.",
       status="Reported", source="HVS weekly bulletin, 27 Mar 2026"),
  dict(sector="Hotel", date="Dec 2025 (agreed) / Jan 2026 (completed)", year=2025, property="Austin Avenue Hotel, Tsim Sha Tsui", district="Tsim Sha Tsui",
       interest="Whole hotel (29 rooms)", vendor="Not disclosed", buyer="China Merchants Commercial REIT",
       price=205.95, area=None, area_basis="", psf=None, psf_basis="",
       per_unit="about HK$7.1m per room (derived)", notes="3.3% below the HK$213m Knight Frank valuation. To become an 85-bed student hostel next to PolyU.",
       status="Completed", source="CMC REIT HKEX filing; Mingtiandi"),
  # ---------------- STUDENT HOUSING ----------------
  dict(sector="Student housing", date="Aug 2026", property="The Quad, Hung Hom", district="Hung Hom",
       interest="Operating student hostel (184 rooms / 205 beds)", vendor="Easyknit International Holdings",
       buyer="China Merchants Commercial REIT + fund backed by BentallGreenOak and Welkin Links",
       price=528.5, area=None, area_basis="", psf=12621, psf_basis="reported",
       per_unit="HK$2.58m per bed", notes="About 40% below the original owner's total cost. Valuations: Vincorn HK$524m, JLL HK$569.4m.",
       status="Agreed", source="Mingtiandi; HVS; HKEX"),
  # ---------------- SERVICED APARTMENTS ----------------
  dict(sector="Serviced apartments", date="Jan 2026", property="Aveny (ex-The Mood Hotel), Central", district="Central",
       interest="Whole block (11 serviced apartments)", vendor="AEW", buyer="Local individual investor",
       price=240, area=8916, area_basis="Building area (reported)", psf=None, psf_basis="derived",
       per_unit="about HK$21.8m per unit (derived)", notes="Price reported as about HK$240m; the agent (Colliers) said it was below the HK$250m figure in some media. AEW bought the property in 2015.",
       status="Completed", source="Moveandstay; press reports"),
  # ---------------- EN BLOC RESIDENTIAL ----------------
  dict(sector="Residential en bloc", date="Aug–Sep 2026", property="Yan Woo Building, Java Road / Tong Shui Road", district="North Point",
       interest="Whole 26-storey block (42 flats + 9 shops)", vendor="Chase Harvest Development (local family)", buyer="Centurion Corp (Singapore), 50:50 JV with Centurion Properties",
       price=364, area=None, area_basis="", psf=10617, psf_basis="reported (on GFA)",
       per_unit="", notes="To be converted to student housing or serviced residences at a yield of about 5.5%. Seller had been trying to sell for 10+ years.",
       status="Agreed", source="SGX filing; Mingtiandi; EdgeProp"),
  dict(sector="Residential en bloc", date="Q2 2026", property="Shouson Peak (en bloc)", district="Shouson Hill",
       interest="Luxury residential, en bloc", vendor="Not disclosed", buyer="Not disclosed",
       price=290, area=None, area_basis="", psf=None, psf_basis="",
       per_unit="", notes="Cited by Knight Frank as a sign of returning ultra-high-net-worth demand. Price is approximate.",
       status="Reported", source="Knight Frank via Real Estate Asia"),
  # ---------------- DEVELOPMENT / REDEVELOPMENT SITES ----------------
  dict(sector="Development site", date="Oct 2026", property="Fat Kwong Street site (KIL 11301), Ho Man Tin", district="Ho Man Tin",
       interest="Government residential land tender (50-year lease)", vendor="HKSAR Government (Lands Department)", buyer="Kerry Properties (Han Hon Investment)",
       price=4308, area=207745, area_basis="Max GFA (site area 55,650 sq ft)", psf=20738, psf_basis="reported (accommodation value)",
       per_unit="", notes="10 bids received. Highest price for a Kowloon residential site in nearly 5 years, 54–76% above pre-tender estimates. Plan: two 25-storey towers.",
       status="Awarded", source="Lands Dept; SCMP; Mingtiandi; 36Kr"),
  dict(sector="Development site", date="May 2026", property="Tung Chung Town Lot 54 (Area 106A)", district="Tung Chung",
       interest="Government residential land tender", vendor="HKSAR Government", buyer="Able Best Ltd (Able Engineering)",
       price=1627, area=None, area_basis="", psf=3050, psf_basis="reported (about, accommodation value)",
       per_unit="", notes="Six bids. Market expectation was about HK$1,800–2,800 psf.",
       status="Awarded", source="Lands Dept; Building.hk"),
  dict(sector="Development site", date="Jan–Feb 2026", property="Choi Ha Road site (NKIL 6675), Ngau Tau Kok", district="Ngau Tau Kok (Kowloon East)",
       interest="Government residential land tender", vendor="HKSAR Government", buyer="King Virtue (Sino Land + Great Eagle JV)",
       price=1610, area=None, area_basis="", psf=5955, psf_basis="reported (accommodation value, CBRE)",
       per_unit="", notes="Sources differ on the lot number (NKIL 6674 vs 6675) and the award date.",
       status="Awarded", source="CBRE; Dimsum Daily; Building.hk"),
  dict(sector="Development site", date="Feb 2026", property="Shau Kei Wan Main Street East site (SKWIL 860)", district="Shau Kei Wan",
       interest="Government residential land tender", vendor="HKSAR Government", buyer="Fine Century Holdings (Kerry Properties)",
       price=1384, area=None, area_basis="", psf=9344, psf_basis="reported (accommodation value, CBRE; Building.hk says about 10,589)",
       per_unit="", notes="Well above market expectations.",
       status="Awarded", source="Lands Dept; CBRE; Building.hk"),
  dict(sector="Development site", date="Jul 2026", property="Whampoa Street / Baker Street old buildings, Hung Hom", district="Hung Hom",
       interest="Redevelopment site via compulsory-sale auction", vendor="Remaining owners (Lands Tribunal order for sale)", buyer="Henderson Land",
       price=580, area=None, area_basis="", psf=None, psf_basis="",
       per_unit="", notes="Bought at the reserve price. First compulsory sale under the lower thresholds introduced in 2024. 69-year-old buildings; new project due as early as 2031.",
       status="Completed", source="The Standard"),
  dict(sector="Development site", date="2026", property="Kowloon Tong residential site (ex-Agile Group)", district="Kowloon Tong",
       interest="Development site, sold by receivers", vendor="Receivers (owner Agile Group)", buyer="Kerry Properties",
       price=430.3, area=None, area_basis="", psf=None, psf_basis="",
       per_unit="", notes="About 55% below its 2023 valuation. One of three Kerry site purchases (Mid-Levels West, Shau Kei Wan, Kowloon Tong) totalling about HK$2.2bn in two months.",
       status="Completed", source="Mingtiandi; Land Registry via press"),
  dict(sector="Development site", date="Mar 2026", property="Sandy Ridge data centre site", district="Sandy Ridge (North)",
       interest="Government land sale (data centre use)", vendor="HKSAR Government", buyer="Hong Kong Range Intelligent Computing Technology",
       price=581, area=None, area_basis="", psf=None, psf_basis="",
       per_unit="", notes="Land premium; a single bid. Policy push for data centre and AI computing capacity.",
       status="Awarded", source="Search results (government tender)"),
]

DEALS += EXTRA

for d in DEALS:
    if d["psf"] is None and d["price"] and d["area"]:
        d["psf"] = round(d["price"] * 1e6 / d["area"])

DEALS.append(dict(sector="Industrial", date="Sep 2026 (provisional)", property="China Aoyuan industrial property", district="Kwai Chung",
       interest="Industrial property (charged to Hang Seng Bank)", vendor="FTI Consulting as receivers (owner: China Aoyuan subsidiary; lender Hang Seng Bank)",
       buyer="Not disclosed", price=150, area=None, area_basis="", psf=None, psf_basis="", per_unit="",
       notes="Provisional agreement dated 29 Sep 2026; completion not guaranteed. Receivers were appointed in Jan 2026.",
       status="Provisional", source="China Aoyuan HKEX filing via Minichart"))

# ---------------- RECEIVERSHIP / DISTRESS TRACKER ----------------
# stage: "Sold / agreed", "Live: tender or marketing", "Live: in receivership", "Context"
RECEIVERSHIP = [
  dict(stage="Live: in receivership", property="Former China Evergrande Centre (now YF Life Centre), 38 Gloucester Road", district="Wan Chai", type="Office tower",
       borrower="China Evergrande Group", lender="Syndicate led by China CITIC Bank International (HK$7.6bn loan, 2020)",
       receivers="Deloitte (appointed Dec 2026), replacing Alvarez & Marsal (appointed 2022)",
       update="Bloomberg (9 Dec 2026): receivers changed after the lending group changed. One report puts current value at about HK$4bn (unverified). Surveyors earlier estimated HK$5.2–7bn, and an earlier Savills tender aimed for about HK$9bn. Several sale attempts since 2022 have failed on the price gap. The new receivers aim to lift rental income and then find a buyer. Evergrande bought it for about US$1.6bn in 2015.",
       price="Not sold", source="Bloomberg; Briev; BNN Bloomberg; Asia Financial"),
  dict(stage="Sold / agreed", property="NEO, 123 Hoi Bun Road", district="Kwun Tong", type="Office tower",
       borrower="LVGEM China Real Estate", lender="Bank of China (HK)-led syndicate (HK$5.5bn loan)", receivers="PwC",
       update="Tender run by Savills/Colliers from Apr 2026. China Resources' exclusive talks lapsed. Kingboard agreed to buy at about HK$4,410 psf; completion 8 Jan 2027. Debt above HK$5bn, so lenders face a large shortfall.",
       price="HK$2.7bn", source="SCMP; Colliers; Longbridge"),
  dict(stage="Sold / completed", property="Sheraton HK Tung Chung + Four Points by Sheraton", district="Tung Chung", type="Hotels (1,219 keys)",
       borrower="Shimao Group", lender="HSBC-led syndicate (about HK$4.5bn loan)", receivers="AlixPartners (Jun Ge, Patrick Bance), appointed 1 Jun 2026",
       update="Marketed by Savills/JLL. Sale agreements signed 20 Oct 2026 with Oceanfront HK (ParkCity), subject to price adjustment, leaving an estimated HK$1.8bn shortfall. COMPLETED 30 Nov 2026 (Shimao announcement); proceeds used to repay the syndicated loan. Shimao's winding-up hearing was adjourned on 23 Dec to 25 Jan 2027.",
       price="HK$2.7bn", source="AlixPartners; Mingtiandi; Dimsum Daily; law firm note"),
  dict(stage="Sold / agreed", property="Konnect, 303 Jaffe Road", district="Wan Chai", type="Office building",
       borrower="Kailong Group", lender="China CITIC Bank International", receivers="Receivers for CITIC (firm not reported)",
       update="Sold to Ning Shing Holdings' Yonggang platform at HK$9,279 psf, more than 40% below 2017 cost. Completed late Oct 2026.",
       price="HK$800m", source="Mingtiandi; SCMP"),
  dict(stage="Sold / agreed", property="One Bedford Place", district="Tai Kok Tsui", type="Office building",
       borrower="Not reported", lender="Bank of East Asia", receivers="EY-Parthenon",
       update="Sold to Wee Hur for conversion to 500 student beds; reported at a 62% discount to previous valuation (DBS research).",
       price="about HK$748m", source="EdgeProp; Mingtiandi; Yahoo"),
  dict(stage="Sold / agreed", property="299QRC, 287-299 Queen's Road Central", district="Sheung Wan", type="Office tower",
       borrower="Tenacity International", lender="ICBC (Macau)", receivers="Kroll",
       update="Sold to the Fang family (New Success Holdings) about 71% below the 2018 price.",
       price="HK$611.4m", source="Mingtiandi; SCMP"),
  dict(stage="Sold / agreed", property="Harbourfront Landmark podium 3/F, 5/F, 6/F", district="Hung Hom", type="Retail podium",
       borrower="Schroders / Pamfleet fund", lender="Bank of Communications (HK)", receivers="Receivers for BoCom",
       update="About 72% below the HK$1.16bn cost and about a 51% haircut on the debt. Schroders has lost 3 HK assets to creditors in 13 months.",
       price="HK$323m", source="Mingtiandi"),
  dict(stage="Sold / agreed", property="Kowloon Tong residential site (ex-Agile)", district="Kowloon Tong", type="Development site",
       borrower="Agile Group", lender="Not reported", receivers="Receivers",
       update="Bought by Kerry Properties about 55% below the 2023 valuation.", price="HK$430.3m", source="Mingtiandi"),
  dict(stage="Sold / agreed", property="China Aoyuan industrial property", district="Kwai Chung", type="Industrial",
       borrower="China Aoyuan subsidiary", lender="Hang Seng Bank", receivers="FTI Consulting (Daniel Chow), appointed Jan 2026",
       update="Provisional sale agreed 29 Sep 2026.", price="HK$150m", source="HKEX filing via Minichart"),
  dict(stage="Live: tender or marketing", property="86-90 Peak Road (adjoining sites)", district="The Peak", type="Luxury residential sites",
       borrower="Not reported", lender="Not reported", receivers="Receivers (firm not reported)",
       update="Tender closed at noon on 2 Dec 2026; sites valued at about HK$1.6bn. Result not yet reported.", price="Pending", source="Dimsum Daily"),
  dict(stage="Live: tender or marketing", property="57-59 Kwok Shui Road", district="Kwai Chung", type="Standalone commercial building",
       borrower="Not reported", lender="Not reported", receivers="Receivers (CBRE sole agent)",
       update="Public tender, sold as-is, closed 18 Aug 2026. No result found.", price="Pending / not reported", source="CBRE via RETalk Asia"),
  dict(stage="Live: tender or marketing", property="Harbour Place, Hung Hom: 3 podium floors", district="Hung Hom", type="Retail podium (let)",
       borrower="Schroders-linked owner", lender="Not reported", receivers="Administrator appointed",
       update="Three let podium floors offered for sale by the administrator. The loan had earlier been extended (The Standard).", price="Asking not disclosed", source="Homedash; The Standard"),
  dict(stage="Live: tender or marketing", property="Global Building, Central: top two floors", district="Central", type="Office floors",
       borrower="Not reported", lender="Mortgagee", receivers="Mortgagee sale",
       update="Reference price about HK$16,000 psf.", price="Asking about HK$16,000 psf", source="Homedash"),
  dict(stage="Live: in receivership", property="Worfu Mall", district="North Point", type="Shopping mall",
       borrower="Schroders / Chelsfield JV", lender="Syndicate (HK$1.475bn loan, due Feb 2025)", receivers="RSM",
       update="Receivers appointed in 2025 after a public tender failed. No 2026 sale found.", price="Not sold", source="SCMP; Bloomberg; Debtwire"),
  dict(stage="Live: in receivership", property="Shun Tak Centre: 130 shops", district="Sheung Wan", type="Retail units",
       borrower="Alvin Chau (jailed junket operator) and co-owner", lender="Not reported", receivers="Receivers",
       update="Receivers have been marketing the shops since 2024–25. No sale reported.", price="Not sold", source="Debtwire / ION Analytics"),
  dict(stage="Context", property="Parkview Group loan (Beijing asset)", district="Off-shore / Beijing", type="Loan",
       borrower="Parkview Group (HK developer)", lender="Banks incl. HK lenders (US$940m loan)", receivers="n/a",
       update="Bloomberg (15 Dec 2026): at least two banks have partly written off their exposure after the default. Shows HK lenders crystallising losses.", price="n/a", source="Bloomberg"),
  dict(stage="Context", property="Lender behaviour", district="Hong Kong", type="Market",
       borrower="Leveraged developers and funds (Emperor, NWD, mainland developers)", lender="HK banks", receivers="n/a",
       update="SCMP: lenders are now readier to appoint receivers and accept discounted sales when borrowers lack credible deleveraging plans. NWD launched a HK$24.9bn rights issue in Nov 2026. Emperor's lenders hired FTI and Linklaters (2025).", price="n/a", source="SCMP; Caproasia; Debtwire"),
]

# ---------------- KEY LEASING DEALS ----------------
LEASING = [
  dict(sector="Office", date="Jun 2025 (signed) / Q3 2026 (extra floor)", tenant="Jane Street", property="Central Yards (New Central Harbourfront Site 3), Henderson Land", district="Central", area="about 223,437 sq ft + 1 floor",
       notes="Largest single office lease in Central in decades; took one more floor in Q3 2026. Handover 2027.", source="Henderson Land; Savills Q3 2026"),
  dict(sector="Office", date="Dec 2025 (signed)", tenant="Qube Research & Technologies", property="Two IFC (ex-UBS floors)", district="Central", area="about 140,000 sq ft (6 floors)",
       notes="Quant fund backfilling UBS space. Corrected 17 Dec 2026: The Edge and China Daily date the deal to Dec 2025, not 2026. Also adding 4 floors at Central Tower in stages (+80%).", source="The Edge Malaysia; China Daily HK; Mingtiandi"),
  dict(sector="Office", date="Aug 2026", tenant="Chinese University of Hong Kong", property="Former AECOM space, Sha Tin", district="Sha Tin", area="about 110,000 sq ft",
       notes="Largest lease in Knight Frank's Aug 2026 table; education demand.", source="Knight Frank monthly, Sep 2026"),
  dict(sector="Office", date="2026", tenant="Point72", property="The Henderson", district="Central", area="about 100,000 sq ft total",
       notes="Third expansion in the building.", source="Press reports via X / InfraMarginal"),
  dict(sector="Office", date="Sep 2026", tenant="Susquehanna International", property="Cheung Kong Center II (3 floors)", district="Central", area="about 51,762 sq ft",
       notes="Relocation from AIA Central, more than doubling its space. CK Asset says the tower is almost full.", source="Dimsum Daily; Mingtiandi; Savills"),
  dict(sector="Office", date="Q3 2026", tenant="IMC Trading", property="Two IFC", district="Central", area="about 18,349 sq ft",
       notes="Trading firm expansion.", source="Savills Q3 2026"),
  dict(sector="Office", date="Mar 2026", tenant="Ares Management", property="Gloucester Tower (Hongkong Land)", district="Central", area="+12,500 sq ft (doubling)",
       notes="Expansion in place; tenant since 2017.", source="Mingtiandi"),
  dict(sector="Office", date="Early 2026", tenant="Futu; E Fund", property="Central (buildings not disclosed)", district="Central", area="n/d",
       notes="Chinese brokerages and fund managers expanding in Central.", source="Reuters / The Star"),
  dict(sector="Office", date="2026 YTD", tenant="Hedge and quant funds (28 deals)", property="Various", district="Central", area="more than 149,000 sq ft",
       notes="Savills: the new wave of fund occupiers is the main driver of Central rent growth.", source="Savills Q3 2026"),
  dict(sector="Retail", date="2026", tenant="Chow Tai Fook (global flagship)", property="Canton Road", district="Tsim Sha Tsui", area="about 10,000 sq ft",
       notes="Its largest store in HK and Macau.", source="Dao Insights"),
  dict(sector="Retail", date="2026", tenant="Rolex (boutique)", property="Canton Road (3 storeys)", district="Tsim Sha Tsui", area="381 m² (about 4,100 sq ft)",
       notes="Luxury brands returning to Canton Road.", source="Retail & Leisure International"),
  dict(sector="Retail", date="Q2 2026", tenant="Not disclosed", property="16 Canton Road, G/F", district="Tsim Sha Tsui", area="700 sq ft",
       notes="HK$550,000 a month, about HK$786 psf.", source="Knight Frank Q2 2026"),
  dict(sector="Industrial", date="Q2 2026", tenant="Four relocating occupiers", property="ATL Logistics Centre", district="Kwai Chung", area="166,800 sq ft total",
       notes="Relocations and e-commerce drove warehouse take-up.", source="CBRE Q2 2026"),
]

DEALS.append(dict(sector="Residential en bloc", date="Apr–May 2026", property="Belvedere, 41 Chung Hom Kok Road", district="Chung Hom Kok",
       interest="Compound of 5 two-storey houses + 12 parking spaces (site about 21,170 sq ft)", vendor="Remadour Estate (Cheung family, Singapore roots; held since 1993)",
       buyer="Not disclosed", price=300, area=15750, area_basis="GFA", psf=None, psf_basis="derived", per_unit="about HK$60m per house",
       notes="JLL public tender closed 28 Apr 2026 at an indicative HK$300m. VnExpress reports a sale at about US$38m; the final price is not confirmed.",
       status="Reported sold", source="JLL; The Standard; VnExpress; Caproasia"))
DEALS[-1]["psf"] = round(300e6/15750)

# ---------------- FOR SALE / UPCOMING ----------------
FOR_SALE = [
  dict(group="Government", item="Sha Tin Town Lot 624, Siu Lek Yuen student hostel site (Yuen Shun Circuit / Yuen Hong Street)", kind="First dedicated student-hostel land sale", size="Max GFA 10,452 m² (about 112,500 sq ft); about 600 beds",
       guide="Not published", timing="Tender 1/LANDS/27 issued 18 Dec 2026; closes 22 Jan 2027", notes="Pilot for the Hostels in the City land sales. Its result will decide when the Kai Tak and Tung Chung East hostel sites are released.", source="Lands Dept; Mingtiandi; LegCo reply 28 Oct 2026"),
  dict(group="Government", item="Kai Tak and Tung Chung East student hostel sites", kind="Student-hostel land (commercial sites re-zoned)", size="Tung Chung East max GFA about 22,500 m²",
       guide="n/a", timing="Open tender in 2026-27 at the earliest; depends on the Siu Lek Yuen result", notes="EOI ran Jan–Mar 2026 and drew 22 responses.", source="DEVB; The Standard; CBRE"),
  dict(group="Government", item="2026-27 Land Sale List (remaining sites) and the Jan–Mar 2027 programme", kind="Residential land", size="9 sites, about 6,650 flats in the full year",
       guide="n/a", timing="Jan–Mar 2027 quarterly programme not yet announced (as at 16 Dec 2026)", notes="No general commercial sites will be sold in 2026-27. Three Hung Shui Kiu/Ha Tsuen pilot sites closed 3 Jul 2026.", source="Govt 2026-27 Land Sale List; Budget"),
  dict(group="Receivers / distressed", item="Former China Evergrande Centre (YF Life Centre), 38 Gloucester Road, Wan Chai", kind="Office tower", size="Whole building",
       guide="About HK$4bn reported value (unverified); loan HK$7.6bn", timing="New receivers Deloitte appointed Dec 2026; a relaunch is likely", notes="Several failed sale attempts since 2022.", source="Bloomberg"),
  dict(group="Receivers / distressed", item="86-90 Peak Road adjoining sites, The Peak", kind="Luxury residential sites", size="n/d",
       guide="About HK$1.6bn valuation", timing="Tender closed 2 Dec 2026; result pending", notes="Receivers' sale.", source="Dimsum Daily"),
  dict(group="Receivers / distressed", item="Global House, Central: 26/F and 27/F", kind="Office floors (mortgagee sale)", size="About 20,750 sq ft (derived)",
       guide="About HK$16,000 psf, about HK$332m", timing="On the market", notes="", source="Homedash"),
  dict(group="Receivers / distressed", item="Harbour Place, Hung Hom: 3 podium floors", kind="Let retail podium (administrator sale)", size="n/d",
       guide="n/d", timing="On the market", notes="Schroders-linked asset.", source="Homedash"),
  dict(group="Receivers / distressed", item="57-59 Kwok Shui Road, Kwai Chung", kind="Standalone commercial building", size="n/d",
       guide="n/d", timing="Tender closed 18 Aug 2026; no result found", notes="CBRE sole agent for the receivers.", source="RETalk Asia"),
  dict(group="Receivers / distressed", item="Worfu Mall, North Point; Shun Tak Centre shops (130 units)", kind="Retail", size="n/d",
       guide="n/d", timing="In receivership; no sale reported", notes="RSM are receivers at Worfu.", source="SCMP; Debtwire"),
  dict(group="Private vendors", item="Cargo Consolidation Complex, 43 Container Port Road, Kwai Chung", kind="Logistics building", size="About 293,000 sq ft",
       guide="About HK$1.4bn (agreed price, in due diligence)", timing="Could sign shortly", notes="Nuveen-managed fund; 51% below its 2022 cost.", source="Guandian via PiQ"),
  dict(group="Private vendors", item="East Town Building, 41 Lockhart Road, Wan Chai", kind="Whole office block", size="n/d",
       guide="About HK$1.45bn asking", timing="Marketed discreetly from May 2026", notes="Pitched for conversion to student housing.", source="Dimsum Daily; The Standard"),
  dict(group="Private vendors", item="Wilson House, 19-27 Wyndham Street, Central", kind="Whole commercial building", size="GFA about 98,016 sq ft; site about 6,603 sq ft",
       guide="Not published", timing="JLL public tender launched Nov 2026", notes="Prime en bloc building in Central.", source="JLL"),
  dict(group="Private vendors", item="Hong Ting Road Nos. 2 and 9, Sai Kung", kind="Industrial buildings", size="n/d",
       guide="About 40% of original prices", timing="Back on the market Aug 2026", notes="No. 1 sold to Able Engineering at about HK$1,720 psf.", source="HongKongBuzz; JLL; CBRE"),
  dict(group="Private vendors", item="Dairy Farm Guildford Road Shopping Centre, The Peak (DFI Retail)", kind="Fully let neighbourhood mall", size="n/d",
       guide="About HK$90m", timing="CBRE tender closed 19 Nov 2026; result pending", notes="Sale-and-leaseback with Wellcome expected.", source="SCMP; Dimsum Daily"),
  dict(group="Private vendors", item="Mapletree Logistics Trust: one mid-sized HK logistics asset", kind="Logistics", size="n/d",
       guide="n/d", timing="Divestment planned", notes="Part of MLT's portfolio recycling.", source="MLT earnings call"),
  dict(group="Court / compulsory sales", item="Shiu Fung Hong Building, Sheung Wan", kind="23-storey building (court-ordered en bloc sale)", size="n/d",
       guide="n/d", timing="Order made in 2026 under the Partition Ordinance", notes="Landmark ruling in a co-ownership dispute.", source="Lexology; Conventus Law"),
  dict(group="Court / compulsory sales", item="35-39A Gough Street, Central (6 buildings)", kind="Redevelopment site (compulsory-sale auction)", size="n/d",
       guide="Reserve HK$277m", timing="Auction set for 22 May 2026; outcome not found", notes="JLL auctioneer.", source="JLL"),
]

# ---- Added in daily update, 17 Dec 2026 ----
DEALS.append(dict(sector="Office", date="Nov 2026", property="83 Wing Hong Street, 28/F (whole floor)", district="Cheung Sha Wan",
       interest="Whole office floor (owner-occupier)", vendor="New World Development (developer sale, as reported)", buyer="Solomon Systech (semiconductor company)",
       price=130, area=None, area_basis="", psf=None, psf_basis="", per_unit="",
       notes="About HK$130m. Single source; floor area not reported. NWD has sold 75+ units in this new Grade A tower (total GFA about 440,000 sq ft). Another occupier buying rather than renting.",
       status="Reported", source="JournalArta (12 Dec 2026); The Standard"))
DEALS.append(dict(sector="Hotel", date="Sep 2026 (sources differ)", property="Two hotels in Kwai Chung (330 rooms)", district="Kwai Chung",
       interest="Two hotels for student-housing conversion", vendor="Not found", buyer="CR Longdation (China Resources)",
       price=440, area=None, area_basis="", psf=None, psf_basis="", per_unit="about HK$1.33m per room (derived)",
       notes="CR Longdation's second Kwai Chung hotel purchase of 2026, after Cozi Oasis (HK$953m). Bonard dates it 24 Sep 2026. Hotel names and seller not confirmed.",
       status="Reported", source="Bonard; The Standard"))

# ---- Added in daily update, 18 Dec 2026 ----
DEALS.append(dict(sector="Office", date="Dec 2026", property="The Center, 99 Queen's Road Central, 79/F (whole top floor)", district="Central",
       interest="Whole floor in two suites (one vacant, one let)", vendor="Shi Jinyu, chairman of Junhao Group (mainland developer), per market sources",
       buyer="Southeast Asian buyer (not named; agent Centaline), per market sources", price=388, area=13213, area_basis="Suites 7901 (5,241 sq ft, vacant) + 7902 (7,972 sq ft, let)", psf=29365, psf_basis="derived", per_unit="",
       notes="HK$350m paper loss against the HK$738m paid in 2017 (about 47% down). Marketed by Savills at HK$400m. Single source so far.",
       status="Reported", source="Dimsum Daily (17 Dec 2026)"))
FOR_SALE.insert(10, dict(group="Private vendors", item="Courtyard by Marriott Hong Kong Sha Tin (524 rooms)", kind="Hotel, likely student-housing conversion",
       size="524 keys", guide="About HK$2bn (about HK$3.82m per key; about HK$5,714 psf per 36Kr)",
       timing="TPG / Wang On JV in advanced talks with Nan Fung; due diligence under way (reported 9–10 Dec 2026)",
       notes="Would be the JV's third HK hotel-to-student-housing deal. Not signed; parties did not comment.", source="Mingtiandi; 36Kr; Sina"))

# ---- Added in daily update, 19 Dec 2026 ----
DEALS.append(dict(sector="Hotel", date="Dec 2026", property="MOETOWN Hotel, Sheung Wan", district="Sheung Wan",
       interest="Whole hotel (45 keys)", vendor="Not disclosed", buyer="Undisclosed Hong Kong-based investor",
       price=200, area=None, area_basis="", psf=None, psf_basis="", per_unit="About HK$4.4m per key",
       notes="Price is approximate.", status="Reported", source="HVS weekly bulletin (w/e 11 Dec 2026)"))
DEALS.append(dict(sector="Industrial", date="Nov 2026", property="Luk Hop Industrial Building", district="San Po Kong",
       interest="Industrial property", vendor="Kwok family", buyer="Not disclosed",
       price=112, area=None, area_basis="", psf=None, psf_basis="", per_unit="",
       notes="One of several long-held family assets sold as landlords cut holdings.", status="Reported", source="SCMP (Nov 2026)"))
DEALS.append(dict(sector="Office", date="Nov 2026 (agreed 19 Nov)", property="Commercial unit, Des Voeux Road Central", district="Central / Sheung Wan",
       interest="Commercial unit", vendor="Nanhua Group Holdings (HKEX-listed)", buyer="Not disclosed",
       price=38.8, area=2585, area_basis="Saleable", psf=15010, psf_basis="derived (saleable)", per_unit="",
       notes="Listed-company disposal.", status="Agreed", source="Company filing via Futu"))

# ---- Added in daily update, 22 Dec 2026 ----
DEALS.append(dict(sector="Development site", date="Dec 2026 (awarded about 21 Dec)", property="Sha Tin Town Lot 626, Tai Chung Kiu Rd / On Sum St, Shek Mun", district="Sha Tin",
       interest="Government residential land tender (50-year lease)", vendor="HKSAR Government (Lands Department)", buyer="CK Asset (Newton Investments Ltd)",
       price=3200, area=534898, area_basis="Max GFA 49,693 m² (site 8,015 m²)", psf=5997, psf_basis="reported (accommodation value)",
       per_unit="", notes="Just over HK$3.2bn (SCMP: US$408m), in line with estimates of HK$2.41–4.28bn. 7 bids; reported rivals differ by source (China Overseas, Chinachem, Shun Tak, K. Wah, Sino, Kerry). About 960 flats. CK Asset said it will keep investing locally where returns are reasonable.",
       status="Awarded", source="Lands Dept via AASTOCKS; SCMP; Futu"))

# ---- Added in daily update, 24 Dec 2026 ----
DEALS.append(dict(sector="Serviced apartments", date="Dec 2026 (signed 16 Dec)", property="Shama Hollywood, 52 Hollywood Road", district="Central",
       interest="14-storey serviced apartment block (11 one-bed units plus commercial space), as tenants in common", vendor="Not disclosed",
       buyer="Harn Len Corp (80%) and Scope Industries (20%), Malaysia-listed",
       price=203.8, area=None, area_basis="", psf=None, psf_basis="", per_unit="",
       notes="About 3.1% below the HK$210.4m valuation (1 Sep 2026); The Star words the gap differently. Occupancy about 86%, average rent HK$36,200/month. 20% deposit paid; completion due 28 Jan 2027. Another Southeast Asian buyer.",
       status="Agreed", source="The Star (16–17 Dec 2026); The Edge; EdgeProp"))
LEASING.append(dict(sector="Office", date="Dec 2026", tenant="Hong Kong Monetary Authority", property="International Gateway Centre (IGC) Tower 3, West Kowloon (SHKP)", district="West Kowloon",
       area="about 530,000 sq ft (49,200 m²; whole tower, 18 floors)", changed="2027-01-02",
       notes="10-year lease from 1 May 2027; HKMA confirmed the area and start date. Consolidates four HKMA offices (Wan Chai, Kwun Tong, West Kowloon, Kwai Chung), moving in from H2 2027 to 2028; headquarters stays at Two IFC. HKMA says rent is below its current average; analysts' estimate of about HK$40 psf is disputed. One of the largest office leases in Hong Kong in years.", source="SCMP; The Standard; HK01; Caproasia, 15 Dec 2026"))
FOR_SALE.insert(11, dict(group="Private vendors", item="Hyatt Regency Hong Kong, Tsim Sha Tsui (381 keys)", kind="Hotel",
       size="381 keys", guide="About HK$3bn (vs about HK$3.39bn in the 2015 deal)",
       timing="IOI Properties in advanced talks with New World / ADIA (reported 8–11 Dec 2026); earlier UOL talks stalled in Oct",
       notes="If signed at about HK$3bn, it would be the year's largest Hong Kong hotel deal, ahead of Shimao's Tung Chung pair. Single source (Mingtiandi).", source="Mingtiandi; 4Hoteliers"))

# ---- "New" / "Updated" tracking ----
# Put added="YYYY-MM-DD" on any new item and changed="YYYY-MM-DD" on any status change.
# build.py shows NEW / UPDATED badges for 7 days after that date.
def _tag(lst, field, text, added=None, changed=None):
    hits = [x for x in lst if text in x[field]]
    assert len(hits) == 1, (text, len(hits))
    if added: hits[0].setdefault("added", added)
    if changed: hits[0]["changed"] = max(changed, hits[0].get("changed", ""))
_tag(DEALS, "property", "83 Wing Hong", added="2026-12-17")
_tag(DEALS, "interest", "Two hotels for student-housing conversion", added="2026-12-17")
_tag(DEALS, "property", "79/F (whole top floor)", added="2026-12-18", changed="2026-12-21")
_tag(FOR_SALE, "item", "Courtyard by Marriott", added="2026-12-18")
_tag(DEALS, "property", "MOETOWN", added="2026-12-19")
_tag(DEALS, "property", "Luk Hop", added="2026-12-19")
_tag(DEALS, "property", "Des Voeux Road Central", added="2026-12-19")
_tag(RECEIVERSHIP, "property", "Former China Evergrande Centre", changed="2026-12-19")
_tag(DEALS, "property", "Sha Tin Town Lot 626", added="2026-12-22")
_tag(DEALS, "property", "Shama Hollywood", added="2026-12-24")
_tag(LEASING, "tenant", "Hong Kong Monetary Authority", added="2026-12-24")
_tag(FOR_SALE, "item", "Hyatt Regency", added="2026-12-24")
_tag(DEALS, "property", "Sheraton Hong Kong Tung Chung", changed="2026-12-27")
_tag(RECEIVERSHIP, "property", "Sheraton HK Tung Chung", changed="2026-12-27")
_tag(FOR_SALE, "item", "Sha Tin Town Lot 624", changed="2026-12-27")


# ---- 2025 deals (added 2 Jan 2027) ----
A = "2027-01-02"
def _d(**k):
    k.setdefault("area", None); k.setdefault("area_basis", ""); k.setdefault("psf", None); k.setdefault("psf_basis", "")
    k.setdefault("per_unit", ""); k.setdefault("year", 2025); k.setdefault("added", A)
    DEALS.append(dict(**k))
_d(sector="Office", date="Oct 2025", property="One Causeway Bay (top 13 floors)", district="Causeway Bay",
   interest="13 upper office floors, for Hong Kong headquarters", vendor="Mandarin Oriental International", buyer="Alibaba Group and Ant Group",
   price=7200, notes="About US$925m. Largest Hong Kong office deal since 2021 and the biggest of 2025 by most counts.",
   status="Agreed", source="Caixin Global, 18 Oct 2025; Bloomberg, 17 Oct 2025")
_d(sector="Office", date="Apr 2025", property="One Exchange Square, 42/F–50/F + retail areas", district="Central",
   interest="Nine office floors plus retail space, for own use", vendor="Hongkong Land", buyer="Hong Kong Exchanges and Clearing (HKEX)",
   price=6300, area=147000, area_basis="Derived from reported HK$42,850 psf", psf=42850, psf_basis="reported (about)",
   notes="Announced 24 Apr 2025. Debtwire calls it the single largest property deal of 2025.",
   status="Completed", source="Hongkong Land presentation, 24 Apr 2025; Debtwire / ION Analytics")
_d(sector="Office", date="2025 (H2)", property="CCB Tower, 3 Connaught Road Central (50% stake)", district="Central",
   interest="50% interest (by value)", vendor="Not disclosed in sources found", buyer="JD.com",
   price=3500, notes="About HK$3.5bn, cited by CBRE as a notable 2025 deal.",
   status="Agreed", source="CBRE Hong Kong 2026 outlook release")
_d(year=2024, sector="Office", date="Q4 2024 (reported Jan 2025)", property="152 Queen's Road Central (whole tower)", district="Central",
   interest="Whole commercial tower", vendor="Lo Wah group (distressed sale)", buyer="Southeast Asian investor (not named)",
   price=1100, notes="About US$140m (C&W gives HK$1.08bn), below the agents' HK$1.4bn valuation. Counted by C&W as a Q4 2024 deal.",
   status="Agreed", source="Mingtiandi; Cushman & Wakefield Q4 2024 MarketBeat")
_d(sector="Office", date="2025", property="Office space in Admiralty (HKUST business school teaching centre)", district="Admiralty",
   interest="About 31,410 sq ft for a teaching centre", vendor="Not disclosed", buyer="Hong Kong University of Science and Technology",
   price=345.4, area=31410, area_basis="Area (reported)", psf=10997, psf_basis="derived",
   notes="One of several university purchases of offices in 2025–26.", status="Completed", source="SCMP (university property purchases)")
_d(sector="Office", date="Dec 2025", property="Metropole Square, Sha Tin, 11/F (16 units) + 4 car parks", district="Sha Tin",
   interest="16 office units and 4 parking spaces", vendor="Alco Holdings", buyer="Hang Seng University of Hong Kong",
   price=90, notes="About US$11.6m; set to close in Dec 2025.", status="Completed", source="SCMP; Caproasia, 13 Dec 2025")
_d(sector="Retail", date="Aug 2025", property="Trinity Towers podium retail, Sham Shui Po", district="Sham Shui Po",
   interest="Podium retail, about 53,200 sq ft", vendor="CK Asset", buyer="City University of Hong Kong",
   price=423.6, area=53200, area_basis="Area (reported)", psf=7962, psf_basis="derived",
   notes="Bought by a university, part of the education buying trend.", status="Completed", source="SCMP (CK Asset mall sales)")
_d(sector="Retail", date="Aug 2025", property="Nathan Road retail building (ex-Pamfleet / Schroders)", district="Kowloon",
   interest="Retail floors sold by receivers", vendor="Receivers (owner Pamfleet and partner Schroders)", buyer="Not disclosed",
   price=272, notes="Receivership sale, more than 66% below what the owners paid to buy and renovate it.",
   status="Completed", source="Mingtiandi")
_d(sector="Industrial", date="Q4 2025", property="No. 4 Tsing Tim Street, Tsing Yi", district="Tsing Yi",
   interest="Whole 4-storey industrial building, for cold storage conversion", vendor="Not disclosed", buyer="Brookfield and Uni-China Group joint venture",
   price=663, area=246000, area_basis="Area (reported)", psf=2695, psf_basis="reported",
   notes="Cold storage operations expected from Q3 2026.", status="Completed", source="Knight Frank Hong Kong industrial summary Q4 2025")
_d(year=2024, sector="Hotel", date="Q2 2024", property="Hotel Cozi Harbourview", district="Kwun Tong",
   interest="Whole hotel", vendor="Not disclosed in sources found", buyer="Nanyang Commercial Bank",
   price=1870, notes="Cushman & Wakefield records it as a Q2 2024 deal; some 2025 reviews repeat it.", status="Completed", source="Real Estate Asia; Colliers Hong Kong Hospitality Insights")
_d(year=2024, sector="Hotel", date="Q2 2024", property="Winland 800 Hotel, Tsing Yi", district="Tsing Yi",
   interest="Whole hotel, for own use", vendor="Lun family", buyer="Airport Authority Hong Kong subsidiary",
   price=765, status="Completed", notes="About US$98m.", source="Cushman & Wakefield Q2 2024; Mingtiandi")
_d(sector="Hotel", date="2025", property="Hotel Ease Mong Kok", district="Mong Kok",
   interest="Whole hotel (199 rooms), for student housing conversion", vendor="Stan Group", buyer="Not disclosed in sources found",
   price=435, per_unit="about HK$2.2m per room (derived)", notes="Marketed earlier at HK$530m.", status="Completed",
   source="Colliers Hong Kong Hospitality Insights 2025-26; Mingtiandi")
_d(sector="Hotel", date="2025", property="The Nate, Tsim Sha Tsui", district="Tsim Sha Tsui",
   interest="Whole hotel, for student housing conversion", vendor="Not disclosed", buyer="Not disclosed",
   price=272, status="Completed", notes="", source="Savills Asia Pacific Investment Quarterly Q3 2025")
_d(sector="Hotel", date="2025", property="MK Stay, Mong Kok", district="Mong Kok",
   interest="Whole hotel", vendor="Not disclosed", buyer="Not disclosed",
   price=188, status="Completed", notes="", source="Real Estate Asia")
_d(sector="Hotel", date="2025", property="The Henry", district="Kowloon",
   interest="Whole hotel, for student housing conversion", vendor="Not disclosed", buyer="Not disclosed",
   price=185, status="Completed", notes="", source="Colliers Hong Kong Hospitality Insights 2025-26")
_d(sector="Development site", date="Nov 2025 (awarded 18 Nov)", property="Tsuen Wan Town Lot 441, Wing Shun Street / Texaco Road", district="Tsuen Wan",
   interest="Government land sale, residential", vendor="HKSAR Government (Lands Department)", buyer="Fast Mighty Ltd (Chinachem Group)",
   price=2475, psf=5692, psf_basis="reported (accommodation value)", notes="Only residential site offered in Jul–Sep 2025.",
   status="Completed", source="news.gov.hk, 18 Nov 2025; Mingtiandi")
_d(sector="Development site", date="Aug 2025 (awarded 13 Aug)", property="Tuen Mun Town Lot 569, Hoi Chu Road", district="Tuen Mun",
   interest="Government land sale, residential", vendor="HKSAR Government (Lands Department)", buyer="Sky Honest Ltd (Sino Land)",
   price=1089, notes="Beat CK Asset, Kerry Properties and COLI; first residential site sold in FY2025-26.",
   status="Completed", source="news.gov.hk, 13 Aug 2025; SCMP")
_d(sector="Development site", date="Feb 2025 (awarded 19 Feb)", property="Tung Chung Town Lot 55", district="Tung Chung",
   interest="Government land sale, residential (50-year grant)", vendor="HKSAR Government (Lands Department)", buyer="Sun Hung Kai Properties subsidiary",
   price=602, status="Completed", notes="", source="news.gov.hk, 19 Feb 2025")
# A 2026 receivership sale found while researching 2025
_d(year=2026, sector="Office", date="Jan 2026", property="Connaught Harbourfront House, 35-36 Connaught Road West", district="Sheung Wan",
   interest="Whole commercial building, sold by receivers", vendor="Receivers", buyer="Not disclosed",
   price=208, area=36517, area_basis="Derived from reported HK$5,696 psf", psf=5696, psf_basis="reported (about)",
   notes="45% below the price receivers targeted in Sep 2025.", status="Completed", source="Mingtiandi")


# ---- 2024 deals, more 2025/2026 deals and leasing (added 2 Jan 2027) ----
_d(year=2024, sector="Office", date="Q1 2024", property="Nexxus Building, 41 Connaught Road Central", district="Central",
   interest="Whole 22-storey Grade A office building", vendor="Entity linked to the family of Truong My Lan (Van Thinh Phat)", buyer="Entities linked to Steve Chang (Trend Micro founder, Taiwan)",
   price=6400, notes="About US$819m, against a HK$9bn valuation in Dec 2022. The largest office deal of 2024. CBRE's Q1 figure of HK$7bn may include costs.",
   status="Completed", source="Mingtiandi; Vietnam Investment Review; Hongkong Land report")
_d(year=2024, sector="Office", date="Nov 2024", property="Cheung Kei Center (One HarbourGate East Tower), Hung Hom", district="Hung Hom",
   interest="Whole 15-storey Grade A office building", vendor="Receivers (seized from Cheung Kei Group / Chen Hongtian)", buyer="Hong Kong Metropolitan University",
   price=2650, notes="Savills, the agent, calls it the largest commercial deal of 2024. Chen paid about HK$4.5bn in 2016.",
   status="Completed", source="Savills, Jan 2025; Cushman & Wakefield Q4 2024 MarketBeat; Mingtiandi")
_d(year=2024, sector="Office", date="Q4 2024", property="40-44 Bonham Strand (Bonham Majoris)", district="Sheung Wan",
   interest="Whole office building, for own use", vendor="Not disclosed", buyer="Chiyu Banking Corporation",
   price=1320, status="Completed", notes="", source="Cushman & Wakefield Q4 2024 MarketBeat")
_d(year=2024, sector="Office", date="Sep–Oct 2024", property="The Center, 99 Queen's Road Central, 66/F and 75/F", district="Central",
   interest="Two whole floors", vendor="David Chan Ping-chi ('Cassette King')", buyer="DBS Bank (Hong Kong)",
   price=1320, psf=27000, psf_basis="reported (about; Centaline: 66/F HK$27,234, 75/F HK$28,092)",
   notes="About US$169m. Centaline records registration in Feb 2025. Start of DBS's buying at The Center.",
   status="Completed", source="Mingtiandi; SCMP; Centaline; ION Analytics")
_d(year=2024, sector="Office", date="Apr 2024", property="88WL, 88 Wing Lok Street", district="Sheung Wan",
   interest="Whole office and retail building", vendor="Goldman Sachs and KaiLong", buyer="Local investor",
   price=700, notes="The sellers paid about HK$1.6bn plus redevelopment costs; seen as a marker of office price falls.",
   status="Completed", source="Mingtiandi, Apr 2024")
_d(year=2024, sector="Retail", date="2024", property="Five Housing Society retail podiums (To Kwa Wan and Cheung Sha Wan)", district="Kowloon",
   interest="Five neighbourhood retail podiums, about 160,000 sq ft", vendor="Hong Kong Housing Society", buyer="CR Longdation (China Resources)",
   price=1035, area=160000, area_basis="Area (reported, about)", psf=6500, psf_basis="reported (about)",
   notes="Yield about 5%, occupancy above 95%. Knight Frank names CR Longdation the most active retail buyer of 2024.",
   status="Completed", source="Real Estate Asia; Mingtiandi")
_d(year=2024, sector="Retail", date="Q4 2024", property="Inter-Continental Plaza retail portion, Tsim Sha Tsui", district="Tsim Sha Tsui",
   interest="Retail portion", vendor="Not disclosed", buyer="City University of Hong Kong",
   price=850, status="Completed", notes="", source="Cushman & Wakefield Q4 2024 MarketBeat")
_d(year=2024, sector="Industrial", date="2024", property="LiFung Centre, Sha Tin", district="Sha Tin",
   interest="Whole logistics building, about 487,350 sq ft", vendor="M&G Real Estate", buyer="Not disclosed",
   price=1800, area=487350, area_basis="Area (reported)", psf=3693, psf_basis="derived",
   notes="Reported as the largest industrial en bloc deal of 2024.", status="Completed", source="Data centre and logistics press (via search)")
_d(year=2024, sector="Industrial", date="Q2 2024", property="Chai Wan Industrial Building, 11/F", district="Chai Wan",
   interest="Whole factory floor, 36,255 sq ft", vendor="Not disclosed", buyer="Not disclosed",
   price=100, area=36255, area_basis="Area (reported)", psf=2758, psf_basis="reported",
   status="Completed", notes="", source="Knight Frank industrial summary Q2 2024")
_d(year=2024, sector="Student housing", date="May 2024 (signed 22 May) / Jun 2024", property="Urbanwood Hung Hom (now MU88)", district="Hung Hom",
   interest="Whole new 255-key hotel, converted to student housing", vendor="Law family (Yu Tai Hing)", buyer="Hong Kong Metropolitan University",
   price=1000, psf=15060, psf_basis="reported (market sources)", per_unit="about HK$3.9m per key (reported)",
   notes="Price not disclosed officially; about HK$1bn per market sources. Opened to students Aug 2024.",
   status="Completed", source="HKMU news; Mingtiandi; Real Estate Asia")
_d(year=2024, sector="Student housing", date="Jun and Aug 2024", property="Ease Access Hotel (Cheung Sha Wan) + Incredible Residences (Hung Hom)", district="Kowloon",
   interest="A hotel and a residential/commercial building, for student housing", vendor="Not disclosed", buyer="Crystal Investment",
   price=343, notes="Combined price for both buildings.", status="Completed", source="HKBU journalism report, Feb 2025; Mingtiandi")
_d(year=2024, sector="Development site", date="Oct 2024 (awarded 29 Oct)", property="Sha Tin Town Lot 625, Sha Tin Wai Road / Siu Lek Yuen", district="Sha Tin",
   interest="Government land sale, residential", vendor="HKSAR Government (Lands Department)", buyer="Chinachem Group",
   price=1021, notes="About US$131m; consultants called the price conservative.", status="Completed", source="Lands Department 2024-25 land sale records; SCMP")
_d(year=2024, sector="Development site", date="Jul 2024 (awarded 17 Jul)", property="Sha Tin Town Lot 623, Yuen Shun Circuit", district="Sha Tin",
   interest="Government land sale, residential (site about 2,425 m²)", vendor="HKSAR Government (Lands Department)", buyer="Fair Opal Ltd (Sun Hung Kai Properties)",
   price=619, status="Completed", notes="", source="info.gov.hk, 17 Jul 2024")
_d(sector="Office", date="Jul 2025", property="The Center, 99 Queen's Road Central, 26/F", district="Central",
   interest="Whole floor, for own use", vendor="Distressed owner (not named)", buyer="The Law Society of Hong Kong",
   price=345, area=24980, area_basis="Derived from reported psf", psf=13811, psf_basis="reported (Centaline; SCMP says about 14,000)",
   notes="About 49.5% below what the seller paid in 2021.", status="Completed", source="SCMP, 25 Jul 2025; Centaline")
_d(year=2026, sector="Hotel", date="Jan 2026", property="M1 North Point Hotel", district="North Point",
   interest="Whole hotel, GFA about 30,244 sq ft", vendor="Not disclosed", buyer="Not disclosed",
   price=183, area=30244, area_basis="GFA (about)", psf=6051, psf_basis="derived",
   status="Completed", notes="", source="The Standard, Jan 2026")
_d(year=2026, sector="Development site", date="2026", property="King's Road / Mount Parker Road site, Quarry Bay", district="Quarry Bay",
   interest="Government land sale", vendor="HKSAR Government (Lands Department)", buyer="Wheelock Properties",
   price=2460, notes="Listed among 2026 land sales; land revenue for 2026 estimated at HK$33.61bn, nearly double 2025.",
   status="Completed", source="The Standard (2026 land sales review)")

def _l(**k):
    k.setdefault("added", A); k.setdefault("notes", ""); LEASING.append(dict(**k))
_l(sector="Office", date="Aug 2025", tenant="FWD Hong Kong", property="Taikoo Place (Devon House, renamed FWD Tower)", district="Quarry Bay",
   area="about 330,000 sq ft (12 floors)", notes="10-year lease; the largest office lease of 2025 and FWD's new headquarters from 1 Jan 2026.",
   source="Swire Properties press release, 27 Aug 2025; SCMP")
_l(sector="Office", date="Feb 2026 (announced 3 Feb)", tenant="UBS", property="International Gateway Centre (IGC), West Kowloon", district="West Kowloon",
   area="about 465,000 sq ft (one tower)", notes="Will consolidate all UBS Hong Kong offices into one hub.", source="HKBU journalism report; press reports")
_l(sector="Office", date="2026", tenant="Banco Santander", property="International Gateway Centre (IGC), West Kowloon", district="West Kowloon",
   area="about 27,000 sq ft", notes="Relocating from Two IFC, Central.", source="HKBU journalism report")
_l(sector="Office", date="Q2–Q3 2026", tenant="Prudential Hong Kong", property="One Taikoo Place and One Island East", district="Quarry Bay",
   area="about 83,000 sq ft in total", notes="Headquarters expansion; includes 54,873 sq ft at One Taikoo Place (Knight Frank Q2 2026).", source="SCMP; Knight Frank Q2 2026")
_l(sector="Retail", date="Q4 2025 (signed) / Oct 2026 (opened)", tenant="HSBC", property="Capitol Centre, Causeway Bay", district="Causeway Bay",
   area="about 40,000–50,000 sq ft", notes="Flagship branch and Premier centre; market sources put rent near HK$4m a month (not confirmed).",
   source="Knight Frank Q4 2025 and Dec 2025 reports")
_l(sector="Office", date="Q1 2024", tenant="Hong Kong Monetary Authority", property="International Commerce Centre (ICC)", district="West Kowloon",
   area="about 110,000 sq ft", notes="Relocation from Pacific Place (Two Pacific Place).", source="Knight Frank Hong Kong monthly, Mar 2024")
_l(sector="Office", date="Q1 2024", tenant="OCBC", property="AIRSIDE, Kai Tak", district="Kai Tak",
   area="about 73,000 sq ft", notes="Relocation from 161 Queen's Road Central.", source="Knight Frank Hong Kong monthly, 2024")
_l(sector="Office", date="Early 2024", tenant="Registration and Electoral Office", property="Standard Chartered Tower, Kwun Tong", district="Kwun Tong",
   area="about 63,000 sq ft (full floor)", notes="", source="Knight Frank Hong Kong monthly, Feb 2024")
FOR_SALE.insert(1, dict(group="Government", item="Chai Wan Inland Lot 186, electric vehicle fast-charging station site", kind="Government tender (EV charging)",
    size="Not stated in sources found", guide="Not published", timing="Tender closes 12:00 noon, 12 Mar 2027",
    notes="Small specialist site; part of the government's EV charging rollout.", source="Lands Department website", added="2027-01-02"))

# ---- more leasing deals (added 2 Jan 2027) ----
_l(sector="Office", date="2026 (signed about Oct; reported from Q1)", tenant="JPMorgan", property="Artist Square Towers, West Kowloon (SHKP; completes 2027)", district="West Kowloon",
   area="about 250,000 sq ft (6 floors)", notes="10-year anchor pre-lease; rent not disclosed.", source="Mingtiandi; Knight Frank Q1 2026; Savills")
_l(sector="Office", date="Q2 2026", tenant="Manulife", property="Manulife Financial Centre, Kwun Tong", district="Kwun Tong",
   area="213,593 sq ft", notes="Renewal; the largest Kowloon East deal of the quarter.", source="Knight Frank Q2 2026")
_l(sector="Office", date="2026", tenant="AXA", property="International Gateway Centre (IGC), West Kowloon", district="West Kowloon",
   area="about 97,500–100,000 sq ft (2.5 floors)", notes="10-year lease for a distribution and wealth management hub. Reports differ on timing (Knight Frank Q1 2026; HK01 late 2026).", source="Knight Frank Q1 2026; HK01; Mingtiandi")
_l(sector="Office", date="Q2 2026", tenant="Hong Kong Monetary Authority", property="Kowloon Commerce Centre, Kwai Chung", district="Kwai Chung",
   area="53,503 sq ft", notes="", source="Knight Frank Q2 2026")
_l(sector="Office", date="2025–26", tenant="Ping An", property="International Gateway Centre (IGC), West Kowloon", district="West Kowloon",
   area="3 floors (area not stated)", notes="Part of the move of financial firms to West Kowloon.", source="Yahoo Finance / SCMP")
_l(sector="Office", date="2026", tenant="E.Sun Commercial Bank (reported)", property="International Gateway Centre (IGC), West Kowloon", district="West Kowloon",
   area="about 55,000–75,000 sq ft (reports differ)", notes="SCMP says 55,000 sq ft, HKET 75,000 sq ft; tenant identity not confirmed in the excerpt found.", source="SCMP; HKET via Mingtiandi")
_l(sector="Office", date="Q4 2025", tenant="Financial firms (several, expansions)", property="Three Garden Road, Central", district="Central",
   area="about 32,000 sq ft (about 2 floors)", notes="In-house expansions.", source="Knight Frank Hong Kong monthly, Dec 2025")
_l(sector="Office", date="Q4 2025", tenant="Virtus Medical", property="China Building, Central", district="Central",
   area="about 20,000 sq ft (2 floors)", notes="Medical centre. Tenant name supplied by the tracker's owner; Knight Frank describes it only as a medical centre.", source="Knight Frank Hong Kong monthly, Dec 2025")
_l(sector="Retail", date="Jun 2025", tenant="Marks & Spencer", property="Central Tower flagship, Queen's Road Central", district="Central",
   area="about 20,000 sq ft (derived from rent)", notes="Renewal at HK$6m a month (about HK$300 psf), half the 2016 peak rent of HK$12m.", source="Dimsum Daily, Jun 2025")
_l(sector="Retail", date="Jan–May 2026", tenant="Fashion retailer (not named)", property="China Travel Building, Queen's Road Central (G/F + basement)", district="Central",
   area="about 3,202 sq ft", notes="About HK$400,000 a month (about HK$125 psf). Central shop lease deals rose 76% in Jan–May 2026.", source="Dimsum Daily, Jun 2026")
_l(sector="Industrial", date="Q2 2025", tenant="Not disclosed (logistics)", property="G2000 Warehouse Building, Fanling", district="Fanling",
   area="about 123,600 sq ft", notes="", source="Knight Frank industrial summary Q2 2025")
_l(sector="Industrial", date="Q3 2026", tenant="Kin Keung Transportation", property="ATL Logistics Centre, Kwai Chung", district="Kwai Chung",
   area="66,800 sq ft", notes="", source="CBRE (via Knight Frank / press)")
_l(sector="Industrial", date="Q3 2026", tenant="Trimco Group", property="ATL Logistics Centre Block B, Kwai Chung", district="Kwai Chung",
   area="about 49,900 sq ft (gross)", notes="New lease.", source="Knight Frank industrial summary Q3 2026")
_l(sector="Industrial", date="Q1 2026", tenant="HKTVEXPRESS (HKTVmall)", property="Goodman Interlink, Tsing Yi", district="Tsing Yi",
   area="about 27,600 sq ft", notes="E-commerce; new lease.", source="Knight Frank industrial summary Q1 2026")
_l(sector="Industrial", date="Q1 2026", tenant="Crozier Hong Kong", property="ATL Logistics Centre, Kwai Chung", district="Kwai Chung",
   area="about 20,000 sq ft", notes="Fine art logistics.", source="Knight Frank industrial summary Q1 2026")
_l(sector="Industrial", date="Q1 2026", tenant="JD.com", property="ATL Logistics Centre Block B, Kwai Chung", district="Kwai Chung",
   area="about 17,000 sq ft", notes="JD's first space at ATL.", source="Knight Frank industrial summary Q1 2026")
_l(sector="Industrial", date="H1 2024", tenant="YA Logistics", property="Not stated", district="",
   area="147,500 sq ft", notes="CBRE's largest leasing deal of H1 2024.", source="CBRE H1 2024 review")

# every lease carries a year (from its date) and a numeric sq ft for sorting
import re as _re
for _r in LEASING:
    if "year" not in _r:
        _m = _re.search(r"20(2[4-9])", _r["date"]); _r["year"] = int("20" + _m.group(1)) if _m else 2026
    _a = _re.search(r"([\d,]{3,})", _r["area"].replace("–", " "))
    _r["sqft"] = int(_a.group(1).replace(",", "")) if _a and "sq ft" in _r["area"] else 0
