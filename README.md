SmartHire AI – AI-Based Recruitment Automation System

Project Overview

SmartHire AI is an AI-powered recruitment automation system designed to simplify and improve the candidate screening process. It collects job applications, extracts information from resumes, analyzes candidate skills using AI, calculates job matching scores, and stores candidate details in Google Sheets.

The system uses n8n to automate the recruitment workflow and provides a dashboard to monitor applications.

Objectives

- Automate the job application and candidate screening process.
- Extract candidate information from uploaded PDF resumes.
- Analyze candidate profiles using Generative AI.
- Match candidate skills with job requirements.
- Calculate matching scores and identify missing skills.
- Store candidate information in Google Sheets.
- Send application notifications through Gmail.
- Display application statistics through a dashboard.

Technologies Used

| Technology | Purpose |

| HTML, CSS, JavaScript | Frontend |
| Python | Backend development |
| FastAPI | API development |
| n8n | Workflow automation |
| Gemini AI | Candidate analysis |
| Google Sheets | Candidate database |
| Gmail | Email notifications |
| Docker | Running n8n locally |

Main Modules

1. Candidate Application: Collects candidate details and PDF resumes.
2. Resume Extraction: Extracts text from uploaded PDF files.
3. AI Candidate Analysis: Generates candidate summaries and interview questions.
4. Skill Matching: Compares candidate skills with job requirements.
5. Application Management: Stores candidate details and screening results.
6. Email Notification: Sends application acknowledgement emails.
7. Dashboard: Displays total applications, shortlisted candidates and pending reviews.

Project Structure

```text
SmartHireAI/
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── backend/
│   ├── main.py
│   ├── matcher.py
│   └── requirements.txt
│
├── workflow/
│   └── smarthire_workflow.json
│
├── screenshots/
│
└── .gitignore
```


Workflow

1. Candidate submits an application.
2. Application information is received by n8n.
3. Resume Extraction API extracts resume text.
4. Gemini AI analyzes the candidate profile.
5. AI extracts candidate skills.
6. Python API calculates the skill matching score.
7. Candidate details and screening results are stored in Google Sheets.
8. Gmail sends an application notification.
9. Dashboard displays updated application statistics.

Future Enhancements

- Add a dedicated candidate management page.
- Implement advanced candidate filtering and searching.
- Add role-based access for recruiters and administrators.
- Deploy the application to a cloud platform.
- Improve skill matching with semantic similarity.

Conclusion

SmartHire AI demonstrates how Artificial Intelligence, Python APIs and workflow automation can be integrated to simplify recruitment activities. It reduces repetitive manual work and helps recruiters organize candidate information and screening results efficiently.

---

**Developed as an Internship Project**

**Project Name:** SmartHire AI  
**Domain:** Artificial Intelligence and Automation