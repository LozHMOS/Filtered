[README.md](https://github.com/user-attachments/files/26674565/README.md)
# 🔮 Filtered — Co-Parenting Communication Platform

> *Co-Parenting Communication, Redefined*

A Streamlit web prototype for **Filtered**, a purpose-built co-parenting communication platform designed to remove conflict, restore clarity, and protect families from harmful interactions.

---

## Running the App

### Prerequisites

- Python 3.9 or later
- pip

### Installation

```bash
pip install -r requirements.txt
```

### Start the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

---

## Demo Accounts

Two demo accounts are pre-configured. Click either button on the login screen, or sign in manually with:

| Account | Email | Password |
|---------|-------|----------|
| Alex Morgan (Parent A) | alex.morgan@email.com | `demo123` |
| Sam Taylor (Parent B) | sam.taylor@email.com | `demo123` |

Use the **Switch View** button in the sidebar to toggle between both perspectives during the demo.

---

## Features Covered

### MVP Screens (Fully Functional)
| Screen | Description |
|--------|-------------|
| **Login / Register** | Demo sign-in, account creation form |
| **Home / Dashboard** | Summary metrics, quick access, recent activity, upcoming events |
| **Messages / Compose** | Topic, title, body, response type, live draft check |
| **Messages / AI Review** | Simulated AI filter with approval, blocking, rewrite, and resubmit cycle |
| **Message Detail** | Full message view, reply, confirm, agree/reject, calendar link |
| **Roster / Create** | Date/range request, AI review flow |
| **Roster / Detail** | Accept/reject with reason, alternative date, calendar update |
| **Calendar** | Monthly view, shared + private events, add/delete private events |
| **AI Buddy** | Contextual co-parenting communication guidance |
| **Reports / Shared History** | Filterable audit trail |
| **Reports / Safeguarded Records** | Private blocked-message records |
| **Profile / Account** | Name, email, phone, password, 2FA toggle |
| **Profile / Children** | Child details, add child form |
| **Profile / Privacy Controls** | Address, phone, email visibility toggles |
| **Case Setup / Pairing** | Case details, invite code, join flow |

### Phase 2 Screens (Prototype Placeholders)
| Screen | Description |
|--------|-------------|
| **Agreements / Documents** | Document library with dummy data, upload placeholder |
| **Export Reports** | Export form placeholder |
| **Subscription Plans** | Plan comparison cards |
| **Billing / Account** | Accessible via Profile → Subscription tab |

---

## AI Filter Simulation

The AI filter engine simulates the production filtering behaviour using:

- **Keyword detection** — hostile, emotional, accusatory, and dismissive language patterns
- **Regex pattern matching** — phrase-level detection (e.g. "you never", "your fault")
- **Automated rewriting** — flagged terms replaced with neutral alternatives
- **Rejection reasons** — contextual, supportive feedback
- **Draft highlighting** — real-time flagging before submission

This provides a realistic representation of the production AI filter behaviour without requiring a live API connection.

---

## Deploying to GitHub / Streamlit Cloud

1. Push this folder to a GitHub repository
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub account
4. Select the repository and set `app.py` as the main file
5. Click **Deploy**

---

## Project Structure

```
filtered-app/
├── app.py            # Main Streamlit application
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

---

*Filtered prototype — built from the Filtered requirements specification v1.0*
