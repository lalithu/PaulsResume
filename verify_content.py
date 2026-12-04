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
        elif tag == 'tab':
            parts.append('\t')
        elif tag == 'br':
            parts.append(' ')
    paragraphs.append(''.join(parts))
# Approved contact cleanup: separators and repeated header name only.
email, _, _, phone = paragraphs[1].split(' - ')
paragraphs[1] = phone.removeprefix('+1 ') + ' | ' + email + ' | LinkedIn'
# User edits in VS Code removed the graduation label and country prefix.
paragraphs[3] = paragraphs[3].replace('Graduation: ', '')
# Additional edits made by the user in VS Code.
paragraphs[4] = paragraphs[4].replace('GPA:', 'GPA')
paragraphs[23] = 'Warrior Racing – Wayne State Formula SAE Team'
# Bosch roles are displayed newest first; all role text stays together.
company = [part.strip() for part in paragraphs[6].split('\t') if part.strip()][0]
role, dates = [part.strip() for part in paragraphs[12].split('\t') if part.strip()]
location = paragraphs[11].strip()
rotation = paragraphs[13].strip()
older_role, older_dates = [part.strip() for part in paragraphs[7].split('\t') if part.strip()]
older_location = [part.strip() for part in paragraphs[6].split('\t') if part.strip()][-1]
paragraphs[6:16] = [
    company,
    role + ' ' + location + ' |',
    dates,
    rotation,
    paragraphs[14], paragraphs[15],
    older_role + ' ' + older_location + ' |',
    older_dates,
    *paragraphs[8:11],
]
with pdfplumber.open(base / 'Paul_Boissinot_Resume.pdf') as pdf:
    assert len(pdf.pages) == 1, 'Expected a one-page resume'
    links = [a.get('uri') for page in pdf.pages for a in page.hyperlinks]
    assert 'https://www.linkedin.com/in/paul-boissinot-a4aaa4199/' in links, 'LinkedIn target differs'
    rendered = '\n'.join(page.extract_text(x_tolerance=1) or '' for page in pdf.pages)
rendered = '\n'.join(line[2:] if line.startswith('– ') else line for line in rendered.splitlines())
def normalize(text):
    return re.sub(r'\s+', '', text.replace('•', '').replace('○', ''))
expected, actual = normalize('\n'.join(paragraphs)), normalize(rendered)
assert expected == actual, 'Rendered resume differs from original DOCX text'
print('PASS: original wording preserved with approved contact/date edits and newest-first Bosch roles; case and punctuation match; one page; LinkedIn target verified.')
