Act as a **Senior AI Engineer, Full Stack Developer, and UI/UX Designer**.

My internship page has major issues:

* Shows fake “Application Submitted” status
* No real application tracking
* Dataset is small and unrealistic
* UI color combination is poor and not professional

Your job is to **completely rebuild the Internship System into a real, scalable, and visually premium product**.

---

# 🎯 MAIN GOAL

Build a system where:

👉 Internships come from a **large realistic dataset (1000+ companies)**
👉 Application process is **real (redirect to official site)**
👉 No fake statuses
👉 UI is clean, modern, and premium

---

# 🧠 PART 1 — REMOVE FAKE APPLICATION SYSTEM

## ❌ REMOVE:

* “Application Submitted” fake message
* Fake tracking

---

## ✅ NEW SYSTEM:

When user clicks:

👉 “Apply Now”

Do:

```js
window.open(internship.apply_url, "_blank");
```

---

## TRACKING (REALISTIC):

After click:

👉 Show:

* “Redirected to official site”

Optional:

* Save:

  * internship_id
  * timestamp

---

# 🧠 PART 2 — ML-BASED INTERNSHIP SYSTEM 🔥

## DATA SOURCE:

Create large dataset (1000+ entries):

Each entry:

* Company
* Role
* Location
* Stipend
* Skills
* Apply URL

---

## ML LOGIC:

Use:

* Skill matching
* Keyword matching

---

## MATCH SCORE:

```text
Match Score =
(0.5 × Skill Match) +
(0.2 × Resume Score) +
(0.2 × Interest Match) +
(0.1 × Location Match)
```

---

## CLASSIFICATION:

Use ML to tag:

* Paid Internship
* Unpaid Internship

---

# 🏢 PART 3 — 1000+ COMPANY DATASET 🔥

Generate realistic companies from:

* Tech:
  Google, Microsoft, Amazon, Infosys, TCS

* Startups:
  Freshworks, Zoho, Razorpay

* Global:
  IBM, Accenture, Deloitte

* Product Companies

* Service Companies

---

## STRUCTURE:

Each internship:

```json
{
  "company": "Google",
  "role": "Software Intern",
  "location": "Remote",
  "stipend": "₹30,000/month",
  "skills": ["Python", "DSA"],
  "apply_url": "https://careers.google.com"
}
```

---

# 📊 PART 4 — INTERNSHIP PAGE UI (REAL)

Each card must show:

* Company name
* Role
* Location
* Stipend badge
* Match score
* Apply button

---

## ADD:

* “Why this internship?”
* “Missing skills”

---

# 🎨 PART 5 — UI COLOR FIX (IMPORTANT 🔥)

## ❌ CURRENT:

* Bad colors
* Unprofessional

---

## ✅ NEW COLOR SYSTEM:

### LIGHT MODE:

* Background: #f9fafb
* Card: #ffffff
* Primary: #2563eb
* Text: #111827

---

### DARK MODE (OPTIONAL):

* Background: #0f172a
* Card: #111827
* Accent: #3b82f6

---

## CARD STYLE:

```css
.card {
  background: white;
  border-radius: 12px;
  padding: 16px;
  border: 1px solid #e5e7eb;
  transition: 0.3s ease;
}

.card:hover {
  transform: translateY(-6px);
  box-shadow: 0 10px 25px rgba(0,0,0,0.1);
}
```

---

# ✨ PART 6 — PREMIUM UX ADDITIONS

Add:

* Filter:

  * Paid / Unpaid
  * Location

* Sort:

  * Match score
  * Latest

* Search bar

---

# ⚡ PART 7 — REAL DATA RULE

* No fake internships
* No fake statuses
* No fake apply system

Everything must:
👉 Redirect to real site

---

# 🏆 FINAL GOAL

Build a system where:

👉 User clicks internship → goes to real company site
👉 Recommendations feel accurate
👉 UI feels premium
👉 Dataset feels real

User should feel:

👉 “This is like Internshala / LinkedIn”

NOT:

👉 “This is fake demo data”
