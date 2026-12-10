# WOC Customer Support Database

The Data Collective | Track B – AI & Analytics | Data & Business Analysis

## Purpose
Wasatch Outfitters Collective (WOC) currently receives customer inquiries through separate communication channels. This SQLite prototype demonstrates how a centralized CRM could organize support tickets, improve reporting, and support future AI-assisted customer service. It complements the existing Tableau analysis.

## Database structure

| Table | Primary key | Purpose | Records |
|---|---|---|---:|
| Customers | Customer_ID | Future customer contact records | 0 |
| Channels | Channel_ID | Communication channels | 4 |
| Inquiry_Topics | Topic_ID | Inquiry categories | 5 |
| Employees | Employee_ID | Future staff records | 0 |
| Support_Tickets | Ticket_ID | Historical support requests and outcomes | 800 |
| Interactions | Interaction_ID | Future human and AI-assisted responses | 0 |

## Relationships
Each support ticket belongs to one channel and one inquiry topic. A channel or topic can have many tickets. A ticket can optionally be linked to one customer and one employee; each customer or employee can be linked to many tickets. Each interaction belongs to one ticket and can optionally be linked to one employee. Primary keys identify records, while foreign keys connect tables. Separating channels and topics reduces repeated category information. Indexes support lookups by ticket channel, topic and interaction ticket ID.

![Entity relationship diagram](WOC_ERD.png)

## SQL analysis and findings
The analysis uses SELECT, COUNT, AVG, JOIN, GROUP BY and ORDER BY to summarize the 800 support records.

| Channel | Tickets | Average resolution (hours) | Average satisfaction | Ratings |
|---|---:|---:|---:|---:|
| Email | 316 | 23.56 | 2.97 | 221 |
| Phone | 244 | 2.06 | 3.04 | 174 |
| Instagram DM | 167 | 24.61 | 3.01 | 124 |
| Web Form | 73 | 2.05 | 2.93 | 43 |

1. Email and phone represent 70% of tickets. WOC should prioritize their CRM integration while supporting all four channels.
2. Email and Instagram DM account for 60.4% of tickets and average roughly 24 hours to resolve, compared with roughly two hours for phone and web form. Prioritize these slower channels for AI-assisted drafting and routing.
3. Rental availability (329 tickets) and class registration (166 tickets) account for 61.9% of inquiries. Start with these topics using verified inventory and class information.
4. Overall satisfaction averages 3.00 out of 5 across 562 recorded ratings. Monitor satisfaction and resolution times after a pilot rather than assuming improvements.
5. Of 113 late fee disputes, 67 (59.3%) resulted in waived fees. Provide consistent policy guidance and retain human approval for fee decisions.

## Limitations and responsible AI
The source data does not identify individual customers, employees or response histories, so the corresponding tables remain empty and optional foreign keys remain NULL. There are 238 missing satisfaction scores (29.75%); averages exclude missing ratings. Resolution time is not initial response time. Channel comparisons are descriptive and do not establish causation. The prototype does not demonstrate actual AI performance, cost savings or live CRM integration. AI should assist staff, not replace their judgment. Future implementation should restrict access to customer information, verify AI-generated answers and require human review for sensitive or financial decisions. The Human_Reviewed field supports tracking review status but does not itself enforce an approval workflow.

## How to reproduce
Open WOC_Customer_Support_Completed.db in DB Browser for SQLite. Use Database Structure to inspect the tables, Browse Data to view Support_Tickets, and Execute SQL to run the queries in WOC_Analysis_Queries_Completed.sql. The schema file defines the structure; it does not import the historical dataset. Screenshots document the database and query results.
