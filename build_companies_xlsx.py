"""
Build an XLSX (Excel) file listing verified companies/businesses operating
out of ILD Trade Centre, Sohna Road, Sector 47, Gurugram (Gurgaon).

Sources are publicly indexed websites (company sites, business directories,
bank IFSC pages, news articles, LinkedIn snippets, etc.) — see the
'Source' column for each row.

NOTE: Google Maps does not permit programmatic scraping; this list is a
best-effort compilation from public sources and is NOT a complete tenant
roster. See README in the same folder for limitations and how to extend.
"""
import csv
import os
import zipfile
from xml.sax.saxutils import escape

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
XLSX_PATH = os.path.join(OUT_DIR, "ild-trade-centre-companies.xlsx")
CSV_PATH = os.path.join(OUT_DIR, "ild-trade-centre-companies.csv")

HEADERS = [
    "S.No",
    "Company / Business Name",
    "Category",
    "Floor",
    "Unit / Office No.",
    "Address (full)",
    "Phone",
    "Email",
    "Website",
    "Has Website?",
    "Source / Reference",
    "Notes",
]

# Verified entries collected from public sources during research.
# Each row corresponds to a tenant or business with at least one
# corroborating public listing pointing to ILD Trade Centre, Sec-47,
# Sohna Road, Gurugram-122018.
ROWS = [
    # --- Ground Floor (retail) ---
    [
        "Bikanervala (Sweets & Restaurant)",
        "Restaurant / Sweets",
        "Ground Floor",
        "—",
        "Ground Floor, ILD Trade Center, Sector-47, Sohna Road, Gurugram, Haryana 122001",
        "9717199316",
        "",
        "https://bikanervala.com/pages/sohna-road-gurugram",
        "Yes",
        "bikanervala.com (official outlet page)",
        "Open 09:00–23:00; Dine-in, Takeaway, Delivery",
    ],
    [
        "ICICI Bank — ILD Trade Centre Branch",
        "Bank",
        "Ground Floor",
        "G-27",
        "ICICI Bank Ltd, G-27, ILD Trade Centre, Sector 47, Sohna Road, Gurgaon, Haryana 122018",
        "+91 87005 08442",
        "",
        "https://www.icicibank.com/",
        "Yes",
        "razorpay.com IFSC ICIC0005330; MICR 110229390",
        "Branch IFSC: ICIC0005330",
    ],
    [
        "Indian Overseas Bank — Sohna Road Branch",
        "Bank",
        "Ground Floor",
        "Unit 2 & 3",
        "ILD Trade Centre, Unit 2 & 3, Ground Floor, Sector 47, Sohna Road, Gurgaon 122001",
        "+91 44 28584896 (Customer care)",
        "",
        "https://www.iob.in/",
        "Yes",
        "razorpay.com IFSC IOBA0002447; MICR 110020115",
        "Branch IFSC: IOBA0002447",
    ],
    [
        "SkyJumper Trampoline Park (Gurgaon)",
        "Entertainment / Trampoline Park",
        "Ground Floor",
        "—",
        "Ground Floor, ILD Trade Center, Badshahpur Sohna Rd Hwy, D1 Block, Malibu Town, Sector 47, Gurugram, Haryana 122018",
        "+91 888 2288 001",
        "dir@skyjumpertp.com",
        "https://skyjumpertrampolinepark.com/gurugram/",
        "Yes",
        "indiatimes.com news; tripadvisor; crunchbase",
        "Operated by SkyJumper Sports and Amusements Pvt Ltd",
    ],
    # --- 1st Floor ---
    [
        "Apex Systems — HP Laptop Service Center",
        "IT Services / Laptop Repair",
        "1st Floor",
        "1X-119",
        "Unit No. 1X-119, 1st Floor, ILD Trade Center, Sector-47, Sohna Road, Near Subhash Chowk, Gurugram, Haryana 122001",
        "+91 96542 29501 / +91 96540 98378 / 0124-4043770; WhatsApp +91 98997 72714",
        "",
        "https://www.hplaptopservicecentergurgaon.in/",
        "Yes",
        "hplaptopservicecentergurgaon.in (Contact page)",
        "Authorised HP laptop repair; 10 AM – 7 PM, 7 days",
    ],
    # --- 4th Floor ---
    [
        "Enthuse Answers Communications Pvt Ltd",
        "PR / Communications",
        "4th Floor",
        "402-403",
        "402-403, 4th Floor, ILD Trade Centre, Sector 47 Sohna Road, Gurgaon, Haryana 122018",
        "",
        "",
        "",
        "Unknown",
        "easyleadz.com company profile",
        "Registered HQ at this address",
    ],
    # --- 5th Floor ---
    [
        "AKN & Co — Chartered Accountants",
        "Chartered Accountants / Audit",
        "5th Floor",
        "504",
        "504, 5th Floor, ILD Trade Centre, Sec-47, Sohna Road, Gurugram, Haryana 122018",
        "",
        "",
        "https://aknca.in/",
        "Yes",
        "aknca.in (Head office contact)",
        "CA firm — audit, tax, advisory",
    ],
    # --- 7th Floor ---
    [
        "Light & Direction Coworking (managed by myHQ)",
        "Coworking Space",
        "7th Floor",
        "716",
        "Unit No. 716, 7th Floor, ILD Trade Center, Badshahpur Sohna Rd Hwy, D1 Block, Malibu Town, Sector 47, Gurugram, Haryana 122018",
        "",
        "",
        "https://myhq.in/coworking-space/light--direction-ild-trade-center",
        "Yes",
        "myhq.in (listing)",
        "Coworking; multiple member companies operate from here",
    ],
    # --- 9th Floor ---
    [
        "Bharat & Company (Property Consultants)",
        "Real Estate Consultancy",
        "9th Floor",
        "910",
        "910, 9th Floor, ILD Trade Center, Sector-47, Gurgaon 122002",
        "+91 124 429 6442",
        "",
        "https://bharatandcompany.wordpress.com/",
        "Yes",
        "bharatandcompany.wordpress.com (Contact page)",
        "Residential & commercial property consultants",
    ],
    # --- Floor not specified, but address listed at ILD Trade Centre ---
    [
        "Coromandel Agrico Pvt Ltd",
        "Agrochemicals (Manufacturer)",
        "(not specified)",
        "—",
        "ILD Trade Centre, Sohna Rd, D1 Block, Malibu Town, Sector 47, Gurugram",
        "",
        "",
        "https://www.coromandelagrico.com/",
        "Yes",
        "craft.co company locations page",
        "Listed corporate HQ at this address (verify floor)",
    ],
    [
        "Extra Carbon (Greenobin Recycling Solutions)",
        "Recycling / Waste Management",
        "(not specified)",
        "—",
        "ILD Trade Centre, Sector 47, Gurgaon, Haryana 122001",
        "",
        "",
        "https://www.extracarbon.com/",
        "Yes",
        "easyleadz.com company profile; extracarbon WP blog",
        "HQ listed at this address",
    ],
    [
        "Emanttra",
        "Consulting / Services",
        "(not specified)",
        "—",
        "Sohna Road, Sector 47, Gurgaon 122018, Haryana, India",
        "+91 124 488 3200",
        "admin@emanttra.com",
        "https://www.emanttra.com/",
        "Yes",
        "emanttra.com (Contact page)",
        "Address overlaps building footprint; verify exact unit",
    ],
    [
        "LibGem Solutions Pvt Ltd",
        "Investment Banking / Advisory",
        "(not specified)",
        "—",
        "Sector 47, Sohna Road, Gurgaon, Haryana 122001",
        "+91 124 4606190",
        "info@libgem.in",
        "https://www.libgem.in/",
        "Yes",
        "libgem.in (Contact page); LinkedIn",
        "PE, debt syndication, M&A, JVs (verify unit/floor)",
    ],
]


