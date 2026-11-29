from flask import Flask, request, redirect, url_for, render_template_string
import os
from openai import OpenAI

app = Flask(__name__)

# Temporary storage for demonstration purposes.
# Requests reset when the application restarts.
tickets = []

FAQS = {
    "Rental Availability": {
        "keywords": ["rental", "available", "availability", "equipment"],
        "response": "Please contact our rental team to confirm equipment availability and rental dates."
    },
    "Class Registration": {
        "keywords": ["class", "register", "registration", "sign up", "course"],
        "response": "You can ask our team for help with class registration, available sessions, and enrollment."
    },
    "Late Fees": {
        "keywords": ["late fee", "late fees", "overdue", "penalty", "charge"],
        "response": "Late fees may depend on the terms of your rental or registration. Our team can review your account and explain any charges."
    },
    "Repair Status": {
        "keywords": ["repair", "maintenance", "broken", "fix", "service"],
        "response": "Our service team can help check the status of your repair. Please provide any repair or service reference number."
    }
}

def generate_ai_response(message, category):
    """Generate a customer support response using OpenAI."""

    if not os.environ.get("OPENAI_API_KEY"):
        return FAQS.get(category, {}).get(
            "response",
            "A team member will review your request and follow up."
        )

    try:
        client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

        faq_information = "\n".join(
            f"{name}: {details['response']}"
            for name, details in FAQS.items()
        )

        result = client.responses.create(
            model="gpt-5.5",
            instructions=(
                "You are the customer support assistant for "
                "Wasatch Outfitters Collective (WOC). "
                "Write friendly, professional, concise responses. "
                "Use only the supplied FAQ information. "
                "Never invent prices, policies, availability, "
                "repair updates, or account details. "
                "If you cannot answer confidently, tell the customer "
                "a human employee will follow up. "
                "Do not promise refunds or make policy decisions."
            ),
            input=(
                f"Support category: {category}\n"
                f"Customer question: {message}\n\n"
                f"Available FAQ information:\n{faq_information}"
            ),
            max_output_tokens=180
        )

        return result.output_text.strip()

    except Exception as error:
        print(f"OpenAI API error: {error}")

        return FAQS.get(category, {}).get(
            "response",
            "A team member will review your request and follow up."
        )

def analyze_request(message):
    message = message.lower()

    # Escalate complaints, disputes, and sensitive issues.
    escalation_words = [
        "complaint", "manager", "refund", "dispute",
        "angry", "injury", "unsafe", "emergency"
    ]

    if any(word in message for word in escalation_words):
        return (
            "Human Review Required",
            "Thank you for contacting Wasatch Outfitters Collective. "
            "Your request has been flagged for review by a team member.",
            True
        )

    # Match the inquiry to a FAQ category.
    for category, details in FAQS.items():
        if any(word in message for word in details["keywords"]):
            return category, details["response"], False

    # Unknown questions are sent to a human.
    return (
        "Other / Unclassified",
        "Thank you for reaching out. A team member will review your question and follow up.",
        True
    )


