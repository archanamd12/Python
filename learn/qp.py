# First, you may need to install the library: pip install python-docx
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def set_highlight(run, color="yellow"):
    tag = run._r.get_or_add_rPr().get_or_add_highlight()
    tag.val = color

doc = Document()

# Set Font Style
style = doc.styles['Normal']
font = style.font
font.name = 'Calibri'
font.size = Pt(11)

# Title
title = doc.add_heading('General Knowledge Questionnaire', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Section 1 Header
doc.add_heading('Section 1: 70 Multiple Choice Questions', level=1)

questions = [
    ("1. What is the capital of Arunachal Pradesh?", ["A. Dispur", "B. Itanagar", "C. Imphal", "D. Kohima"], "B. Itanagar"),
    ("2. Which river is known as the “Sorrow of Bihar”?", ["A. Ganga", "B. Yamuna", "C. Kosi", "D. Son"], "C. Kosi"),
    ("3. The Thar Desert is located in which state?", ["A. Gujarat", "B. Punjab", "C. Rajasthan", "D. Haryana"], "C. Rajasthan"),
    ("4. Which is the longest river in India?", ["A. Brahmaputra", "B. Godavari", "C. Ganga", "D. Narmada"], "C. Ganga"),
    ("5. India lies in which hemisphere(s)?", ["A. Northern only", "B. Eastern only", "C. Northern and Eastern", "D. Southern and Eastern"], "C. Northern and Eastern"),
    ("6. Which Indian state has the longest coastline?", ["A. Tamil Nadu", "B. Andhra Pradesh", "C. Kerala", "D. Gujarat"], "D. Gujarat"),
    ("7. The Western Ghats are also known as?", ["A. Sahyadris", "B. Vindhyas", "C. Satpuras", "D. Aravallis"], "A. Sahyadris"),
    ("8. Which is the highest peak in India?", ["A. Mount Everest", "B. Kanchenjunga", "C. Nanda Devi", "D. K2"], "B. Kanchenjunga"),
    ("9. The Tropic of Cancer passes through how many Indian states?", ["A. 6", "B. 7", "C. 8", "D. 9"], "C. 8"),
    ("10. Which plateau is known as the “Storehouse of Minerals”?", ["A. Deccan Plateau", "B. Malwa Plateau", "C. Chota Nagpur Plateau", "D. Telangana Plateau"], "C. Chota Nagpur Plateau"),
    # ... (Truncated for space, but you can add all 70 here)
]

# Adding MCQs to Doc
for q_text, options, correct in questions:
    p = doc.add_paragraph()
    p.add_run(q_text).bold = True
    for opt in options:
        opt_p = doc.add_paragraph(style='List Bullet')
        run = opt_p.add_run(opt)
        if opt == correct:
            set_highlight(run)

# Section 2 Header
doc.add_page_break()
doc.add_heading('Section 2: 10 Reorder the Sentence Questions', level=1)

reorder = [
    ("71. always / early / wakes / she / up", "She always wakes up early."),
    ("72. is / capital / New Delhi / India’s / the", "New Delhi is the capital of India."),
    ("73. playing / children / park / are / the / in", "Children are playing in the park."),
    ("74. rises / east / the / sun / in", "The sun rises in the east."),
    ("75. honesty / best / the / is / policy", "Honesty is the best policy."),
    ("76. reading / likes / books / he", "He likes reading books."),
    ("77. water / essential / life / is / for", "Water is essential for life."),
    ("78. teacher / our / kind / very / is", "Our teacher is very kind."),
    ("79. birds / sky / the / in / fly", "Birds fly in the sky."),
    ("80. helping / others / makes / happy / us", "Helping others makes us happy.")
]

for q_text, ans_text in reorder:
    doc.add_paragraph(q_text).bold = True
    ans_p = doc.add_paragraph("Answer: ")
    ans_run = ans_p.add_run(ans_text)
    set_highlight(ans_run)

doc.save('GK_Questionnaire.docx')