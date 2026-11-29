# WOC AI-Powered Customer Support Backend

**Project:** Wasatch Outfitters Collective (WOC)  
**Course:** IS 3060 – KPMG Group Consulting Project  
**Track:** Track B – AI & Analytics  
**Team:** The Data Collective  
**Technology Builder:** Meghan Stanbrough

## Project Overview

This project is an AI-assisted customer support prototype developed for Wasatch Outfitters Collective.

The application demonstrates how artificial intelligence and automated inquiry classification can improve customer support by organizing incoming requests, generating suggested responses, and identifying situations that require human assistance.

The backend is built with Python and Flask, integrates the OpenAI API, and is deployed through Render.

## Features

- **Customer Support Form:** Collects customer names, email addresses, support categories, and inquiry descriptions.
- **Automatic Inquiry Categorization:** Uses predefined keyword rules to identify the type of customer inquiry.
- **AI-Generated Responses:** Uses the OpenAI API to generate natural-language responses for inquiries that do not require human escalation.
- **Human Escalation:** Flags complaints, refund requests, disputes, safety concerns, and unclassified inquiries for employee review.
- **Employee Dashboard:** Displays submitted requests and allows employees to mark requests as reviewed.

## Support Categories

- Rental Availability
- Class Registration
- Late Fees
- Repair Status
- Other / Unclassified
- Human Review Required

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| OpenAI API | AI-generated customer support responses |
| HTML | Web page structure |
| CSS | User interface styling |
| Gunicorn | Production application server |
| GitHub | Source code management |
| Render | Application hosting and deployment |

## Application Links

- **Customer Support Center:** https://woc-customer-support-backend.onrender.com/
- **Employee Dashboard:** https://woc-customer-support-backend.onrender.com/admin

## How It Works

1. A customer submits a support request.
2. The Flask backend receives the customer information and inquiry.
3. The system analyzes the message using predefined keyword rules.
4. Requests requiring human attention are flagged for escalation.
5. Other inquiries are sent to the OpenAI API to generate a suggested response using the available FAQ information.
6. The customer receives the response.
7. The request is stored temporarily and displayed in the employee dashboard.

## AI Integration and Human Oversight

The application uses the OpenAI API to generate conversational customer support responses.

The AI is instructed to use the available FAQ information and avoid inventing prices, policies, equipment availability, repair updates, or customer account details.

Requests containing certain escalation keywords are routed to human review before the AI response generator is called.

This design demonstrates how AI can support customer service employees while preserving human oversight for sensitive or complicated issues.

## Testing

The prototype was tested using sample customer inquiries.

**Test 1 – Rental Availability**

A customer asked how to check equipment availability for a weekend trip. The system categorized the inquiry and successfully generated an AI response.

**Test 2 – Refund and Manager Request**

A customer requested a refund and asked to speak with a manager. The system flagged the request for human review rather than generating an automated response.

Both scenarios were successfully demonstrated.

## Limitations and Future Improvements

This application is a functional proof of concept, not a production-ready customer support platform.

Current limitations include:

- Inquiry categorization and escalation rely on predefined keyword rules.
- AI responses are limited by the available FAQ information and system instructions.
- Requests are stored temporarily in application memory and are lost when the application restarts.
- The employee dashboard does not currently require authentication.
- The application is not connected to a permanent customer database.

Future improvements could include:

- Integration with a permanent PostgreSQL database.
- Employee authentication and role-based access.
- More advanced inquiry classification.
- Expanded FAQ and company policy information.
- Analytics to measure response times and customer satisfaction.
- Additional privacy and security controls.

## Deployment

The application is deployed through Render using the GitHub repository.

**Build Command:**
`pip install -r requirements.txt`

**Start Command:**
`gunicorn app:app`

The OpenAI API key is configured as a secure environment variable in Render and is not stored in the public GitHub repository.

---

*Developed as part of the IS 3060 Track B AI & Analytics consulting project.*
