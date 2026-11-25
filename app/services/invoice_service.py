from datetime import datetime
from io import BytesIO
from html import escape
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import Image, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

LOGO_PATH = Path(__file__).resolve().parents[1] / 'static' / 'logo' / 'bhavani-seeds.jpg'
BRAND = colors.HexColor('#1F6F43')
DARK = colors.HexColor('#1B2430')
MUTED = colors.HexColor('#5B6770')
LIGHT = colors.HexColor('#F3F7F5')
LINE = colors.HexColor('#D8E2DC')
WHITE = colors.white

STYLE_BRAND = ParagraphStyle(
    'InvoiceBrand', fontName='Helvetica-Bold', fontSize=18, leading=22,
    textColor=BRAND, spaceAfter=2,
)
STYLE_TAGLINE = ParagraphStyle(
    'InvoiceTagline', fontName='Helvetica', fontSize=9, leading=12,
    textColor=DARK,
)
STYLE_SUBTAGLINE = ParagraphStyle(
    'InvoiceSubtagline', fontName='Helvetica', fontSize=7.5, leading=10,
    textColor=MUTED,
)
STYLE_TITLE = ParagraphStyle(
    'InvoiceTitle', fontName='Helvetica-Bold', fontSize=17, leading=20,
    textColor=DARK, alignment=TA_RIGHT,
)
STYLE_REPORT_TITLE = ParagraphStyle(
    'ReportTitle', fontName='Helvetica-Bold', fontSize=13, leading=16,
    textColor=DARK, alignment=TA_RIGHT,
)
STYLE_HEADER_META = ParagraphStyle(
    'InvoiceHeaderMeta', fontName='Helvetica', fontSize=8.5, leading=13,
    textColor=MUTED, alignment=TA_RIGHT,
)
STYLE_SECTION = ParagraphStyle(
    'InvoiceSection', fontName='Helvetica-Bold', fontSize=8, leading=11,
    textColor=BRAND, spaceAfter=3,
)
STYLE_BODY = ParagraphStyle(
    'InvoiceBody', fontName='Helvetica', fontSize=8.5, leading=12.5,
    textColor=DARK,
)
STYLE_TABLE_HEAD = ParagraphStyle(
    'InvoiceTableHead', fontName='Helvetica-Bold', fontSize=8, leading=10,
    textColor=WHITE,
)
STYLE_TABLE_BODY = ParagraphStyle(
    'InvoiceTableBody', fontName='Helvetica', fontSize=8, leading=10.5,
    textColor=DARK,
)
STYLE_TOTAL_LABEL = ParagraphStyle(
    'InvoiceTotalLabel', fontName='Helvetica', fontSize=8.5, leading=12,
    textColor=DARK,
)
STYLE_TOTAL_VALUE = ParagraphStyle(
    'InvoiceTotalValue', fontName='Helvetica-Bold', fontSize=8.5, leading=12,
    textColor=DARK, alignment=TA_RIGHT,
)
STYLE_GRAND_LABEL = ParagraphStyle(
    'InvoiceGrandLabel', fontName='Helvetica-Bold', fontSize=9.5, leading=13,
    textColor=WHITE,
)
STYLE_GRAND_VALUE = ParagraphStyle(
    'InvoiceGrandValue', fontName='Helvetica-Bold', fontSize=10, leading=13,
    textColor=WHITE, alignment=TA_RIGHT,
)
STYLE_THANK_YOU = ParagraphStyle(
    'InvoiceThankYou', fontName='Helvetica-Bold', fontSize=10, leading=14,
    textColor=BRAND,
)
STYLE_NOTE = ParagraphStyle(
    'InvoiceNote', fontName='Helvetica', fontSize=7.5, leading=11,
    textColor=MUTED,
)


def _money(value: float) -> str:
    return f'INR {float(value or 0):,.2f}'


def _date(value) -> str:
    if not value:
        return '-'
    return value.strftime('%d %b %Y, %H:%M')


def _short_date(value) -> str:
    if not value:
        return '-'
    return value.strftime('%Y-%m-%d')


def _customer_lines(sale) -> list[str]:
    customer = sale.customer
    lines = []
    lines.append(f'<b>{escape(customer.name if customer else (sale.customer_name or "Walk-in Customer"))}</b>')
    if customer and customer.company:
        lines.append(escape(customer.company))
    if customer and customer.address:
        lines.append(escape(customer.address))
    if customer and customer.phone:
        lines.append(f'Phone: {escape(customer.phone)}')
    if customer and customer.email:
        lines.append(f'Email: {escape(customer.email)}')
    if customer and customer.gst_number:
        lines.append(f'GSTIN: {escape(customer.gst_number)}')
    return lines


