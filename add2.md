Act as a **Senior Full-Stack Engineer and Product Architect**.

Upgrade the Career Platform to include **REAL COURSE REDIRECTION SYSTEM**.

---

# 🎯 MAIN GOAL

When user selects a course:

👉 Redirect to **actual course website (Coursera, Udemy, etc.)**
👉 No fake links
👉 Must feel like real product

---

# 🌐 COURSE DATA STRUCTURE

Each course must include:

* title
* platform (Coursera / Udemy / etc.)
* duration
* level
* skills_covered
* url (IMPORTANT 🔥)

---

## ✅ EXAMPLE DATA

```json
{
  "title": "Software Engineering Fundamentals",
  "platform": "Coursera",
  "duration": "3 months",
  "level": "Beginner",
  "skills": ["Programming", "OOP"],
  "url": "https://www.coursera.org/specializations/software-engineering"
}
```

---

# 🔗 REDIRECTION LOGIC

Frontend:

When user clicks:
👉 “Start Course” button

Execute:

```js
window.open(course.url, "_blank");
```

OR:

```js
window.location.href = course.url;
```

---

# 🧠 MATCH COURSES WITH USER SKILLS

Use:

* Skill gaps
* User interests
* Resume data

---

## LOGIC:

If user lacks:
👉 React

Recommend:
👉 React course

If user wants:
👉 Software Engineer

Recommend:
👉 Full stack / DSA / System Design

---

# 📊 DASHBOARD INTEGRATION

Modify dashboard:

Add:

### 📚 Recommended Courses Section

Each card shows:

* Course title
* Platform
* Duration
* Match score
* “Start Course” button

---

# 💼 USE THESE REAL PLATFORMS (MANDATORY 🔥)

Use at least 10–15 real sources:

1. Coursera
2. Udemy
3. edX
4. LinkedIn Learning
5. Google Career Certificates
6. AWS Training
7. Microsoft Learn
8. freeCodeCamp
9. Khan Academy
10. Simplilearn
11. Great Learning
12. Skillshare
13. DataCamp
14. Pluralsight
15. FutureLearn

---

# 🧠 COURSE MATCHING ENGINE

Score courses based on:

* Skill relevance
* Career goal
* Difficulty level

---

## OUTPUT FORMAT

Each course:

* Match Score (%)
* Why recommended
* Skills covered

---

# 🎨 UI REQUIREMENTS

Course cards must:

* Show platform logo
* Show rating (optional)
* Show difficulty
* Highlight match score

---

# ⚡ RULES

* No fake courses
* No dummy links
* Every course must redirect

---

# 🏆 FINAL GOAL

Build system where:

👉 User clicks course → lands on real platform
👉 Feels like Coursera/Internshala
👉 Helps user actually learn

This is NOT a demo.

👉 This is a real learning + career platform
