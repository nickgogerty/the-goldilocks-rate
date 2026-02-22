#!/usr/bin/env python3
"""Generate PDF from HTML using weasyprint."""

from weasyprint import HTML
import os

basedir = '/Users/nickgogerty/Desktop/Network economics goldilocks/the-goldilocks-rate'
html_path = f'{basedir}/The_Goldilocks_Rate_v2.html'
pdf_path = f'{basedir}/The_Goldilocks_Rate_v2.pdf'

print('Loading HTML...')
html = HTML(filename=html_path)
print('Generating PDF...')
html.write_pdf(pdf_path)
print(f'PDF generated: {pdf_path}')
size = os.path.getsize(pdf_path)
print(f'Size: {size:,} bytes ({size/1024/1024:.1f} MB)')
