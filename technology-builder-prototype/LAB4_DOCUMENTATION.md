# Lab 4 – AI-Assisted Customer Support Backend Prototype

**Project:** Wasatch Outfitters Collective (WOC)  
**Course:** IS 3060 – KPMG Group Consulting Project  
**Team:** The Data Collective  
**Track:** Track B – AI & Analytics  
**Developer:** Meghan Stanbrough  
**Role:** Technology Builder

## 1. Project Objective

The objective of Lab 4 was to develop a backend prototype demonstrating how artificial intelligence and automation could improve customer support operations at Wasatch Outfitters Collective.

The proposed solution organizes customer inquiries, generates suggested responses, and identifies situations that require employee attention.

The prototype demonstrates how AI can assist customer support employees while maintaining human oversight.

## 2. Application Overview

The application was developed using Python and Flask and deployed through Render.

Customers access a web-based support form where they provide their contact information, select a support category, and describe their question or concern.

The backend analyzes each inquiry, determines whether human escalation is necessary, and generates an AI-assisted response when appropriate.

An employee dashboard allows staff to view submitted requests and update their review status.

## 3. Technical Components

### Customer Support Form

The customer-facing interface collects:

- Customer name
- Email address
- Support category
- Description of the issue

The form submits this information to the Flask backend for processing.

### Automatic Inquiry Categorization

The `analyze_request()` function evaluates customer messages using predefined keywords.

The system identifies inquiries involving:

- Rental availability
- Class registration
- Late fees
- Repair status
- Other or unclassified questions

This allows incoming requests to be organized before a response is generated.

### OpenAI API Integration

The prototype integrates the OpenAI API to generate conversational customer support responses.

The `generate_ai_response()` function sends the customer's inquiry, assigned category, and available FAQ information to the OpenAI Responses API.

The AI is instructed to:

- Provide friendly and professional responses.
- Use the supplied FAQ information.
- Avoid inventing prices, policies, availability, repair updates, or account details.
- Direct customers to human assistance when an answer cannot be confidently provided.
- Avoid promising refunds or making company policy decisions.

This integration demonstrates how generative AI can help provide more natural and consistent responses to common customer inquiries.

### Human Escalation

Human oversight is incorporated into the backend.

Certain keywords trigger escalation before the AI response generator is called.

Examples include:

- Complaints
- Refund requests
- Disputes
- Requests to speak with a manager
- Injury or safety concerns
- Emergency situations
- Unclassified inquiries

These requests are flagged for employee review rather than receiving an automated AI-generated answer.

### Employee Dashboard

The employee dashboard displays submitted support requests and includes:

- Request number
- Customer information
- Assigned category
- Customer message
- Review status
- Option to mark a request as reviewed

This provides employees with a centralized view of incoming support requests.

## 4. Technology and Deployment

The following technologies were used:

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| OpenAI API | Generating customer support responses |
| HTML | Customer and employee interface structure |
| CSS | Interface styling |
| Gunicorn | Application server |
| GitHub | Source code repository |
| Render | Application hosting and deployment |

The application is deployed through Render and connected to the GitHub repository.

**Build Command:**

`pip install -r requirements.txt`

**Start Command:**

`gunicorn app:app`

The OpenAI API key is stored as a secure environment variable in Render rather than being included in the source code.

## 5. Testing and Results

The application was tested using sample customer support inquiries.

### Test 1: Rental Availability

**Sample inquiry:**

"Hi! I'm interested in renting equipment for a weekend trip. Can you explain how I can check availability?"

**Expected behavior:**

- Inquiry is categorized as Rental Availability.
- The OpenAI API generates a conversational response.
- The customer receives the suggested response.

**Result:** Successfully demonstrated. The application generated an AI response.

### Test 2: Refund and Manager Request

**Sample inquiry:**

"I want a refund and need to speak with a manager immediately."

**Expected behavior:**

- Inquiry triggers the human escalation rules.
- The request is flagged for human review.
- The AI response generator is bypassed.

**Result:** Successfully demonstrated. The request was flagged for human review.

## 6. Limitations

The prototype demonstrates a simplified customer support workflow and has several limitations:

- Inquiry categorization and escalation depend on predefined keywords.
- AI responses are limited by the information supplied to the model.
- Requests are stored temporarily in application memory.
- Requests are lost when the application restarts.
- The employee dashboard does not currently include authentication.
- The prototype is not connected to a permanent customer database.
- The application has not been prepared to process real customer information.

These limitations were accepted to keep the project focused on demonstrating the core functionality.

## 7. Future Recommendations

Future development could include:

1. Connecting the backend to a permanent PostgreSQL database.
2. Expanding the FAQ information and approved company policies available to the AI.
3. Improving inquiry classification and escalation beyond keyword matching.
4. Adding employee authentication and role-based access.
5. Integrating analytics to monitor response times, inquiry categories, and customer satisfaction.
6. Implementing additional privacy, security, and AI governance controls.
7. Connecting the backend to the customer-facing prototype for a more complete support experience.

## 8. Conclusion

The Lab 4 prototype demonstrates how Wasatch Outfitters Collective could use AI and automation to improve customer support operations.

The completed application combines automated inquiry categorization, OpenAI-generated responses, human escalation, and an employee dashboard.

The prototype successfully demonstrates how AI can assist with common customer inquiries while keeping employees involved in requests requiring additional attention.

This backend provides a foundation for future development of WOC's centralized, AI-assisted customer support solution.