def _brand_block() -> Table:
    text_width = 87 * mm if LOGO_PATH.exists() else 105 * mm
    text_table = Table([
        [Paragraph('BHAVANI AGRO', STYLE_BRAND)],
        [Paragraph('Agricultural Retail Store', STYLE_TAGLINE)],
        [Paragraph('Seeds / Fertilizers / Crop Care', STYLE_SUBTAGLINE)],
    ], colWidths=[text_width])
    text_table.setStyle(TableStyle([
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
    ]))

    if not LOGO_PATH.exists():
        return text_table

    logo = Image(str(LOGO_PATH), width=16 * mm, height=16 * mm)
    table = Table([[logo, text_table]], colWidths=[18 * mm, text_width])
    table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (0, 0), 0),
        ('RIGHTPADDING', (0, 0), (0, 0), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
        ('LEFTPADDING', (1, 0), (1, 0), 0),
        ('RIGHTPADDING', (1, 0), (1, 0), 0),
    ]))
    return table


def _header_table(sale) -> Table:
    right = [
        Paragraph('INVOICE', STYLE_TITLE),
        Paragraph(f'No: <b>{escape(sale.invoice_number)}</b>', STYLE_HEADER_META),
        Paragraph(f'Date: {escape(_date(sale.created_at))}', STYLE_HEADER_META),
    ]
    left_table = _brand_block()
    right_table = Table([[item] for item in right], colWidths=[65 * mm])
    inner_style = TableStyle([
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
    ])
    left_table.setStyle(inner_style)
    right_table.setStyle(inner_style)

    table = Table([[left_table, right_table]], colWidths=[105 * mm, 65 * mm])
    table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
    ]))
    return table


def _accent_bar() -> Table:
    bar = Table([['']], colWidths=[170 * mm], rowHeights=[2.5 * mm])
    bar.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), BRAND),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
    ]))
    return bar


def _details_table(sale) -> Table:
    bill_to = [Paragraph('BILL TO', STYLE_SECTION), Paragraph('<br/>'.join(_customer_lines(sale)), STYLE_BODY)]
    invoice_details = [
        Paragraph('INVOICE DETAILS', STYLE_SECTION),
        Paragraph(
            '<br/>'.join([
                f'<b>Invoice No:</b> {escape(sale.invoice_number)}',
                f'<b>Invoice Date:</b> {escape(_date(sale.created_at))}',
                f'<b>Payment Method:</b> {escape(sale.payment_method or "-")}',
                f'<b>Status:</b> {escape(sale.status or "-")}',
            ]),
            STYLE_BODY,
        ),
    ]
    table = Table([[bill_to[0], invoice_details[0]], [bill_to[1], invoice_details[1]]], colWidths=[85 * mm, 85 * mm])
    table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('BACKGROUND', (0, 0), (-1, -1), LIGHT),
        ('BOX', (0, 0), (-1, -1), 0.5, LINE),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, LINE),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 7),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
    ]))
    return table


def _items_table(sale) -> Table:
    data = [[
        Paragraph('#', STYLE_TABLE_HEAD),
        Paragraph('PRODUCT', STYLE_TABLE_HEAD),
        Paragraph('SKU', STYLE_TABLE_HEAD),
        Paragraph('QTY', STYLE_TABLE_HEAD),
        Paragraph('RATE', STYLE_TABLE_HEAD),
        Paragraph('AMOUNT', STYLE_TABLE_HEAD),
    ]]
    items = list(sale.items)
    if items:
        for index, item in enumerate(items, 1):
            product = item.product
            data.append([
                str(index),
                Paragraph(escape(product.name if product else 'Product'), STYLE_TABLE_BODY),
                Paragraph(escape(product.sku if product else '-'), STYLE_TABLE_BODY),
                str(item.quantity),
                _money(item.unit_price),
                _money(item.total_price),
            ])
    else:
        data.append(['', Paragraph('No line items recorded.', STYLE_TABLE_BODY), '', '', '', ''])

    table = Table(data, colWidths=[10 * mm, 62 * mm, 32 * mm, 15 * mm, 25 * mm, 26 * mm], repeatRows=1)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), DARK),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('ALIGN', (0, 0), (0, -1), 'CENTER'),
        ('ALIGN', (3, 0), (-1, -1), 'RIGHT'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [WHITE, LIGHT]),
        ('GRID', (0, 0), (-1, -1), 0.4, LINE),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    return table


def _totals_table(sale) -> Table:
    subtotal = sum(float(item.total_price or 0) for item in sale.items)
    data = [
        [Paragraph('Subtotal', STYLE_TOTAL_LABEL), Paragraph(_money(subtotal), STYLE_TOTAL_VALUE)],
        [Paragraph('Discount', STYLE_TOTAL_LABEL), Paragraph(f'- {_money(sale.discount)}', STYLE_TOTAL_VALUE)],
        [Paragraph('GST', STYLE_TOTAL_LABEL), Paragraph(_money(sale.gst_amount), STYLE_TOTAL_VALUE)],
        [Paragraph('GRAND TOTAL', STYLE_GRAND_LABEL), Paragraph(_money(sale.total_amount), STYLE_GRAND_VALUE)],
    ]
    table = Table(data, colWidths=[35 * mm, 30 * mm])
    table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
        ('BACKGROUND', (0, -1), (-1, -1), BRAND),
        ('LINEABOVE', (0, 0), (-1, 0), 0.5, LINE),
        ('LINEBELOW', (0, -2), (-1, -2), 0.5, LINE),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    return table


