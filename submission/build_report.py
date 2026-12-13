from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement

out = 'submission/CSE230_Week7_Project_Report.docx'
doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(1); sec.bottom_margin = Inches(1)
sec.left_margin = Inches(1); sec.right_margin = Inches(1)
normal = doc.styles['Normal']; normal.font.name = 'Times New Roman'; normal.font.size = Pt(12)
normal.paragraph_format.space_after = Pt(0)
normal.paragraph_format.line_spacing = 2
for name in ('Title','Heading 1','Heading 2'):
    doc.styles[name].font.name = 'Times New Roman'
    doc.styles[name].font.size = Pt(12)
    doc.styles[name].font.color.rgb = RGBColor(0,0,0)
doc.styles['Heading 1'].font.bold = True
doc.styles['Heading 2'].font.bold = True
doc.styles['Heading 1'].paragraph_format.space_before = Pt(0)
doc.styles['Heading 1'].paragraph_format.space_after = Pt(0)
doc.styles['Heading 2'].paragraph_format.space_before = Pt(0)
doc.styles['Heading 2'].paragraph_format.space_after = Pt(0)

# APA-style page number in the top-right header, matching the Week 6 template.
header = sec.header.paragraphs[0]
header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
r = header.add_run()
for idx, (tag, text) in enumerate([('w:fldChar', None), ('w:instrText', ' PAGE '), ('w:fldChar', None)]):
    el=OxmlElement(tag)
    if tag.endswith('fldChar'):
        el.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}fldCharType', 'begin' if idx == 0 else 'separate')
    else:
        el.text=text
    r._r.append(el)
r.add_text('1')
end=OxmlElement('w:fldChar'); end.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}fldCharType','end'); r._r.append(end)

def title(t):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=p.add_run(t); r.bold=True; r.font.name='Times New Roman'; r.font.size=Pt(12)
def h(t): doc.add_heading(t, level=1)
def p(t):
    para=doc.add_paragraph(t)
    para.paragraph_format.first_line_indent=Inches(.5)
    para.paragraph_format.line_spacing=2
    return para
def bullet(t):
    para=doc.add_paragraph(t, style='List Bullet')
    para.paragraph_format.line_spacing=2
    return para
def figure(number, caption):
    label=doc.add_paragraph()
    label.paragraph_format.space_before=Pt(4)
    rr=label.add_run(f'Figure {number}'); rr.bold=True
    cap=doc.add_paragraph()
    rr=cap.add_run(caption); rr.italic=True
    cap.paragraph_format.space_after=Pt(3)
def note(text):
    para=doc.add_paragraph()
    para.paragraph_format.space_before=Pt(3)
    para.paragraph_format.line_spacing=2
    rr=para.add_run('Note. '); rr.italic=True
    para.add_run(text)
def page(): doc.add_page_break()

# 1 Cover
for _ in range(4): doc.add_paragraph('')
title('Collaborative To-Do List REST API')
p('CSE 230 — Week 7 Project Report')
for _ in range(2): doc.add_paragraph('')
for t in ['Prepared by: Kashyap Bhari','Course: CSE 230 — Web Design and Development','Project: MongoDB, Mongoose, Express, and Postman','Submission date: December 13, 2026']:
    q=doc.add_paragraph(t); q.alignment=WD_ALIGN_PARAGRAPH.CENTER
for _ in range(3): doc.add_paragraph('')
q=doc.add_paragraph('Public source repository'); q.alignment=WD_ALIGN_PARAGRAPH.CENTER
q=doc.add_paragraph('https://github.com/kashyap-bhari/CSE-230-Week7'); q.alignment=WD_ALIGN_PARAGRAPH.CENTER
page()

# 2 Introduction / design
title('Collaborative To-Do List REST API')
h('1. Introduction')
p('This project implements a MongoDB-backed REST API for a collaborative to-do list. Clients use resource-oriented HTTP endpoints to create, retrieve, filter, update, and delete tasks. The Express entry point, database connection, Mongoose model, route definitions, controllers, and error middleware are separated by responsibility.')
p('Each task has a MongoDB ObjectId, required title, optional description and due date, completion flag, and automatic timestamps. Mongoose maintains createdAt and updatedAt when records are written (Mongoose, n.d.).')
h('2. Architecture and tools')
bullet('Express 5 parses JSON and routes requests to the matching handler.')
bullet('Mongoose defines and validates task documents stored in collaborative_todo.')
bullet('Environment variables hold the database URI, name, and API port; .env is excluded from Git.')
bullet('Postman and api.http provide repeatable requests for the CRUD endpoints.')
p('Requests pass through Express middleware, task routes and controllers, the Mongoose model, and MongoDB. Centralized error middleware returns consistent JSON responses, following Express’s documented error-handling pattern (Express.js, n.d.).')

