"""Verify resume text in source order, ignoring only whitespace and list markers."""
from pathlib import Path
from zipfile import ZipFile
import re
import xml.etree.ElementTree as ET
import pdfplumber

base = Path(__file__).resolve().parent
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
with ZipFile(base / 'source' / 'Paul Boissinot Resume (1).docx') as archive:
    root = ET.fromstring(archive.read('word/document.xml'))
paragraphs = []
for paragraph in root.findall('.//w:body//w:p', ns):
    parts = []
    for node in paragraph.iter():
        tag = node.tag.rsplit('}', 1)[-1]
        if tag == 't':
            parts.append(node.text or '')
        elif tag in ('tab', 'br'):
            parts.append(' ')
    paragraphs.append(''.join(parts))
with pdfplumber.open(base / 'Paul_Boissinot_Resume.pdf') as pdf:
    assert len(pdf.pages) == 1, 'Expected a one-page resume'
    rendered = '\n'.join(page.extract_text(x_tolerance=1) or '' for page in pdf.pages)
rendered = '\n'.join(line[2:] if line.startswith('– ') else line for line in rendered.splitlines())
def normalize(text):
    return re.sub(r'\s+', '', text.replace('•', '').replace('○', ''))
expected, actual = normalize('\n'.join(paragraphs)), normalize(rendered)
assert expected == actual, 'Rendered resume differs from original DOCX text'
print(f'PASS: all {len(paragraphs)} source paragraphs preserved in order ({len(actual)} non-whitespace characters); case and punctuation match; one page.')
