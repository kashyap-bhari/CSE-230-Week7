from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION

out = 'submission/CSE230_Week7_Project_Report.docx'
doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(.72); sec.bottom_margin = Inches(.68)
sec.left_margin = Inches(.82); sec.right_margin = Inches(.82)
normal = doc.styles['Normal']; normal.font.name = 'Arial'; normal.font.size = Pt(10)
normal.paragraph_format.space_after = Pt(5)
for name in ('Title','Heading 1','Heading 2'):
    doc.styles[name].font.name = 'Arial'
doc.styles['Heading 1'].font.color.rgb = RGBColor(27,78,121)

def title(t):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=p.add_run(t); r.bold=True; r.font.size=Pt(25); r.font.color.rgb=RGBColor(27,78,121)
def h(t): doc.add_heading(t, level=1)
def p(t): doc.add_paragraph(t)
def bullet(t): doc.add_paragraph(t, style='List Bullet')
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
h('1. Introduction')
p('This project implements a REST API for a collaborative to-do list. The API stores task records in MongoDB and exposes resource-oriented HTTP endpoints so a client such as Postman can create, retrieve, filter, update, and delete tasks. The design separates the Express entry point, database connection, Mongoose model, route definitions, controllers, and error middleware to make each responsibility easy to inspect and maintain.')
p('The task resource uses MongoDB ObjectId identifiers and includes a required title, optional description, completion flag, optional due date, and automatic creation and update timestamps. Mongoose schema timestamps maintain createdAt and updatedAt when records are written (Mongoose, n.d.).')
h('2. Architecture and tools')
bullet('Node.js and Express 5 receive requests, parse JSON, map URLs to handlers, and serialize responses.')
bullet('Mongoose defines the task schema, validates fields, and persists data to the collaborative_todo database.')
bullet('Environment variables provide the database URI, database name, and port; .env is excluded from Git.')
bullet('Postman collection and api.http provide repeatable examples for the five CRUD endpoint groups.')
p('The request path is client → Express JSON middleware → task router/controller → Mongoose model → MongoDB. Errors are translated into stable JSON responses by centralized middleware. This follows Express’s documented error-handling pattern for forwarding failures to a final error handler (Express.js, n.d.).')
page()

# 3 Implementation
h('3. Implementation')
h('Data model and validation')
p('The Task schema requires a trimmed title with a 100-character maximum. Description is optional; isCompleted defaults to false; dueDate is optional. Mongoose timestamps generate createdAt and updatedAt, and each record has an ObjectId exposed to clients as id. Request handlers reject missing or invalid values before persistence.')
h('Endpoint behavior')
bullet('POST /api/tasks validates title and returns 201 with the created task and Location header.')
bullet('GET /api/tasks returns all records; ?completed=true or false filters by completion state.')
bullet('GET /api/tasks/:id reads by URL path identifier and returns 404 when no record matches.')
bullet('PUT/PATCH /api/tasks/:id validates changes and returns the updated representation.')
bullet('DELETE /api/tasks/:id removes the resource and responds 204 with no body.')
h('Status and error handling')
p('The API uses 200 for successful reads and updates, 201 for creation, 204 for deletion, 400 for malformed identifiers or invalid task data, and 404 for unknown resources. These status codes distinguish successful outcomes from client errors (Mozilla, n.d.). A JSON body size limit and express.json() middleware handle request parsing; a not-found handler and final error middleware provide consistent 404 and generic 500 JSON responses without exposing stack traces.')
h('Configuration and reproducibility')
p('DATABASE-SETUP.md describes the environment variables and MongoDB connection setup. The importable Postman collection includes saved request bodies and reuses the created task ID. The npm run demo command sends a temporary end-to-end sequence and removes the temporary record after the demonstration.')
page()

# 4 Results with images
h('4. Results')
p('The live API walkthrough completed against the configured MongoDB database. The output below records successful create, list, filter, read, update, invalid-title validation, delete, invalid-ID validation, and missing-resource responses.')
doc.add_picture('screenshots/api-demo-output.png', width=Inches(4.35))
cap=doc.add_paragraph('Figure 1. Terminal output from the live API walkthrough.'); cap.alignment=WD_ALIGN_PARAGRAPH.CENTER
p('The source screenshot below shows the project structure in Visual Studio Code. The repository contains the API entry point, model, controller, routes, middleware, setup guide, HTTP examples, Postman collection, and walkthrough script.')
doc.add_picture('screenshots/source-vscode.png', width=Inches(4.35))
cap=doc.add_paragraph('Figure 2. Project source in Visual Studio Code.'); cap.alignment=WD_ALIGN_PARAGRAPH.CENTER
page()

# 5 findings / conclusion
h('5. Results and conclusion')
p('The endpoint walkthrough produced the expected responses: create (201), unfiltered and filtered reads (200), individual read (200), partial update (200), missing-title validation (400), deletion (204), invalid identifier (400), and missing task (404). The demo created a temporary record and removed it, leaving no walkthrough task behind. The API health endpoint also returned a healthy status during verification.')
h('Operational setup')
bullet('Install Node.js dependencies with npm install.')
bullet('Set MONGO_URI and MONGO_DB_NAME in a local .env file. Keep that file private and use .env.example as the template.')
bullet('Start MongoDB locally or configure a reachable Atlas connection; then start the API with npm start.')
bullet('Import postman/Collaborative-To-Do-API.postman_collection.json or run npm run demo.')
h('Conclusion')
p('The completed project meets the core CRUD, persistence, filtering, validation, status signaling, and centralized error-handling requirements. The modular design and repeatable client examples make the API straightforward to inspect and demonstrate. Future improvements could add pagination, authentication, authorization, and automated integration tests for multi-user collaboration.')
p('Public GitHub repository: https://github.com/kashyap-bhari/CSE-230-Week7')
page()

# 6 References
h('References')
refs=[
('Express.js. (n.d.). Error handling. Express 5.x documentation. https://expressjs.com/en/5x/guide/error-handling/', 'https://expressjs.com/en/5x/guide/error-handling/'),
('Mongoose. (n.d.). Mongoose timestamps. Mongoose documentation. https://mongoosejs.com/docs/timestamps.html', 'https://mongoosejs.com/docs/timestamps.html'),
('Mozilla. (n.d.). HTTP response status codes. MDN Web Docs. https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status', 'https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status'),
]
for text,url in refs:
    para=doc.add_paragraph(text)
    para.paragraph_format.left_indent=Inches(.5)
    para.paragraph_format.first_line_indent=Inches(-.5)
p('Repository')
doc.add_paragraph('Bhari, K. (2026). CSE-230-Week7 [Source code]. GitHub. https://github.com/kashyap-bhari/CSE-230-Week7')
doc.save(out)
print(out)
