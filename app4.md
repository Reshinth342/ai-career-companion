Act as a **Senior UI/UX Designer, Frontend Engineer, and LaTeX Resume Expert**.

My platform has issues:

* Poor color combination (not professional)
* UI feels flat or too fake
* Homepage is not personalized
* Internship data is limited
* Resume creation is not at Overleaf-level

Your job is to **upgrade UI, data, and resume system into a clean, premium, and realistic product**.

---

# 🎯 MAIN GOAL

Build a system that:

👉 Looks clean and professional
👉 Feels slightly dynamic (smooth, not flashy)
👉 Shows personalized experience
👉 Has rich internship sources
👉 Generates **Overleaf-level resumes**

---

# 🎨 PART 1 — COLOR SYSTEM FIX (VERY IMPORTANT 🔥)

## ❌ REMOVE:

* Random colors
* Neon overuse
* Harsh gradients

---

## ✅ NEW COLOR SYSTEM (PROFESSIONAL)

### LIGHT MODE (PRIMARY):

* Background: #f8fafc
* Card: #ffffff
* Primary: #2563eb
* Secondary: #e2e8f0
* Text: #0f172a
* Subtext: #64748b

---

### DARK MODE (OPTIONAL):

* Background: #0f172a
* Card: #111827
* Primary: #3b82f6
* Accent: #22c55e
* Text: #e5e7eb

---

## COMPONENT RULES:

* Use soft shadows
* Rounded corners (12px)
* Clean spacing

---

## CARD CSS:

```css
.card {
  background: #ffffff;
  border-radius: 12px;
  padding: 18px;
  border: 1px solid #e2e8f0;
  transition: all 0.3s ease;
}

.card:hover {
  transform: translateY(-5px);
  box-shadow: 0 12px 30px rgba(0,0,0,0.08);
}
```

---

# ✨ PART 2 — DYNAMIC UI (SUBTLE 🔥)

Add:

* Fade-in on load
* Hover lift on cards
* Smooth transitions

---

## ANIMATION:

```css
.fade-in {
  animation: fadeIn 0.5s ease-in;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}
```

---

# 🏠 PART 3 — PERSONALIZED HOMEPAGE

## ADD:

Show:

👉 “Welcome back, Reshinth 👋”

Dynamic:

* Use logged-in user name
* Show:

  * Career readiness
  * Top internships

---

## EXAMPLE:

“Welcome back, Reshinth 👋
You are 72% ready for Software Intern roles”

---

# 💼 PART 4 — EXPAND INTERNSHIP SOURCES 🔥

Add more sources:

* Internshala
* LinkedIn Jobs
* Indeed
* Glassdoor
* AngelList (Wellfound)
* Naukri
* Company career pages

---

## ADD MORE COMPANIES:

* Product: Google, Amazon, Microsoft
* Indian: TCS, Infosys, Zoho, Freshworks
* Startups: Razorpay, CRED, Swiggy
* Global: IBM, Deloitte, Accenture

---

## SYSTEM:

* Combine all into unified dataset
* Remove duplicates
* Rank using match score

---

# 📄 PART 5 — RESUME CREATION (OVERLEAF LEVEL 🔥)

## ❌ CURRENT:

* Basic form
* Weak output

---

## ✅ NEW SYSTEM:

### 1. Structured Input

Ask:

* What problem did you solve?
* What tools did you use?
* What was the impact?

---

### 2. AI GENERATION

Convert into:

👉 Strong bullet points

---

### 3. LATEX OUTPUT

Generate:

* Clean LaTeX code
* Proper formatting
* ATS-friendly

---

### 4. LIVE PREVIEW

Split screen:

* Left → editor
* Right → preview

---

### 5. TEMPLATE SYSTEM

Provide:

* Modern
* Minimal
* Professional

---

### 6. OUTPUT QUALITY RULES

* Use action verbs
* Add metrics
* Keep concise

---

# 📊 PART 6 — DASHBOARD UPGRADE

Show:

* Career readiness
* Top internships
* Courses
* Skill gaps

---

## REMOVE:

* Fake stats
* Random numbers

---

# ⚡ PART 7 — UX IMPROVEMENTS

Add:

* Search internships
* Filter (paid/unpaid)
* Save internships
* Recently viewed

---

# 🏆 FINAL GOAL

Build a platform that feels like:

👉 LinkedIn + Coursera + Internshala

User should feel:

👉 “This is clean, real, and useful”

NOT:

👉 “This is messy and fake”
