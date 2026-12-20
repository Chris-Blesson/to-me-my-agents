# Handbook contradictions

**There are four contradictions to fix before Monday.** In the first two, an employee who follows one policy breaks the security policy. The other two give different deadlines for the same thing.

| # | Conflict | Severity | Who decides | Suggested fix |
|---|---|---|---|---|
| 1 | Own laptop: reimbursed, or banned | **Critical** | IT Security + Finance | Remove the own-laptop benefit |
| 2 | Working abroad: 60 days, or not at all | **Critical** | IT Security + HR | Withdraw the 60 days until IT can support it |
| 3 | Leave notice for remote staff: 2 weeks, or 4 | **High** | HR | Two weeks for everyone |
| 4 | Claim deadline for home-office purchases: 30 days, or 90 | **Medium** | Finance + HR | Keep 90 days as a named exception |

The fixes are recommendations. Each one changes a policy, so the owner should confirm it. Nothing in `handbook/` has been edited.

---

## 1. Own laptop: reimbursed, or banned (Critical)

> "Employees who prefer to work on their **own laptop** may buy one and claim up to ₹60,000 every three years. The laptop remains the employee's property and may be used for all company work."

`handbook/expenses.md`, §4 Equipment

> "Company data may only be accessed from **company-issued devices** managed by IT. Personal laptops, tablets and phones must not be used for company work or to access company systems, with no exceptions."

`handbook/it-security.md`, §1 Devices

**Why they conflict:** Expenses says the laptop is the employee's own property and can be used for all company work. IT Security bans exactly that, "with no exceptions".

**Why it matters:** Someone could spend up to ₹60,000 in good faith on a laptop they aren't allowed to use. The company would be paying for a security breach, or refusing a claim its own handbook invited.

**Suggested fix:** Let the security rule win. Replace Expenses §4 with:

> "Laptops for company work are issued by IT. Personal laptops may not be used for company work (see IT Security Policy, section 1) and are not reimbursed."

**If the company wants to keep the benefit:** change both policies so that IT must approve, enrol and manage the laptop before use, and remove "with no exceptions" from IT Security §1.

---

## 2. Working abroad: 60 days, or not at all (Critical)

> "Employees may work from outside India for up to **60 days per calendar year**, provided they inform their manager and HR at least two weeks before travelling."

`handbook/remote-work.md`, §3 Working from another country

> "Company systems may only be accessed from within India. Access from any other country is blocked and must not be attempted, including through a VPN."

`handbook/it-security.md`, §3 Network access

**Why they conflict:** Remote Work allows work from abroad after giving notice. IT Security forbids the system access that almost any such work needs. Remote Work doesn't mention the block or tell people to contact IT.

**Why it matters:** Someone could give the required notice, travel, and find themselves locked out. If they try to log in, they break the security policy.

**Suggested fix:** Publish the stricter rule for now, because the 60 days can't work while access is blocked. Replace Remote Work §3 with:

> "Company systems cannot be accessed from outside India (see IT Security Policy, section 3), so remote work from another country is not currently available."

**If the company wants to keep the 60 days:** IT first needs a way to allow access from abroad. Then add "and obtain IT Security's written approval" to Remote Work §3, and "except where IT Security has approved access in advance" to IT Security §3.

**Check at the same time:** IT Security §3 has no exception for business trips either. If staff travel abroad for work, they are also locked out.

---

## 3. Leave notice for remote staff: 2 weeks, or 4 (High)

> "Planned leave must be requested in the HR portal at least **two weeks** before the first day of leave. This applies to all employees regardless of location or working arrangement."

`handbook/leave-policy.md`, §2 Requesting leave

> "Because cover is harder to arrange remotely, remote employees must request planned leave at least **four weeks** in advance."

`handbook/remote-work.md`, §2 Leave for remote employees

**Why they conflict:** Four weeks can't be read as a special case for remote staff, because the Leave Policy says two weeks applies "regardless of location or working arrangement".

**Why it matters:** A remote employee who asks three weeks ahead is on time under one policy and late under the other. Managers will decide differently, and remote staff may see the longer notice as unfair. There is no security or direct financial risk.

**Suggested fix:** Use two weeks for everyone. Replace the second sentence of Remote Work §2 with:

> "Planned leave is requested in the same way and with the same notice as for all employees (see Leave Policy, section 2)."

**If HR wants four weeks for remote staff:** change the Leave Policy sentence to "This applies to all employees except remote employees, who must give four weeks' notice (see Remote Work Policy, section 2)". Also define "remote employee", since Remote Work §1 covers anyone working remotely "up to five days a week".

---

## 4. Claim deadline for home-office purchases: 30 days, or 90 (Medium)

> "All expense claims, of any kind, must be submitted within **30 days** of the expense. Late claims are not reimbursed."

`handbook/expenses.md`, §2 Deadline

> "Claims must be submitted within **90 days** of purchase with the invoice."

`handbook/remote-work.md`, §4 Home-office stipend

**Why they conflict:** The 90 days can't be read as an exception, because Expenses covers claims "of any kind".

**Why it matters:** Someone who claims for a desk on day 45 is on time under one policy and refused under the other. The amount is limited to ₹15,000 a year per person, but these disputes are likely to recur.

**Suggested fix:** Keep the 90 days, so nobody loses money by following the Remote Work Policy. Change Expenses §2 to:

> "All expense claims must be submitted within 30 days of the expense, except home-office stipend claims, which must be submitted within 90 days of purchase (see Remote Work Policy, section 4). Late claims are not reimbursed."

**If Finance wants one deadline:** change "90 days" to "30 days" in Remote Work §4.

---

## Checked and not contradictions

- **Annual leave:** "eighteen (18) days" (Leave §1) and "18 days a year" (Remote Work §2) are the same entitlement.
- **Two weeks' notice for travel abroad** (Remote Work §3) and **for leave** (Leave §2) cover different things: working abroad and taking time off.
- **₹15,000 a year** (Remote Work §4) and **₹60,000 every three years** (Expenses §4) cover different items: a chair, desk or monitor, and a laptop.
- **"The invoice"** (Remote Work §4) and **"an itemised invoice"** plus manager approval (Expenses §1) are compatible. The stipend section is just less detailed.
- **Buying a monitor** (Remote Work §4) doesn't break the device ban (IT Security §1), which names laptops, tablets and phones.

**Scope:** this compares the four policies with each other. It doesn't check them against employment, tax or data-protection law.