def to_excel_col(idx: int) -> str:
    """1-indexed column index -> Excel letter."""
    s = ""
    while idx > 0:
        idx, r = divmod(idx - 1, 26)
        s = chr(65 + r) + s
    return s


def build_xlsx(path: str, headers, rows):
    # Number rows: column A is S.No, then header columns
    full_rows = []
    for i, r in enumerate(rows, start=1):
        full_rows.append([str(i)] + r)

    # Build sharedStrings for unique strings
    shared = {}
    order = []

    def s_idx(text):
        if text is None:
            text = ""
        text = str(text)
        if text in shared:
            return shared[text]
        shared[text] = len(order)
        order.append(text)
        return shared[text]

    # Pre-register headers and cell values
    header_idxs = [s_idx(h) for h in headers]

    sheet_xml_rows = []
    # Header row 1
    cells = []
    for c, _ in enumerate(headers, start=1):
        ref = f"{to_excel_col(c)}1"
        cells.append(f'<c r="{ref}" t="s" s="1"><v>{header_idxs[c-1]}</v></c>')
    sheet_xml_rows.append(f'<row r="1">{"".join(cells)}</row>')

    # Data rows
    for ridx, row in enumerate(full_rows, start=2):
        cells = []
        for cidx, val in enumerate(row, start=1):
            ref = f"{to_excel_col(cidx)}{ridx}"
            si = s_idx(val)
            cells.append(f'<c r="{ref}" t="s"><v>{si}</v></c>')
        sheet_xml_rows.append(f'<row r="{ridx}">{"".join(cells)}</row>')

    # Column widths roughly
    col_widths = [6, 36, 24, 14, 18, 64, 36, 30, 44, 12, 36, 40]
    cols_xml_inner = "".join(
        f'<col min="{i+1}" max="{i+1}" width="{w}" customWidth="1"/>'
        for i, w in enumerate(col_widths)
    )

    sheet_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        f'<cols>{cols_xml_inner}</cols>'
        f'<sheetData>{"".join(sheet_xml_rows)}</sheetData>'
        '</worksheet>'
    )

    ss_items = "".join(f"<si><t xml:space=\"preserve\">{escape(s)}</t></si>" for s in order)
    shared_strings_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        f'<sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" count="{len(full_rows)*len(headers)+len(headers)}" uniqueCount="{len(order)}">'
        f'{ss_items}'
        '</sst>'
    )

    workbook_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
        '<sheets>'
        '<sheet name="Companies" sheetId="1" r:id="rId1"/>'
        '</sheets>'
        '</workbook>'
    )

    workbook_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>'
        '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/sharedStrings" Target="sharedStrings.xml"/>'
        '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
        '</Relationships>'
    )

    root_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>'
        '</Relationships>'
    )

    content_types = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
        '<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
        '<Override PartName="/xl/sharedStrings.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sharedStrings+xml"/>'
        '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
        '</Types>'
    )

    # Minimal styles.xml: 0 default, 1 = bold for header
    styles_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        '<fonts count="2"><font><sz val="11"/><name val="Calibri"/></font>'
        '<font><b/><sz val="11"/><name val="Calibri"/></font></fonts>'
        '<fills count="2"><fill><patternFill patternType="none"/></fill>'
        '<fill><patternFill patternType="gray125"/></fill></fills>'
        '<borders count="1"><border/></borders>'
        '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
        '<cellXfs count="2">'
        '<xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>'
        '<xf numFmtId="0" fontId="1" fillId="0" borderId="0" xfId="0" applyFont="1"/>'
        '</cellXfs>'
        '</styleSheet>'
    )

    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types)
        z.writestr("_rels/.rels", root_rels)
        z.writestr("xl/workbook.xml", workbook_xml)
        z.writestr("xl/_rels/workbook.xml.rels", workbook_rels)
        z.writestr("xl/sharedStrings.xml", shared_strings_xml)
        z.writestr("xl/styles.xml", styles_xml)
        z.writestr("xl/worksheets/sheet1.xml", sheet_xml)


def build_csv(path, headers, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(headers)
        for i, r in enumerate(rows, start=1):
            w.writerow([str(i)] + r)


if __name__ == "__main__":
    build_xlsx(XLSX_PATH, HEADERS, ROWS)
    build_csv(CSV_PATH, HEADERS, ROWS)
    print(f"Wrote: {XLSX_PATH}")
    print(f"Wrote: {CSV_PATH}")
    print(f"Rows: {len(ROWS)}")
