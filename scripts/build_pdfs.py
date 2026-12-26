#!/usr/bin/env python3
"""Build the three sample PDFs for the PGS Condition Examples site."""

from __future__ import annotations

from datetime import date, timedelta
from pathlib import Path

from reportlab.lib.colors import Color, HexColor, white, black
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
PDF_DIR = ROOT / "pdfs"
LOGO = ROOT / "assets" / "pgs-logo-blue.png"

NAVY = HexColor("#1B365D")
SAGE = HexColor("#7A9A7E")
SAGE_DARK = HexColor("#5E7D62")
CREAM = HexColor("#F6F4EF")
LINE = HexColor("#D5D8DE")
MUTED = HexColor("#5B6573")
RED = HexColor("#9B2C2C")
LIGHT_NAVY = HexColor("#E8EEF5")
LIGHT_SAGE = HexColor("#E7F0E8")
WATERMARK = Color(0.608, 0.173, 0.173, alpha=0.12)


def draw_watermark(c: canvas.Canvas, width: float, height: float) -> None:
    c.saveState()
    c.setFillColor(WATERMARK)
    c.setFont("Times-Bold", 54)
    c.translate(width / 2, height / 2)
    c.rotate(32)
    c.drawCentredString(0, 0, "EXAMPLE DATA")
    c.restoreState()


def header_bar(c: canvas.Canvas, width: float, height: float, title: str, subtitle: str) -> None:
    c.setFillColor(NAVY)
    c.rect(0, height - 58, width, 58, fill=1, stroke=0)
    c.setFillColor(SAGE)
    c.rect(0, height - 64, width, 6, fill=1, stroke=0)
    c.setFillColor(white)
    c.roundRect(24, height - 52, 128, 40, 4, fill=1, stroke=0)
    if LOGO.exists():
        c.drawImage(str(LOGO), 30, height - 48, width=116, height=32, mask="auto", preserveAspectRatio=True)
    c.setFillColor(white)
    c.setFont("Times-Bold", 12)
    c.drawRightString(width - 28, height - 32, title)
    c.setFont("Times-Roman", 8)
    c.drawRightString(width - 28, height - 46, subtitle)