HOME_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>WOC Customer Support</title>
    <style>
        body { font-family: Arial; background: #f3f5f8; margin: 0; padding: 30px; }
        .container { max-width: 700px; margin: auto; background: white;
                     padding: 30px; border-radius: 12px; }
        h1 { color: #193b59; }
        label { display: block; margin-top: 15px; font-weight: bold; }
        input, select, textarea { width: 100%; padding: 11px; margin-top: 6px;
                                  box-sizing: border-box; border: 1px solid #ccc;
                                  border-radius: 6px; }
        button { margin-top: 20px; padding: 12px 20px; background: #193b59;
                 color: white; border: 0; border-radius: 6px; cursor: pointer; }
        a { color: #193b59; }
        .note { color: #555; font-size: 14px; }
    </style>
</head>
<body>
<div class="container">
    <h1>Wasatch Outfitters Collective</h1>
    <h2>Customer Support Center</h2>
    <p>Submit a support request and our system will help route your question.</p>

    <form action="/submit" method="POST">
        <label>Your Name</label>
        <input name="name" required>

        <label>Email Address</label>
        <input name="email" type="email" required>

        <label>Support Category</label>
        <select name="category">
            <option>Rental Availability</option>
            <option>Class Registration</option>
            <option>Late Fees</option>
            <option>Repair Status</option>
            <option>Other</option>
        </select>

        <label>How can we help?</label>
        <textarea name="message" rows="5" required></textarea>

        <button type="submit">Submit Request</button>
    </form>

    <p class="note">Our support system categorizes requests and identifies
    questions that may need employee assistance.</p>
    <p><a href="/admin">Employee Dashboard</a></p>
</div>
</body>
</html>
"""


RESULT_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Request Submitted</title>
    <style>
        body { font-family: Arial; background: #f3f5f8; padding: 30px; }
        .container { max-width: 650px; margin: auto; background: white;
                     padding: 30px; border-radius: 12px; }
        h1 { color: #193b59; }
        .result { background: #eef3f7; padding: 15px; border-radius: 8px; }
        a { color: #193b59; }
    </style>
</head>
<body>
<div class="container">
    <h1>Thank You, {{ name }}!</h1>
    <p>Your support request has been submitted.</p>
    <div class="result">
        <p><strong>Request Number:</strong> #{{ ticket_id }}</p>
        <p><strong>Assigned Category:</strong> {{ category }}</p>
        <p><strong>Suggested Response:</strong> {{ response }}</p>
        <p><strong>Human Review:</strong> {{ "Required" if escalation else "Not currently required" }}</p>
    </div>
    <p><a href="/">Submit Another Request</a></p>
</div>
</body>
</html>
"""


DASHBOARD_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>WOC Employee Dashboard</title>
    <style>
        body { font-family: Arial; background: #f3f5f8; padding: 25px; }
        .container { max-width: 1100px; margin: auto; background: white;
                     padding: 25px; border-radius: 12px; }
        h1 { color: #193b59; }
        table { width: 100%; border-collapse: collapse; }
        th, td { padding: 12px; border-bottom: 1px solid #ddd; text-align: left; }
        th { background: #193b59; color: white; }
        .alert { color: #a12b22; font-weight: bold; }
        a { color: #193b59; }
        button { padding: 7px 12px; cursor: pointer; }
    </style>
</head>
<body>
<div class="container">
    <h1>Employee Support Dashboard</h1>
    <p>Total Requests: {{ tickets|length }}</p>
    <p><a href="/">Customer Support Page</a></p>

    {% if tickets %}
    <table>
        <tr>
            <th>Request</th><th>Customer</th><th>Category</th>
            <th>Message</th><th>Review</th><th>Status</th><th>Action</th>
        </tr>
        {% for ticket in tickets %}
        <tr>
            <td>#{{ ticket.id }}</td>
            <td>{{ ticket.name }}<br>{{ ticket.email }}</td>
            <td>{{ ticket.category }}</td>
            <td>{{ ticket.message }}</td>
            <td class="{{ 'alert' if ticket.escalation else '' }}">
                {{ "Human Review" if ticket.escalation else "Automated Suggestion" }}
            </td>
            <td>{{ ticket.status }}</td>
            <td>
                <form action="/update/{{ ticket.id }}" method="POST">
                    <button type="submit">Mark Reviewed</button>
                </form>
            </td>
        </tr>
        {% endfor %}
    </table>
    {% else %}
    <p>No support requests have been submitted yet.</p>
    {% endif %}
</div>
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HOME_PAGE)

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form["name"].strip()
    email = request.form["email"].strip()
    message = request.form["message"].strip()

    category, response, escalation = analyze_request(message)

    # Generate an AI response only when human escalation is not required.
    if not escalation:
        response = generate_ai_response(message, category)

    ticket = {
        "id": len(tickets) + 1,
        "name": name,
        "email": email,
        "category": category,
        "message": message,
        "response": response,
        "escalation": escalation,
        "status": "Needs Review" if escalation else "Open"
    }

    tickets.append(ticket)

    return render_template_string(
        RESULT_PAGE,
        name=name,
        ticket_id=ticket["id"],
        category=category,
        response=response,
        escalation=escalation
    )

@app.route("/admin")
def admin():
    return render_template_string(DASHBOARD_PAGE, tickets=tickets)


@app.route("/update/<int:ticket_id>", methods=["POST"])
def update(ticket_id):
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            ticket["status"] = "Reviewed"
            ticket["escalation"] = False
            break

    return redirect(url_for("admin"))


if __name__ == "__main__":
    app.run(debug=True)
