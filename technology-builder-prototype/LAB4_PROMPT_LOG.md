# Lab 4 – AI Prototype Development Prompt Log

**Project:** Wasatch Outfitters Collective (WOC)  
**Course:** IS 3060 – KPMG Group Consulting Project  
**Team:** The Data Collective  
**Developer:** Meghan Stanbrough  
**Role:** Technology Builder  
**Technology:** Python, Flask, OpenAI API, GitHub, Render

---

## 1. Initial Backend Development

**Prompt: Establishing the Backend Development Approach**

"I need help planning and building the remaining Technology Builder portion of our WOC customer support project. I am behind schedule and need the fastest approach to create a working backend prototype without duplicating the work already completed by my teammates."

**AI Contribution:**
- Recommended a simplified Flask backend.
- Identified essential functionality for the prototype.
- Recommended building directly in GitHub to minimize setup time.
- Prioritized customer inquiries, automated categorization, suggested responses, and human escalation.

**Result:** Established a simplified development plan for the backend.

---

## 2. Creating the Flask Application

**Prompt: Building the Customer Support Backend**

"Help me create a simple Flask application for Wasatch Outfitters Collective that accepts customer support requests, categorizes inquiries, generates suggested responses, flags complicated issues for human review, and provides an employee dashboard."

**AI Contribution:**
- Generated the initial `app.py` application.
- Created a customer support submission form.
- Added predefined FAQ categories and responses.
- Created keyword-based inquiry classification.
- Added human escalation rules.
- Created an employee dashboard.
- Generated the `requirements.txt` dependency file.

**Result:** Created the initial working backend application.

---

## 3. Deploying the Application

**Prompt: Deploying Through Render**

"I want to get my Flask backend deployed using Render as quickly as possible. Walk me through connecting my GitHub repository and configuring the deployment."

**AI Contribution:**
- Provided Render deployment instructions.
- Configured the Python runtime.
- Identified the required build command: `pip install -r requirements.txt`.
- Identified the start command: `gunicorn app:app`.

**Result:** Successfully deployed the Flask application through Render after correcting a filename issue (`appy.py` to `app.py`).

---

## 4. Troubleshooting and Debugging

**Prompt: Resolving Deployment Errors**

"I am getting an error in my Render deployment logs. Help me identify the problem and correct the application."

**AI Contribution:**
- Reviewed Render error screenshots.
- Identified a Python module import error caused by the incorrectly named application file.
- Identified a subsequent Python indentation issue in the Flask submission route.
- Provided corrected code for the `/submit` route.
- Helped verify that the corrected code was committed to GitHub.

**Result:** Successfully resolved deployment errors and restored the live application.

---

## 5. Adding OpenAI Integration

**Prompt: Integrating Actual AI Responses**

"Let's add the AI integration so customers can receive more natural, conversational responses instead of only predefined FAQ responses."

**AI Contribution:**
- Recommended integrating the OpenAI API.
- Provided instructions for generating an API key.
- Explained how to securely configure the `OPENAI_API_KEY` environment variable in Render.
- Updated the application dependencies to include the OpenAI Python package.
- Created a `generate_ai_response()` function using the OpenAI Responses API.
- Added instructions for generating responses using customer inquiries and available FAQ information.

**Result:** Added a real OpenAI API integration to generate customer support responses.

---

## 6. Maintaining Human Oversight

**Prompt: Preserving Human Escalation**

"Keep the existing human escalation functionality so complaints, refund requests, safety concerns, and complicated issues are sent to employees instead of receiving automated AI responses."

**AI Contribution:**
- Preserved the predefined escalation rules.
- Configured the application to check escalation conditions before calling OpenAI.
- Ensured escalated requests bypass the AI response generator.
- Maintained the employee dashboard for reviewing requests.

**Result:** Created a hybrid customer support workflow combining AI assistance and human oversight.

---

## 7. Testing the Prototype

**Prompt: Testing AI-Generated Responses and Escalation**

"Help me test the application to make sure ordinary customer questions receive AI-generated responses and sensitive requests are flagged for human review."

**AI Contribution:**
- Developed sample test scenarios.
- Provided a rental availability inquiry to test AI response generation.
- Provided a refund and manager request to test human escalation.
- Helped verify that requests appeared in the employee dashboard.

**Result:** Successfully demonstrated AI-generated responses and human escalation.

---

## 8. Final Documentation

**Prompt: Documenting the Completed Prototype**

"Help me update the GitHub README and technical documentation to reflect the actual OpenAI integration, application features, testing results, limitations, and future recommendations."

**AI Contribution:**
- Updated the project README.
- Created technical documentation for Lab 4.
- Documented the OpenAI integration.
- Explained automated inquiry categorization and human escalation.
- Documented testing scenarios and results.
- Identified limitations and future development opportunities.

**Result:** Completed the GitHub README and `LAB4_DOCUMENTATION.md`.

---

## 9. Final Prototype Deliverables

The completed prototype includes:

1. Flask-based customer support backend.
2. Customer support submission form.
3. Automated inquiry categorization.
4. OpenAI-generated customer support responses.
5. Human escalation safeguards.
6. Employee dashboard.
7. GitHub source code repository.
8. Render-hosted live application.
9. Updated README and technical documentation.

**GitHub Repository:**  
https://github.com/MeghanBrianna/woc-customer-support-backend

**Live Application:**  
https://woc-customer-support-backend.onrender.com/

**Employee Dashboard:**  
https://woc-customer-support-backend.onrender.com/admin

---

*This prompt log summarizes the major AI-assisted development stages and is reconstructed from the development conversation rather than a verbatim export of every prompt.*