def _page_footer(canvas, doc) -> None:
    canvas.saveState()
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.5)
    canvas.line(18 * mm, 14 * mm, A4[0] - 18 * mm, 14 * mm)
    canvas.setFillColor(MUTED)
    canvas.setFont('Helvetica', 7.5)
    canvas.drawString(18 * mm, 9 * mm, 'Computer-generated invoice - Bhavani Agro POS')
    canvas.drawRightString(A4[0] - 18 * mm, 9 * mm, f'Page {canvas.getPageNumber()}')
    canvas.restoreState()


def build_invoice_pdf(sale) -> BytesIO:
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=16 * mm,
        bottomMargin=20 * mm,
        title=f'Invoice {sale.invoice_number}',
        author='Bhavani Agro POS',
        subject='Sales invoice',
    )

    totals_wrapper = Table([[_totals_table(sale)]], colWidths=[170 * mm])
    totals_wrapper.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'RIGHT'),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
    ]))

    story = [
        _header_table(sale),
        Spacer(1, 4 * mm),
        _accent_bar(),
        Spacer(1, 6 * mm),
        _details_table(sale),
        Spacer(1, 6 * mm),
        _items_table(sale),
        Spacer(1, 3 * mm),
        totals_wrapper,
        Spacer(1, 10 * mm),
        Paragraph('Thank you for your business.', STYLE_THANK_YOU),
        Paragraph(
            'This is a computer-generated invoice from Bhavani Agro POS. '
            'Please quote the invoice number for any payment or service enquiry.',
            STYLE_NOTE,
        ),
    ]

    doc.build(story, onFirstPage=_page_footer, onLaterPages=_page_footer)
    buffer.seek(0)
    return buffer


def _report_header(sales: list) -> Table:
    left_table = _brand_block()
    right_table = Table([
        [Paragraph('RECENT TRANSACTIONS', STYLE_REPORT_TITLE)],
        [Paragraph(f'Generated: {escape(datetime.now().strftime("%d %b %Y, %H:%M"))}', STYLE_HEADER_META)],
        [Paragraph(f'Records: {len(sales)}', STYLE_HEADER_META)],
    ], colWidths=[65 * mm])
    inner_style = TableStyle([
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
    ])
    left_table.setStyle(inner_style)
    right_table.setStyle(inner_style)

    table = Table([[left_table, right_table]], colWidths=[105 * mm, 65 * mm])
    table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
    ]))
    return table


def _recent_sales_table(sales: list) -> Table:
    data = [[
        Paragraph('INVOICE', STYLE_TABLE_HEAD),
        Paragraph('CUSTOMER', STYLE_TABLE_HEAD),
        Paragraph('TOTAL', STYLE_TABLE_HEAD),
        Paragraph('GST', STYLE_TABLE_HEAD),
        Paragraph('PAYMENT', STYLE_TABLE_HEAD),
        Paragraph('DATE', STYLE_TABLE_HEAD),
    ]]

    if sales:
        for sale in sales:
            customer = sale.customer.name if sale.customer else (sale.customer_name or 'Walk-in')
            data.append([
                Paragraph(escape(sale.invoice_number), STYLE_TABLE_BODY),
                Paragraph(escape(customer), STYLE_TABLE_BODY),
                _money(sale.total_amount),
                _money(sale.gst_amount),
                Paragraph(escape(sale.payment_method or '-'), STYLE_TABLE_BODY),
                _short_date(sale.created_at),
            ])
    else:
        data.append(['', Paragraph('No sales recorded yet.', STYLE_TABLE_BODY), '', '', '', ''])

    table = Table(data, colWidths=[33 * mm, 45 * mm, 24 * mm, 21 * mm, 22 * mm, 25 * mm], repeatRows=1)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), DARK),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('ALIGN', (2, 0), (3, -1), 'RIGHT'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [WHITE, LIGHT]),
        ('GRID', (0, 0), (-1, -1), 0.4, LINE),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    return table


def _report_page_footer(canvas, doc) -> None:
    canvas.saveState()
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.5)
    canvas.line(18 * mm, 14 * mm, A4[0] - 18 * mm, 14 * mm)
    canvas.setFillColor(MUTED)
    canvas.setFont('Helvetica', 7.5)
    canvas.drawString(18 * mm, 9 * mm, 'Recent Transactions Report - Bhavani Agro POS')
    canvas.drawRightString(A4[0] - 18 * mm, 9 * mm, f'Page {canvas.getPageNumber()}')
    canvas.restoreState()


def build_recent_sales_pdf(sales: list) -> BytesIO:
    records = list(sales)
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=16 * mm,
        bottomMargin=20 * mm,
        title='Recent Transactions',
        author='Bhavani Agro POS',
        subject='Recent sales transactions',
    )

    story = [
        _report_header(records),
        Spacer(1, 4 * mm),
        _accent_bar(),
        Spacer(1, 6 * mm),
        _recent_sales_table(records),
    ]

    doc.build(story, onFirstPage=_report_page_footer, onLaterPages=_report_page_footer)
    buffer.seek(0)
    return buffer
