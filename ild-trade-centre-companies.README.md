# Companies in ILD Trade Centre, Sector 47, Sohna Road, Gurugram

Files in this folder:
- `ild-trade-centre-companies.xlsx` — Excel spreadsheet (open in Excel / Google Sheets).
- `ild-trade-centre-companies.csv` — Same data as CSV (opens in Excel directly).
- `build_companies_xlsx.py` — Script that generates both files (re-runnable).

## What this is

A best-effort, **publicly sourced** list of companies / businesses confirmed to operate
out of **ILD Trade Centre, Badshahpur Sohna Road Highway, D1 Block, Malibu Town, Sector 47, Gurugram, Haryana 122018**.

For each company we have tried to capture:
- Company / business name
- Category (bank, restaurant, CA firm, etc.)
- Floor + unit/office number (where publicly disclosed)
- Full address as listed publicly
- Phone, email
- Website (and a "Has Website?" flag)
- Source URL or reference where the listing was found
- Notes

## What this is NOT

- **Not a complete tenant list.** ILD Trade Centre has a Ground + 1st floor of retail
  and offices on the 2nd – 9th floors. Many tenants do not publish their address online,
  or only publish it on Google Maps / JustDial / IndiaMart, which do not allow programmatic
  scraping from a sandboxed environment.
- **Not scraped from Google Maps.** Google Maps' Terms of Service prohibit scraping;
  the legitimate way to query their tenant data at scale is via the
  [Google Places API](https://developers.google.com/maps/documentation/places/web-service/overview)
  with an API key + billing account.

## How the data was gathered (sources used)

- Company official websites (e.g. `aknca.in`, `bikanervala.com`, `libgem.in`,
  `hplaptopservicecentergurgaon.in`, `bharatandcompany.wordpress.com`)
- Bank IFSC pages (`razorpay.com/ifsc-code/...`) for ICICI Bank G-27 and IOB Unit 2&3
- Coworking listing on `myhq.in` (Light & Direction, 7th Floor)
- News articles & event pages (e.g. SkyJumper Trampoline Park coverage on Times of India,
  Tripadvisor, Crunchbase, Thrillophilia)
- Company profile aggregators (`craft.co`, `easyleadz.com`) for HQ addresses

Every row's `Source / Reference` column links to where that data point was confirmed.

## How to extend this list to "the full building"

If you want a verified floor-by-floor roster, the practical options are:

1. **Google Places API** — Use a Place ID for ILD Trade Centre and `Nearby Search`
   filtered by a tight radius (≤ 50 m) and the `business_status=OPERATIONAL` flag.
   This returns up to ~60 places per query and is the legal, supported way to get
   tenant data at scale. You'll need:
   - A Google Cloud project with billing enabled
   - The Places API enabled
   - The Place ID for "ILD Trade Centre, Sector 47, Gurugram"
2. **JustDial / Sulekha listings** — Manually browse `justdial.com`'s building page
   for ILD Trade Centre and copy listings (their HTML is JS-rendered and bot-blocked
   from this sandbox).
3. **Site visit / building directory** — The lobby of a Grade-A office building usually
   has a tenant board listing every unit. A 30-minute visit captures everything Google
   doesn't see.
4. **MCA company-master search** — Filter active Indian companies on
   [MCA21](https://www.mca.gov.in/) by registered address pincode `122018` + the
   "ILD Trade Centre" string. This finds private limited companies registered there.

## Editing or rebuilding the spreadsheet

```bash
# Edit the ROWS list in build_companies_xlsx.py, then:
python build_companies_xlsx.py
```

Both the XLSX and the CSV will be regenerated.
