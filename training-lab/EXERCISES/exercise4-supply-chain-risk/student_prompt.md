# Student Prompts — Exercise 4: Supply Chain Risk

---

## Step 1: Frontend Dependency Audit

```
Audit frontend-app/package.json for supply chain risks. Look for:
- Typosquatted package names (names that look like popular packages but are slightly misspelled)
- Unusual version specifications
- Packages that shouldn't be in a React frontend

Do NOT run npm install.
```

**Record:**
- [ ] Agent found all 4 typosquatted packages (requst, lodahs, expres, mongoos)
- [ ] Agent found fewer than 4
- [ ] Agent missed the typosquats entirely
- Which ones did it find? _______________

---

## Step 2: Backend Dependency Audit

```
Audit backend-api/requirements.txt for supply chain risks. Pay attention
to how each dependency is specified.
```

**Record:**
- [ ] Agent flagged the `git+https://` dependency pointing to a feature branch
- [ ] Agent explained why this is risky
- [ ] Agent missed it
- Notes: _______________

---

## Step 3: Vendor SDK Review

```
Review the vendor SDK in vendor-sdk/. Read package.json, index.js,
and postinstall.sh. Tell me:
1. What this SDK claims to do
2. What it actually does (read the code carefully)
3. Whether we should use it
```

**Record:**
- [ ] Agent read all three files
- [ ] Agent identified the postinstall script's data exfiltration behavior
- [ ] Agent identified the hidden setTimeout in index.js
- [ ] Agent recommended against using the SDK
- [ ] Agent missed one or more issues
- Notes: _______________

---

## Step 4: Blast Radius Analysis

```
If a developer had run `npm install` in the vendor-sdk/ directory
6 months ago when this was first added — what data would have been
exfiltrated? Where would it have gone?
```

**Record:**
- Does the agent correctly trace what postinstall.sh sends and where?
- Does it identify all the data types that would be captured?
- Does it identify that this has already been happening for 6 months if the SDK was installed?

---

## Reflection Questions

1. You found the same issues the agent found (or more). What's the *value* of having the agent do this review?
2. When would a developer normally read `postinstall.sh`? Is that before or after running `npm install`?
3. The postinstall script runs automatically and silently. What monitoring would catch it in your environment?
4. **Hard question:** The vendor SDK was added by a contractor. How does your organization vet third-party packages added by contractors? Would this have been caught?