def footer(c: canvas.Canvas, width: float, page: int, pages: int, note: str) -> None:
    c.setFillColor(NAVY)
    c.rect(0, 0, width, 32, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Times-Roman", 8)
    c.drawString(28, 14, note)
    c.drawRightString(width - 28, 14, f"Page {page} of {pages}")


def money(value: float) -> str:
    sign = "-" if value < 0 else ""
    return f"{sign}${abs(value):,.2f}"


def build_bank_statement(path: Path) -> None:
    width, height = letter
    c = canvas.Canvas(str(path), pagesize=letter)
    c.setTitle("EXAMPLE DATA: Account Summary and Transaction History")
    c.setAuthor("PGS Home Loans, Inc.")

    start = date(2026, 10, 1)
    end = date(2026, 11, 29)
    opening = 18420.55
    rows = [
        (date(2026, 10, 1), "Opening balance", 0.00),
        (date(2026, 10, 2), "Payroll deposit EXAMPLE EMPLOYER", 3120.44),
        (date(2026, 10, 3), "Grocery Mart", -86.12),
        (date(2026, 10, 5), "Electric utility", -142.67),
        (date(2026, 10, 7), "Transfer to savings", -400.00),
        (date(2026, 10, 9), "Gas station", -48.20),
        (date(2026, 10, 12), "Phone bill", -95.00),
        (date(2026, 10, 15), "Payroll deposit EXAMPLE EMPLOYER", 3120.44),
        (date(2026, 10, 16), "Rent payment", -2450.00),
        (date(2026, 10, 18), "Grocery Mart", -102.38),
        (date(2026, 10, 21), "Car insurance", -168.50),
        (date(2026, 10, 24), "Coffee shop", -6.45),
        (date(2026, 10, 28), "Payroll deposit EXAMPLE EMPLOYER", 3120.44),
        (date(2026, 10, 30), "Internet bill", -79.99),
        (date(2026, 11, 2), "Grocery Mart", -91.04),
        (date(2026, 11, 4), "Electric utility", -138.22),
        (date(2026, 11, 6), "Transfer to savings", -400.00),
        (date(2026, 11, 8), "Gas station", -51.10),
        (date(2026, 11, 12), "Phone bill", -95.00),
        (date(2026, 11, 13), "Payroll deposit EXAMPLE EMPLOYER", 3120.44),
        (date(2026, 11, 16), "Rent payment", -2450.00),
        (date(2026, 11, 18), "Grocery Mart", -110.76),
        (date(2026, 11, 21), "Car insurance", -168.50),
        (date(2026, 11, 25), "Payroll deposit EXAMPLE EMPLOYER", 3120.44),
        (date(2026, 11, 27), "Internet bill", -79.99),
        (date(2026, 11, 29), "Grocery Mart", -88.41),
    ]

    balance = opening
    ledger = []
    for day, desc, amount in rows:
        if desc != "Opening balance":
            balance += amount
        ledger.append((day, desc, amount, balance))

    deposits = sum(a for _, _, a, _ in ledger if a > 0)
    withdrawals = sum(a for _, _, a, _ in ledger if a < 0)
    closing = ledger[-1][3]

    def page_one() -> None:
        draw_watermark(c, width, height)
        header_bar(
            c,
            width,
            height,
            "EXAMPLE DATA",
            "Not a real bank statement",
        )
        y = height - 92
        c.setFillColor(NAVY)
        c.setFont("Times-Bold", 16)
        c.drawString(36, y, "EXAMPLE COMMUNITY BANK")
        c.setFillColor(MUTED)
        c.setFont("Times-Roman", 9)
        c.drawString(36, y - 16, "Sample account summary and transaction history")
        c.setFillColor(RED)
        c.setFont("Times-Bold", 9)
        c.drawRightString(width - 36, y, "FOR TRAINING USE ONLY")

        y -= 42
        c.setFillColor(LIGHT_NAVY)
        c.roundRect(36, y - 78, width - 72, 92, 6, fill=1, stroke=0)
        c.setFillColor(NAVY)
        c.setFont("Times-Bold", 10)
        c.drawString(48, y, "Account summary")
        c.setFont("Times-Roman", 9)
        info = [
            ("Account holder", "ALEX R. SAMPLE"),
            ("Account type", "Everyday Checking"),
            ("Account number", "XXXXXX4821  (last 4 digits: 4821)"),
            ("Statement period", f"{start.strftime('%B %d, %Y')} to {end.strftime('%B %d, %Y')}  (60 days)"),
        ]
        yy = y - 16
        for label, value in info:
            c.setFillColor(MUTED)
            c.drawString(48, yy, label)
            c.setFillColor(NAVY)
            c.drawString(170, yy, value)
            yy -= 14

        y -= 108
        boxes = [
            ("Opening balance", money(opening)),
            ("Deposits", money(deposits)),
            ("Withdrawals", money(withdrawals)),
            ("Closing balance", money(closing)),
        ]
        box_w = (width - 72 - 18) / 4
        for i, (label, value) in enumerate(boxes):
            x = 36 + i * (box_w + 6)
            c.setFillColor(LIGHT_SAGE if i == 3 else CREAM)
            c.roundRect(x, y - 42, box_w, 50, 5, fill=1, stroke=0)
            c.setFillColor(MUTED)
            c.setFont("Times-Roman", 8)
            c.drawString(x + 8, y - 4, label)
            c.setFillColor(NAVY)
            c.setFont("Times-Bold", 11)
            c.drawString(x + 8, y - 24, value)

        y -= 70
        c.setFillColor(NAVY)
        c.setFont("Times-Bold", 11)
        c.drawString(36, y, "What this sample is meant to show")
        c.setFillColor(black)
        c.setFont("Times-Roman", 9)
        notes = [
            "The account holder name is printed on the page.",
            "The last 4 digits of the account number are visible (4821).",
            "The history covers 60 days, from October 1 through November 29.",
            "Each line shows a running balance after the transaction.",
            "This file is example data. It is not a real person's bank record.",
        ]
        yy = y - 16
        for note in notes:
            c.drawString(48, yy, f"-  {note}")
            yy -= 13

        y = yy - 10
        draw_table_header(c, y)
        y -= 18
        first_chunk = ledger[:12]
        for row in first_chunk:
            y = draw_table_row(c, y, row)
        footer(c, width, 1, 2, "PGS Home Loans  |  EXAMPLE DATA  |  Company NMLS #1665909")
        c.showPage()

    def page_two() -> None:
        draw_watermark(c, width, height)
        header_bar(
            c,
            width,
            height,
            "EXAMPLE DATA",
            "Transaction history continued",
        )
        y = height - 92
        c.setFillColor(NAVY)
        c.setFont("Times-Bold", 12)
        c.drawString(36, y, "Transaction history, continued")
        c.setFillColor(MUTED)
        c.setFont("Times-Roman", 9)
        c.drawString(36, y - 14, "Account holder: ALEX R. SAMPLE    Account: XXXXXX4821    Period: 60 days")
        y -= 36
        draw_table_header(c, y)
        y -= 18
        for row in ledger[12:]:
            y = draw_table_row(c, y, row)

        y -= 24
        c.setFillColor(LIGHT_NAVY)
        c.roundRect(36, y - 52, width - 72, 64, 6, fill=1, stroke=0)
        c.setFillColor(NAVY)
        c.setFont("Times-Bold", 10)
        c.drawString(48, y - 4, "Closing summary")
        c.setFont("Times-Roman", 9)
        c.drawString(48, y - 20, f"Ending balance on {end.strftime('%B %d, %Y')}:  {money(closing)}")
        c.drawString(48, y - 34, "All pages of this sample are included. Page 1 and page 2 belong together.")
        footer(c, width, 2, 2, "PGS Home Loans  |  EXAMPLE DATA  |  Company NMLS #1665909")
        c.showPage()

    page_one()
    page_two()
    c.save()


def draw_table_header(c: canvas.Canvas, y: float) -> None:
    c.setFillColor(NAVY)
    c.rect(36, y - 6, 540, 18, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Times-Bold", 8)
    c.drawString(42, y, "Date")
    c.drawString(110, y, "Description")
    c.drawRightString(400, y, "Amount")
    c.drawRightString(566, y, "Running balance")


def draw_table_row(c: canvas.Canvas, y: float, row: tuple) -> float:
    day, desc, amount, balance = row
    c.setFillColor(CREAM if int(day.day) % 2 == 0 else white)
    c.rect(36, y - 5, 540, 16, fill=1, stroke=0)
    c.setFillColor(black)
    c.setFont("Times-Roman", 8)
    c.drawString(42, y, day.strftime("%m/%d/%Y"))
    c.drawString(110, y, desc[:48])
    if desc == "Opening balance":
        c.drawRightString(400, y, "")
    else:
        c.drawRightString(400, y, money(amount))
    c.drawRightString(566, y, money(balance))
    return y - 16


def build_1120s(path: Path) -> None:
    width, height = letter
    c = canvas.Canvas(str(path), pagesize=letter)
    c.setTitle("EXAMPLE DATA: Sample Form 1120S")
    c.setAuthor("PGS Home Loans, Inc.")

    def page_one() -> None:
        draw_watermark(c, width, height)
        header_bar(c, width, height, "EXAMPLE DATA", "Not a real tax return")
        y = height - 88
        c.setStrokeColor(NAVY)
        c.setLineWidth(1.5)
        c.rect(28, 44, width - 56, height - 120, fill=0, stroke=1)
        c.setFillColor(NAVY)
        c.setFont("Times-Bold", 11)
        c.drawString(40, y, "Form 1120S")
        c.setFont("Times-Roman", 9)
        c.drawString(110, y, "U.S. Income Tax Return for an S Corporation")
        c.setFillColor(RED)
        c.setFont("Times-Bold", 9)
        c.drawRightString(width - 40, y, "SAMPLE ONLY")
        y -= 14
        c.setFillColor(MUTED)
        c.setFont("Times-Roman", 8)
        c.drawString(40, y, "Tax year 2025  |  This sample is for training. It is not an IRS form and not a real filing.")

        y -= 28
        fields = [
            ("Name of S corporation", "SAMPLE OAK STREET DESIGN INC"),
            ("Employer identification number", "XX-XXX6789  (last 4: 6789)"),
            ("Business address", "100 Example Avenue, Sample City, CA 90000"),
            ("Date incorporated", "March 12, 2018"),
            ("Total assets", "$412,880"),
            ("Owner / shareholder", "ALEX R. SAMPLE  (100%)"),
        ]
        for label, value in fields:
            c.setFillColor(LIGHT_NAVY)
            c.rect(40, y - 6, width - 80, 18, fill=1, stroke=0)
            c.setFillColor(MUTED)
            c.setFont("Times-Roman", 8)
            c.drawString(46, y, label)
            c.setFillColor(NAVY)
            c.setFont("Times-Bold", 9)
            c.drawString(210, y, value)
            y -= 22

        y -= 8
        c.setFillColor(NAVY)
        c.setFont("Times-Bold", 10)
        c.drawString(40, y, "Income and deductions (sample figures)")
        y -= 8
        lines = [
            ("1a", "Gross receipts or sales", "$486,200"),
            ("2", "Cost of goods sold", "$171,440"),
            ("3", "Gross profit", "$314,760"),
            ("6", "Total income", "$314,760"),
            ("7", "Compensation of officers", "$96,000"),
            ("8", "Salaries and wages", "$82,500"),
            ("12", "Taxes and licenses", "$11,240"),
            ("20", "Total deductions", "$248,910"),
            ("21", "Ordinary business income (loss)", "$65,850"),
        ]
        for num, label, value in lines:
            y -= 16
            c.setFillColor(black)
            c.setFont("Times-Roman", 9)
            c.drawString(46, y, num)
            c.drawString(72, y, label)
            c.drawRightString(width - 48, y, value)
            c.setStrokeColor(LINE)
            c.setLineWidth(0.4)
            c.line(46, y - 3, width - 48, y - 3)

        y -= 28
        c.setFillColor(LIGHT_SAGE)
        c.roundRect(40, y - 58, width - 80, 70, 5, fill=1, stroke=0)
        c.setFillColor(NAVY)
        c.setFont("Times-Bold", 9)
        c.drawString(52, y - 4, "Sign here (sample)")
        c.setFont("Times-Roman", 8)
        c.setFillColor(black)
        c.drawString(52, y - 20, "Under penalties of perjury, the officer signing this sample declares that it is example data only.")
        c.drawString(52, y - 36, "Signature of officer:  /s/ Alex R. Sample          Title: President          Date: 03/10/2026")
        c.drawString(52, y - 50, "Paid preparer: SAMPLE TAX GROUP  |  The real return you send must be signed.")
        footer(c, width, 1, 2, "PGS Home Loans  |  EXAMPLE DATA  |  Form 1120S sample")
        c.showPage()

    def page_two() -> None:
        draw_watermark(c, width, height)
        header_bar(c, width, height, "EXAMPLE DATA", "Schedule K and Schedule K-1 sample")
        y = height - 90
        c.setFillColor(NAVY)
        c.setFont("Times-Bold", 12)
        c.drawString(36, y, "Schedule K. Shareholders' Pro Rata Share Items (sample)")
        c.setFillColor(MUTED)
        c.setFont("Times-Roman", 8)
        c.drawString(36, y - 14, "SAMPLE OAK STREET DESIGN INC  |  EIN last 4: 6789  |  Tax year 2025")

        y -= 40
        items = [
            ("1", "Ordinary business income (loss)", "$65,850"),
            ("2", "Net rental real estate income (loss)", "$0"),
            ("4", "Interest income", "$420"),
            ("5", "Ordinary dividends", "$0"),
            ("12a", "Charitable contributions", "$1,200"),
            ("16d", "Distributions", "$40,000"),
            ("17", "Other information: business activity code", "541410"),
        ]
        c.setFillColor(NAVY)
        c.rect(36, y - 4, 540, 18, fill=1, stroke=0)
        c.setFillColor(white)
        c.setFont("Times-Bold", 8)
        c.drawString(44, y, "Line")
        c.drawString(90, y, "Item")
        c.drawRightString(560, y, "Amount")
        for num, label, value in items:
            y -= 18
            c.setFillColor(black)
            c.setFont("Times-Roman", 9)
            c.drawString(44, y, num)
            c.drawString(90, y, label)
            c.drawRightString(560, y, value)

        y -= 36
        c.setFillColor(NAVY)
        c.setFont("Times-Bold", 12)
        c.drawString(36, y, "Schedule K-1 (Form 1120S) sample")
        y -= 16
        c.setFillColor(black)
        c.setFont("Times-Roman", 9)
        k1 = [
            "Shareholder: ALEX R. SAMPLE",
            "Shareholder identifying number: XXX-XX-4821",
            "Ownership: 100%",
            "Ordinary business income: $65,850",
            "Distributions: $40,000",
            "This K-1 is part of the sample return. A real file needs every K-1.",
        ]
        for line in k1:
            c.drawString(48, y, f"-  {line}")
            y -= 14

        y -= 16
        c.setFillColor(LIGHT_NAVY)
        c.roundRect(36, y - 78, width - 72, 90, 6, fill=1, stroke=0)
        c.setFillColor(NAVY)
        c.setFont("Times-Bold", 10)
        c.drawString(48, y - 4, "What the underwriter needs from a real 1120S")
        c.setFillColor(black)
        c.setFont("Times-Roman", 9)
        needs = [
            "The full Form 1120S, all pages, not just page 1.",
            "All schedules, including Schedule K and every Schedule K-1.",
            "A signed copy. An unsigned draft will not clear the condition.",
            "This PDF is example data with fictional business and owner details.",
        ]
        yy = y - 20
        for item in needs:
            c.drawString(48, yy, f"-  {item}")
            yy -= 14

        footer(c, width, 2, 2, "PGS Home Loans  |  EXAMPLE DATA  |  Form 1120S sample")
        c.showPage()

    page_one()
    page_two()
    c.save()


def checkbox(c: canvas.Canvas, name: str, x: float, y: float, label: str, label_width: float = 230) -> None:
    c.acroForm.checkbox(
        name=name,
        x=x,
        y=y,
        size=11,
        buttonStyle="check",
        borderColor=NAVY,
        fillColor=white,
        textColor=NAVY,
        borderWidth=1,
        forceBorder=True,
    )
    c.setFillColor(black)
    c.setFont("Times-Roman", 8)
    c.drawString(x + 15, y + 2, label)


def text_field(c: canvas.Canvas, name: str, x: float, y: float, w: float, h: float = 14) -> None:
    c.acroForm.textfield(
        name=name,
        x=x,
        y=y,
        width=w,
        height=h,
        borderWidth=0.8,
        borderColor=NAVY,
        fillColor=HexColor("#F8FBFF"),
        textColor=black,
        forceBorder=True,
        fontSize=9,
    )


def build_vesting_form(path: Path) -> None:
    width, height = letter
    c = canvas.Canvas(str(path), pagesize=letter)
    c.setTitle("PGS Home Loans Title Vesting Form and Vesting Information Sheet")
    c.setAuthor("PGS Home Loans, Inc.")
    c.setSubject("Fillable title vesting form for borrowers")

    # Page 1
    header_bar(c, width, height, "Title Vesting Form", "PGS Home Loans, Inc.  |  NMLS #1665909")
    y = height - 84
    c.setFillColor(NAVY)
    c.setFont("Times-Bold", 14)
    c.drawString(32, y, "VESTING FORM")
    c.setFillColor(MUTED)
    c.setFont("Times-Roman", 8)
    c.drawString(32, y - 13, "Please use one form for each individual, husband and wife, or domestic partnership.")

    y -= 36
    c.setFillColor(NAVY)
    c.setFont("Times-Bold", 9)
    c.drawString(32, y, "To:")
    text_field(c, "to", 52, y - 4, 200)
    c.drawString(268, y, "Date:")
    text_field(c, "date", 298, y - 4, 100)
    c.drawString(414, y, "Escrow No.:")
    text_field(c, "escrow_no", 478, y - 4, 100)

    y -= 28
    c.setFillColor(black)
    c.setFont("Times-Roman", 8)
    intro = (
        "Escrow holder is hereby instructed by the undersigned that title to the property "
        "in this escrow is to be vested as follows:"
    )
    c.drawString(32, y, intro)

    y -= 22
    c.setFillColor(NAVY)
    c.setFont("Times-Bold", 9)
    c.drawString(32, y, "1. Your name(s)")
    c.setFillColor(MUTED)
    c.setFont("Times-Roman", 7.5)
    c.drawString(
        32,
        y - 12,
        "Print exactly how you wish to hold title. This must match your photo ID, because that is how you will sign.",
    )
    c.drawString(32, y - 22, "If you will hold title in a trust, please also send a copy of your trust or trust certification.")
    text_field(c, "vesting_names", 32, y - 44, width - 64, 16)

    y -= 68
    c.setFillColor(NAVY)
    c.setFont("Times-Bold", 9)
    c.drawString(32, y, "2. Please indicate one marital or title status")

    statuses_left = [
        ("status_hw", "Husband and wife"),
        ("status_dp", "Domestic partners (California property only)"),
        ("status_mm_sep", "A married man as his sole and separate property **"),
        ("status_mw_sep", "A married woman as her sole and separate property **"),
        ("status_dp_sep", "Domestic partner as their sole and separate property **"),
        ("status_sm", "A single man (never been married)"),
    ]
    statuses_right = [
        ("status_sw", "A single woman (never been married)"),
        ("status_um", "An unmarried man (divorced, final filed)"),
        ("status_uw", "An unmarried woman (divorced, final filed)"),
        ("status_widower", "A widower"),
        ("status_widow", "A widow"),
    ]
    yy = y - 18
    for name, label in statuses_left:
        checkbox(c, name, 36, yy, label, 250)
        yy -= 16
    yy = y - 18
    for name, label in statuses_right:
        checkbox(c, name, 320, yy, label, 250)
        yy -= 16

    y = y - 18 - (len(statuses_left) * 16) - 10
    c.setFillColor(NAVY)
    c.setFont("Times-Bold", 9)
    c.drawString(32, y, "3. Spouse or partner name, if you are taking title alone while married or partnered")
    c.setFillColor(black)
    c.setFont("Times-Roman", 7.5)
    c.drawString(
        32,
        y - 12,
        "If your vesting will show as sole and separate property, print your spouse or domestic partner's name here.",
    )
    text_field(c, "spouse_partner_name", 32, y - 32, width - 64, 16)

    y -= 54
    c.setFillColor(NAVY)
    c.setFont("Times-Bold", 9)
    c.drawString(32, y, "4. If two or more people are taking title together, check one")
    joint = [
        ("joint_cp_ros", "As community property with right of survivorship"),
        ("joint_jt", "As joint tenants"),
        ("joint_cp", "As community property"),
        ("joint_tic", "As tenants in common ***"),
    ]
    yy = y - 18
    for i, (name, label) in enumerate(joint):
        x = 36 if i < 2 else 320
        yb = yy if i % 2 == 0 else yy - 16
        checkbox(c, name, x, yb, label)

    y = yy - 40
    c.setFillColor(NAVY)
    c.setFont("Times-Bold", 9)
    c.drawString(32, y, "5. If title is held as tenants in common, list each person's percent (must total 100%)")
    y -= 18
    c.setFont("Times-Roman", 8)
    c.setFillColor(black)
    for i, label in enumerate(["Person 1 name", "Person 2 name", "Person 3 name", "Person 4 name"]):
        x = 32 + (i % 2) * 290
        row_y = y - (i // 2) * 22
        c.drawString(x, row_y + 4, label)
        text_field(c, f"tic_name_{i+1}", x + 78, row_y, 130, 14)
        c.drawString(x + 214, row_y + 4, "%")
        text_field(c, f"tic_pct_{i+1}", x + 226, row_y, 40, 14)

    y -= 58
    c.setFillColor(MUTED)
    c.setFont("Times-Roman", 8)
    c.drawString(32, y, "If you have questions about which vesting option is best, check with the escrow officer, an attorney, or a CPA.")

    y -= 28
    c.setFillColor(NAVY)
    c.setFont("Times-Bold", 9)
    c.drawString(32, y, "Signature")
    text_field(c, "signature_name", 32, y - 22, 250, 16)
    c.setFillColor(MUTED)
    c.setFont("Times-Roman", 7.5)
    c.drawString(32, y - 34, "Printed name")
    text_field(c, "signature_date", 300, y - 22, 120, 16)
    c.drawString(300, y - 34, "Date")
    text_field(c, "signature_phone", 440, y - 22, 138, 16)
    c.drawString(440, y - 34, "Phone")

    footer(c, width, 1, 2, "PGS Home Loans, Inc.  |  Fillable Title Vesting Form  |  Josh Jelsing NMLS #296707")
    c.showPage()

    # Page 2: California ways of holding title
    header_bar(c, width, height, "Vesting Information Sheet", "California ways of holding title")
    y = height - 84
    c.setFillColor(NAVY)
    c.setFont("Times-Bold", 13)
    c.drawString(28, y, "VESTING INFORMATION SHEET")
    c.setFillColor(black)
    c.setFont("Times-Roman", 8)
    y -= 14
    c.drawString(28, y, "This page is for information only. For advice on how you should hold title, talk with an attorney or CPA.")

    headers = [
        "Topic",
        "Tenancy in common",
        "Joint tenancy",
        "Community property",
        "Community property with right of survivorship",
    ]
    rows = [
        [
            "Parties",
            "Any number of persons. Can be husband and wife, or domestic partners in California.",
            "Any number of persons. Can be husband and wife, or domestic partners in California.",
            "Only husband and wife, and domestic partners in California after Jan 1, 2005.",
            "Husband and wife when the interest is created on or after July 1, 2001, and domestic partners in CA after Jan 1, 2005.",
        ],
        [
            "Division",
            "Ownership can be divided into any number of interests, equal or unequal.",
            "Ownership interests cannot be divided.",
            "Ownership interests are equal.",
            "Ownership interests are equal.",
        ],
        [
            "Title",
            "Each co-owner has a separate legal title to an undivided interest.",
            "There is only one title to the whole property.",
            "Title is in the community, similar to a partnership.",
            "Title is in the community, similar to a partnership.",
        ],
        [
            "Possession",
            "Equal right of possession.",
            "Equal right of possession.",
            "Equal right of possession.",
            "Equal right of possession.",
        ],
        [
            "Conveyance",
            "Each co-owner may convey that interest separately.",
            "A conveyance by one co-owner without the others breaks the joint tenancy.",
            "Both co-owners must join in a conveyance of real property.",
            "Both co-owners must join in a conveyance of real property.",
        ],
        [
            "Death",
            "On death, the interest passes by will or to heirs. There is no survivorship right.",
            "On death, the interest ends and cannot be willed. The survivor owns the property.",
            "On death, half goes to the survivor. Up to half goes by will or succession.",
            "On death, the decedent's interest ends and cannot be willed. The survivor owns the property.",
        ],
        [
            "Creditors",
            "A co-owner's interest may be sold to satisfy that owner's creditor.",
            "A co-owner's interest may be sold to satisfy a creditor. Joint tenancy is broken.",
            "A co-owner's interest cannot be seized and sold separately. The whole property may be sold, depending on the debt.",
            "A co-owner's interest cannot be seized and sold separately. The whole property may be sold, depending on the debt.",
        ],
        [
            "Presumption",
            "Favored in doubtful cases, except for husband and wife.",
            "Must be expressly stated and properly formed.",
            "Strong presumption that property acquired by spouses or domestic partners is community.",
            "Strong presumption that property acquired by spouses or domestic partners is community.",
        ],
    ]

    col_w = [70, 116, 116, 122, 128]
    table_x = 28
    y -= 20
    row_h_header = 36
    x = table_x
    c.setFillColor(NAVY)
    c.rect(table_x, y - row_h_header + 12, sum(col_w), row_h_header, fill=1, stroke=0)
    for i, head in enumerate(headers):
        draw_wrapped(c, head, x + 4, y + 4, col_w[i] - 8, 8.5, "Times-Bold", 7, white)
        x += col_w[i]
    y = y - row_h_header + 12

    for r_i, row in enumerate(rows):
        heights = []
        for i, cell in enumerate(row):
            heights.append(wrapped_height(cell, col_w[i] - 8, 8.2))
        rh = max(32, max(heights) + 10)
        bg = CREAM if r_i % 2 == 0 else white
        c.setFillColor(bg)
        c.rect(table_x, y - rh, sum(col_w), rh, fill=1, stroke=0)
        c.setStrokeColor(LINE)
        c.setLineWidth(0.4)
        c.rect(table_x, y - rh, sum(col_w), rh, fill=0, stroke=1)
        x = table_x
        for i, cell in enumerate(row):
            font = "Times-Bold" if i == 0 else "Times-Roman"
            color = NAVY if i == 0 else black
            draw_wrapped(c, cell, x + 4, y - 11, col_w[i] - 8, 8.2, font, 7, color)
            x += col_w[i]
        y -= rh

    y -= 16
    c.setFillColor(NAVY)
    c.setFont("Times-Bold", 8)
    c.drawString(28, y, "Please note")
    c.setFillColor(black)
    c.setFont("Times-Roman", 7.5)
    y -= 12
    notes = [
        "This sheet is provided for informational purposes only.",
        "Specific questions for a real property transaction should go to your attorney or CPA.",
        "PGS Home Loans, Inc.  |  Company NMLS #1665909  |  Josh Jelsing NMLS #296707  |  josh@pgshomeloans.com",
    ]
    for note in notes:
        c.drawString(28, y, note)
        y -= 11

    footer(c, width, 2, 2, "PGS Home Loans, Inc.  |  Vesting Information Sheet  |  Equal Housing Opportunity")
    c.save()


def wrapped_height(text: str, width: float, leading: float) -> float:
    words = text.split()
    lines = 1
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if pdfmetrics.stringWidth(trial, "Times-Roman", 7) <= width:
            current = trial
        else:
            lines += 1
            current = word
    return lines * leading


def draw_wrapped(
    c: canvas.Canvas,
    text: str,
    x: float,
    y: float,
    width: float,
    leading: float,
    font: str,
    size: float,
    color,
) -> None:
    c.setFillColor(color)
    c.setFont(font, size)
    words = text.split()
    current = ""
    yy = y
    for word in words:
        trial = word if not current else current + " " + word
        if pdfmetrics.stringWidth(trial, font, size) <= width:
            current = trial
        else:
            c.drawString(x, yy, current)
            yy -= leading
            current = word
    if current:
        c.drawString(x, yy, current)


def main() -> None:
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    bank = PDF_DIR / "example-account-summary-transaction-history.pdf"
    tax = PDF_DIR / "example-form-1120s.pdf"
    vesting = PDF_DIR / "pgs-title-vesting-form.pdf"
    build_bank_statement(bank)
    build_1120s(tax)
    print(f"Wrote {bank}")
    print(f"Wrote {tax}")
    print(
        "Skipped vesting PDF rebuild. The site uses the Josh-approved fillable file at "
        f"{vesting}."
    )


if __name__ == "__main__":
    main()