# 3 Implementation
h('3. Implementation')
h('Data model and validation')
p('The Task schema requires a trimmed title of at most 100 characters. Description and dueDate are optional; isCompleted defaults to false. Mongoose creates timestamps, and each ObjectId is returned as id. Invalid values are rejected before persistence.')
h('Endpoint behavior')
bullet('POST /api/tasks validates title and returns 201 with the created task and Location header.')
bullet('GET /api/tasks returns all records; ?completed=true or false filters by completion state.')
bullet('GET /api/tasks/:id reads by URL path identifier and returns 404 when no record matches.')
bullet('PUT/PATCH /api/tasks/:id validates changes and returns the updated representation.')
bullet('DELETE /api/tasks/:id removes the resource and responds 204 with no body.')
h('Status and error handling')
p('Responses use 200 for reads and updates, 201 for creation, 204 for deletion, 400 for malformed identifiers or task data, and 404 for missing records (Mozilla, n.d.). JSON parsing has a size limit. Not-found and error middleware return generic JSON errors without stack traces.')
h('Configuration and reproducibility')
p('DATABASE-SETUP.md explains environment variables and MongoDB setup. The Postman collection reuses the created task ID. The npm run demo walkthrough removes its temporary task when it finishes.')
page()

# 4 Results with images
h('4. Results')
p('The live walkthrough confirmed the expected CRUD and validation responses against MongoDB. Figure 1 shows API results, and Figure 2 shows the project source.')
tbl=doc.add_table(rows=1, cols=2)
tbl.autofit=False
for cell,width,num,caption,image_path in [
    (tbl.cell(0,0), Inches(3.15), 1, 'API walkthrough output', 'screenshots/api-demo-output.png'),
    (tbl.cell(0,1), Inches(3.15), 2, 'Source in Visual Studio Code', 'screenshots/source-vscode.png')]:
    cell.width=width
    lp=cell.paragraphs[0]; lp.paragraph_format.line_spacing=1
    rr=lp.add_run(f'Figure {num}'); rr.bold=True
    cp=cell.add_paragraph(); cp.paragraph_format.line_spacing=1
    rr=cp.add_run(caption); rr.italic=True
    ip=cell.add_paragraph(); ip.paragraph_format.line_spacing=1
    ip.add_run().add_picture(image_path,width=Inches(2.85))
note('The terminal shows successful create, read, filter, update, validation, delete, invalid-ID, and not-found responses. The editor and Explorer show the API entry point and project modules.')
page()

# 5 findings / conclusion
h('5. Conclusion')
p('POST returned 201; list, filter, read-one, and update returned 200; invalid title and identifier returned 400; DELETE returned 204; and a missing task returned 404. The demo removed its temporary task after completion.')
p('The project meets the CRUD, persistence, filtering, validation, status signaling, and centralized error-handling requirements. The modular design supports further additions such as pagination, authentication, and automated integration checks.')
p('Public GitHub repository: https://github.com/kashyap-bhari/CSE-230-Week7')

# 6 References
ref_heading=doc.add_paragraph('References')
ref_heading.alignment=WD_ALIGN_PARAGRAPH.CENTER
ref_heading.runs[0].bold=True
refs=[
('Express.js. (n.d.). ', 'Error handling', '. Express 5.x documentation. https://expressjs.com/en/5x/guide/error-handling/'),
('Mongoose. (n.d.). ', 'Mongoose timestamps', '. Mongoose documentation. https://mongoosejs.com/docs/timestamps.html'),
('Mozilla. (n.d.). ', 'HTTP response status codes', '. MDN Web Docs. https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status'),
]
for author,title_text,tail in refs:
    para=doc.add_paragraph()
    para.add_run(author)
    para.add_run(title_text).italic=True
    para.add_run(tail)
    para.paragraph_format.left_indent=Inches(.5)
    para.paragraph_format.first_line_indent=Inches(-.5)
    para.paragraph_format.line_spacing=2
    para.paragraph_format.space_after=Pt(0)
repo_ref=doc.add_paragraph()
repo_ref.add_run('Bhari, K. (2026). ')
repo_ref.add_run('CSE-230-Week7').italic=True
repo_ref.add_run(' [Source code]. GitHub. https://github.com/kashyap-bhari/CSE-230-Week7')
repo_ref.paragraph_format.left_indent=Inches(.5)
repo_ref.paragraph_format.first_line_indent=Inches(-.5)
repo_ref.paragraph_format.line_spacing=2
doc.save(out)
print(out)
