Act as a **Senior Full-Stack Engineer and Authentication Specialist**.

My application has a critical login issue:

* Clicking “Sign In” or “Get Started” does not always work
* Login works once (after some check like antigravity), then fails
* Session is not consistent
* Sometimes user is not redirected properly
* Authentication state is not maintained

Your job is to **debug and fix the authentication system completely**.

---

# 🎯 MAIN GOAL

Build a **stable, reliable login system** where:

👉 User can login every time
👉 Session persists correctly
👉 Redirect works properly
👉 No random failures

---

# 🔍 PART 1 — DEBUG THE ISSUE

Check for:

* Broken event handlers on buttons
* Multiple redirects happening
* Missing `preventDefault()`
* Token not stored correctly
* Token overwritten or cleared
* Race conditions in login flow

---

# 🔐 PART 2 — AUTH FLOW (FIX PROPERLY)

## REQUIRED FLOW:

1. User clicks “Sign In”
2. Authentication happens (Google or custom)
3. Backend verifies user
4. Backend returns JWT token
5. Frontend stores token
6. User redirected to dashboard

---

# 💾 PART 3 — TOKEN STORAGE (CRITICAL 🔥)

Store token in:

```js
localStorage.setItem("token", token);
```

---

## ON APP LOAD:

Check:

```js
const token = localStorage.getItem("token");

if (token) {
  // user logged in
} else {
  // redirect to login
}
```

---

# 🔄 PART 4 — FIX REDIRECT ISSUE

Ensure:

* After login → redirect ONLY ONCE
* Use:

```js
window.location.href = "/dashboard";
```

OR React Router:

```js
navigate("/dashboard");
```

---

# 🚫 PREVENT MULTIPLE CALLS

Make sure login API is called only once:

```js
if (loading) return;
```

---

# 🧠 PART 5 — BUTTON FIX

Ensure buttons work:

```js
<button onClick={handleLogin}>
  Sign In
</button>
```

---

## IMPORTANT:

If inside form:

```js
const handleLogin = (e) => {
  e.preventDefault();
};
```

---

# ⚠️ PART 6 — FIX “WORKS ONCE THEN FAILS” BUG

Possible causes:

* Token expires
* Token overwritten
* localStorage cleared
* State not updated

---

## FIX:

* Always read token from localStorage
* Do NOT rely only on React state

---

# 🔄 PART 7 — SESSION CHECK (ON EVERY PAGE)

Add:

```js
useEffect(() => {
  const token = localStorage.getItem("token");

  if (!token) {
    window.location.href = "/";
  }
}, []);
```

---

# 🧪 PART 8 — TEST CASES

Verify:

1. Click Sign In → works
2. Refresh page → still logged in
3. Open new tab → still logged in
4. Logout → clears session
5. Login again → works

---

# 🔥 PART 9 — ERROR HANDLING

Show proper errors:

* Login failed
* Network error

---

# ⚡ PART 10 — FINAL FIX

Make authentication:

* Stable
* Persistent
* Predictable

---

# 🏆 FINAL GOAL

User should:

👉 Click Sign In → always works
👉 Stay logged in
👉 Navigate smoothly

NOT:

👉 Works once then breaks
