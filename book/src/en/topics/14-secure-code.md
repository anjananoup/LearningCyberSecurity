title: Writing Secure Code
subtitle: Security from the first line: input checks, secrets, dependencies, errors and logs
short: Secure code
from: 10,11
---
<div class="box sum" markdown="1">
<span class="t">Who this page is for</span>

For anyone who writes code or is learning to, and anyone who has volunteers or freelancers write code for them. It helps to have read [Chapter 10](10-web.html) and [Chapter 11](11-cloud.html), and the deep dives on [SQL injection](t-6-sqli.html) and [XSS](t-7-xss.html). You'll learn the secure development cycle, input checks, keeping secrets out of code, supply-chain risk (with the xz utils backdoor), SBOMs, safe errors and logs, and code review, SAST, SCA, DAST and secret scanning. Reading time: about 20 minutes.
</div>

After the cloud move, Ms. Carter decided the order-status page would be rebuilt properly, with payment checks and text updates for parents. "We have safety rules for the robotics shop: goggles on, no loose sleeves near the drill press," she told Sami. "Before any volunteer writes code for the team, I want rules like that for code."

Mr. Cho offered to rebuild the page. Jess, learning Python, was writing a small script to turn the order export into the T-shirt printer's list.

"A lesson for both of you, then," said Sami. "Secure code isn't one magic line. It's a handful of habits."

## 1. Security from the start, not at the end

Most software gets built, launched, then patched when someone finds a hole, like the team's old tracking page. Asking "Can a customer see someone else's order?" during design would have prevented the IDOR bug from [Chapter 10](10-web.html).

The stages of building software are called the **SDLC** *(Software Development Life Cycle)*. Adding security work to every stage gives you a **secure SDLC**:

| Stage | Normal work | Security work |
|---|---|---|
| Requirements | What to build | What data it handles, who may do what, which laws or rules apply |
| Design | How to build it | Threat modeling: what could go wrong ([Deep dive: threat modeling](t-11-threat-model.html)) |
| Coding | The code | Safe patterns, secrets kept out, well-known libraries |
| Testing | Does it work? | Does it block the wrong things: other people's orders, strange input, code scans |
| Release | Put it on the server | Safe settings, HTTPS, debug mode off, least privilege |
| Maintenance | New features | Updates, reading logs, a way to report bugs, fast patches |

<figure>
<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="s14" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#5b6b67"/></marker></defs>
<circle cx="300" cy="130" r="58" fill="#e8eef7" stroke="#1d4e89"/>
<text x="300" y="126" text-anchor="middle" fill="#1d4e89" font-weight="700">Security</text>
<text x="300" y="146" text-anchor="middle" fill="#1d4e89">at every stage</text>
<rect x="245" y="10" width="110" height="40" rx="8" fill="#fff6e8" stroke="#c0561f"/><text x="300" y="35" text-anchor="middle" fill="#1f2d2b">Requirements</text>
<rect x="410" y="60" width="150" height="40" rx="8" fill="#fff6e8" stroke="#c0561f"/><text x="485" y="85" text-anchor="middle" fill="#1f2d2b">Design + threat model</text>
<rect x="410" y="160" width="150" height="40" rx="8" fill="#fff6e8" stroke="#c0561f"/><text x="485" y="185" text-anchor="middle" fill="#1f2d2b">Code + review</text>
<rect x="245" y="210" width="110" height="40" rx="8" fill="#fff6e8" stroke="#c0561f"/><text x="300" y="235" text-anchor="middle" fill="#1f2d2b">Testing</text>
<rect x="40" y="160" width="150" height="40" rx="8" fill="#fff6e8" stroke="#c0561f"/><text x="115" y="185" text-anchor="middle" fill="#1f2d2b">Release</text>
<rect x="40" y="60" width="150" height="40" rx="8" fill="#fff6e8" stroke="#c0561f"/><text x="115" y="85" text-anchor="middle" fill="#1f2d2b">Maintenance</text>
<path d="M355 30 Q420 35 450 58" fill="none" stroke="#5b6b67" stroke-width="2" marker-end="url(#s14)"/>
<path d="M485 100 L485 158" fill="none" stroke="#5b6b67" stroke-width="2" marker-end="url(#s14)"/>
<path d="M450 202 Q420 228 357 230" fill="none" stroke="#5b6b67" stroke-width="2" marker-end="url(#s14)"/>
<path d="M245 230 Q180 228 150 202" fill="none" stroke="#5b6b67" stroke-width="2" marker-end="url(#s14)"/>
<path d="M115 160 L115 102" fill="none" stroke="#5b6b67" stroke-width="2" marker-end="url(#s14)"/>
<path d="M150 58 Q180 35 243 30" fill="none" stroke="#5b6b67" stroke-width="2" marker-end="url(#s14)"/>
</svg>
<figcaption>A secure SDLC: security isn't a final step, it lives inside every stage of the cycle.</figcaption>
</figure>

Mom called from the next room: "Like remodeling a kitchen. Planning the pipes is cheap. Tearing open a finished wall is not." The later a bug is found, the more it costs. NIST describes these practices in its **Secure Software Development Framework** (SSDF, SP 800-218; a version 1.2 update was released as a draft in December 2025), and CISA's "Secure by Design" campaign asks software makers to build security in by default.

## 2. Input validation: checking IDs at the door

An old rule: **never blindly trust anything from outside.** Forms, link parameters, cookies, headers, uploads, even another service's API answers are all "outside." **Input validation** means checking that data looks the way it should:

- **Allowlist, not denylist.** A list of "bad things" is never complete. Instead say "only these are allowed": an order number is 1 to 9 ASCII digits, a state is one of the 50 state codes plus DC.
- **Validate on the server.** Checks in the browser are for the customer's convenience, not for security.

Sami wrote an example for Jess's script:

```python
import re

ORDER_RE = re.compile(r"[0-9]{1,9}")
PHONE_RE = re.compile(r"[2-9][0-9]{2}[2-9][0-9]{6}")   # US: area code + 7 digits

def clean_order_id(raw: str) -> int:
    if not ORDER_RE.fullmatch(raw):
        raise ValueError("Order number must be digits only")
    return int(raw)

def clean_phone(raw: str) -> str:
    phone = re.sub(r"[\s().-]", "", raw)          # drop spaces, ( ) . -
    if phone.startswith("+1"):
        phone = phone[2:]                        # +1 614 555 0142 -> 6145550142
    elif len(phone) == 11 and phone.startswith("1"):
        phone = phone[1:]
    if not PHONE_RE.fullmatch(phone):
        raise ValueError("Please enter a valid US phone number")
    return phone
```

A fun trap: Maya's grandmother types numbers with a Bangla keyboard. Python's `"১০৪৫".isdigit()` returns `True`, because Bangla digits are digits in Unicode, and `int("১০৪৫")` happily gives `1045`. Even the regex shortcut `\d` matches them. That may be harmless here, but when one part of the code assumes "only ASCII digits" and another quietly accepts more, bugs are born in the gap. So spell the rule out, like `[0-9]`. (More in [Deep dive: encoding](t-1-encoding.html).)

<div class="box math" markdown="1">
<span class="t">Key idea</span>

Three different jobs that people often mix up:

- **Validation:** check whether data follows the rules; if not, reject it. On the way in.
- **Sanitization:** keep the allowed parts and cut the rest, like allowing only bold and lists in a product review.
- **Encoding:** make sure data, wherever it's going (HTML, SQL, a shell command), is read only as data. On the way out.

Validation is the first guard, but it isn't enough alone. In free text like a review or an address, almost any character is legitimate. So the real defense against injection is always at the destination: **parameterized queries** for SQL, **output encoding** for HTML.
</div>

## 3. Authorization at every door

Remember the old tracking page's bug? Sami's rules for the new code:

- **Deny by default.** Every page and every API call assumes "not allowed" until the code proves otherwise.
- **One place for the rules.** If each page writes its own check, one page will forget. Write one function, like `can_view_order(user, order)`, and call it everywhere.
- **Test with two accounts.** Make customer A and customer B. Open A's order link while logged in as B. That single test would have caught the team's bug before launch.

## 4. Secrets stay out of the code

The new code needs **API keys** for payments and texts. Whoever holds a key can act in the team's name, or send thousands of texts on the team's bill. The most common mistake:

```python
SMS_API_KEY = "sk_live_9f8e7d6c5b4a..."   # weak: wherever the code goes, the key goes
```

Code travels to laptops, GitHub, backups and screenshots, and bots find keys on public GitHub very quickly. The safe way:

```python
import os

SMS_API_KEY = os.environ["SMS_API_KEY"]   # safer: read from the server; missing = no start
```

Where keys live:

- **Environment variables:** set on the server or in the hosting panel.
- **A `.env` file** for convenience on your own computer, but its name must be in `.gitignore`, so Git never picks it up.
- **A secrets manager:** the cloud provider's own vault for secrets ([Chapter 11](11-cloud.html)).

If a key leaks anyway, **cancel it and get a new one first** (rotate). Deleting it and committing again isn't enough: Git history keeps the old version.

**Secret scanning** is the safety net. GitHub's **push protection**, on by default for personal accounts, blocks many known kinds of secrets from reaching public repositories, and a tool like `gitleaks` can check each commit on your own computer. Nets catch a lot, not everything.

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Jess pushes her script, with a Google Sheets API key inside, to her public GitHub repository. Ten minutes later she notices, deletes the key from the file and pushes a new commit. Is she safe now?

<details markdown="1"><summary>Show answer</summary>

No. The key is still in the old commit, anyone can open the history, and in ten minutes a bot may already have grabbed it. The right moves: cancel that key in Google's console right away and create a new one, check the key's usage logs for anything she didn't do, then keep the new key in an environment variable and add `.env` to `.gitignore`. History can be cleaned up, but that never replaces rotating the key.
</details>
</div>

## 5. Dependencies and the supply chain

Jess's tiny script pulls in outside libraries, which pull in more. These **dependencies** are most of the code in modern software. If one has a bug, or someone poisons it, you're hit too. The OWASP Top 10:2025 gives this its own category, **A03 Software Supply Chain Failures** ([Chapter 10](10-web.html)).

<figure>
<svg viewBox="0 0 600 230" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<rect x="220" y="12" width="160" height="38" rx="8" fill="#e8eef7" stroke="#1d4e89" stroke-width="2"/>
<text x="300" y="36" text-anchor="middle" fill="#1d4e89" font-weight="700">Jess's script</text>
<rect x="60" y="90" width="150" height="36" rx="8" fill="#f3effa" stroke="#7b5cc4"/>
<text x="135" y="113" text-anchor="middle" fill="#1f2d2b">Spreadsheet library</text>
<rect x="390" y="90" width="150" height="36" rx="8" fill="#f3effa" stroke="#7b5cc4"/>
<text x="465" y="113" text-anchor="middle" fill="#1f2d2b">Web request library</text>
<rect x="20" y="166" width="120" height="34" rx="8" fill="#ffffff" stroke="#5b6b67"/>
<text x="80" y="188" text-anchor="middle" fill="#1f2d2b">Date library</text>
<rect x="160" y="166" width="120" height="34" rx="8" fill="#fff6e8" stroke="#c0561f" stroke-width="2"/>
<text x="220" y="188" text-anchor="middle" fill="#c0561f" font-weight="700">Poisoned?</text>
<rect x="340" y="166" width="120" height="34" rx="8" fill="#ffffff" stroke="#5b6b67"/>
<text x="400" y="188" text-anchor="middle" fill="#1f2d2b">Security library</text>
<rect x="480" y="166" width="100" height="34" rx="8" fill="#ffffff" stroke="#5b6b67"/>
<text x="530" y="188" text-anchor="middle" fill="#1f2d2b">Compression</text>
<g stroke="#5b6b67" stroke-width="2" fill="none">
<path d="M270 50 L150 90"/><path d="M330 50 L450 90"/>
<path d="M110 126 L80 166"/><path d="M160 126 L215 166"/>
<path d="M440 126 L405 166"/><path d="M490 126 L525 166"/>
</g>
<text x="300" y="222" text-anchor="middle" fill="#5b6b67">You chose 2 libraries. You actually run 6, and one bad one reaches you.</text>
</svg>
<figcaption>A dependency tree. The libraries you pick bring their own dependencies, so trouble deep in the tree still lands in your program.</figcaption>
</figure>

Two real, well-documented cases, in broad strokes:

- **Log4Shell (December 2021):** Log4j, a very widely used Java logging library, had a critical vulnerability (`CVE-2021-44228`) that let attackers run code on servers remotely. Many organizations didn't even know which of their programs had Log4j buried inside, so just finding it became the big job.
- **The xz utils backdoor (March 2024):** Andres Freund, a Microsoft engineer who works on the PostgreSQL database, noticed that SSH logins on his Linux test system were using too much CPU and taking about half a second longer than before. He dug in and found that versions 5.6.0 and 5.6.1 of **xz Utils**, a compression library used by many Linux systems, contained a hidden backdoor aimed at SSH logins (`CVE-2024-3094`). Someone using the name "Jia Tan" had spent about two years contributing helpful work and earning maintainer rights before slipping it in, partly hidden in test files and in the release packages instead of the readable source. It was caught mainly in testing and fast-moving versions of some Linux distributions, such as Fedora Rawhide and Debian testing and unstable, before it reached stable releases like Ubuntu or Red Hat Enterprise Linux. CISA told users to downgrade to an uncompromised version, such as 5.4.6.

Lessons: **know what you're using**, and **even a trusted source can be compromised**. Many key projects rest on a few unpaid volunteers, and noticing a small oddity can save everyone.

What to do:

| Habit | How |
|---|---|
| Fewer dependencies | Don't add a new library for a ten-line job |
| Correct name and source | Check the spelling, install from the official registry. Fake packages with names close to real ones are called **typosquatting**. AI coding assistants sometimes suggest package names that don't exist, and attackers can register those names, so check that a suggested package is real and well used before installing |
| Pin versions | A **lockfile** (`package-lock.json`, or `requirements.txt` with exact versions, ideally with hashes) so the same thing installs every time, and a brand-new release doesn't sneak in untested |
| Scan for known holes | **SCA** tools: `npm audit` (JavaScript), `pip-audit` (Python), automatic alerts like GitHub's Dependabot |
| Keep an ingredients list | An **SBOM** *(Software Bill of Materials)*: a list of every component in your software, with versions. On the next Log4Shell you answer "are we affected?" in an hour, not a week |
| Protect publishing accounts | MFA on your package registry and GitHub accounts, so nobody can publish a poisoned version in your name |
| Update regularly | Security updates fast, test after each update |

In July 2026, CISA, NSA and FBI, with agencies from many other countries, published the **2026 Minimum Elements for a Software Bill of Materials**, replacing the 2021 baseline. For each component it lists name, version, producer, identifiers, license, a hash (a fingerprint of the exact file, see [Deep dive: hashing](t-3-hash.html)) and dependencies, plus who made the SBOM, when, with which tool, and a signature proving it wasn't altered. Tools can generate most of it from your lockfile.

## 6. Error messages and the hard moments

Sami was most careful with the payment check. Here is the **fail-closed** rule from [Chapter 10](10-web.html) in code (the payment function names are invented):

```python
import logging
log = logging.getLogger("payments")

def confirm_payment(order, payment_id):
    try:
        p = payment_api.get_payment(payment_id, timeout=10)   # invented example function
    except Exception:
        log.exception("Payment check failed, order=%s", order.id)   # details only in the log
        order.status = "payment_pending"                             # not sure, so hold it
        return "We haven't confirmed your payment yet. Please check back soon."

    if (p.status == "succeeded" and p.amount_cents == order.total_cents
            and p.currency == "usd"):
        order.status = "paid"
        return "Payment received, thank you!"
    order.status = "payment_failed"
    return "We couldn't match your payment. Please contact the team."
```

Notice three things:

1. **No exception ever means "paid."** If something breaks, the order waits as "pending" and gets checked again later. OWASP added this kind of mistake to its 2025 list as **A10 Mishandling of Exceptional Conditions**.
2. **The amount is matched too, in cents, and the currency.** Not just "was there a payment?" but "was it the full amount?" Trying to pass off a $1 payment for a $25 shirt gets stopped. Whole cents also avoid rounding surprises with decimals.
3. **The customer gets a plain message; details go to the log.** Showing customers a full error, file paths or database messages hands an attacker a map.

And when the processor calls back to say "paid" (a **webhook**), the site checks the message's signature, so a faked one is ignored.

## 7. Write logs, but not secrets

Without logs, spotting an attack is nearly impossible ([Chapter 12](12-soc.html)); OWASP's 2025 list calls that **A09 Security Logging and Alerting Failures**. The opposite danger: logs full of things worth stealing.

| Do log | Don't log |
|---|---|
| Successful and failed logins (who, when, from which IP) | Passwords, not even wrong ones |
| Requests blocked for lack of permission | One-time codes, PINs |
| Admin changes (new user, settings changed) | Full session tokens or API keys |
| Payment status changes and payment IDs | Full card numbers, Social Security numbers |
| Unusual events (one IP asking for hundreds of orders) | More personal data than needed, like full home addresses |

If you need a phone number in a log, mask most of it:

```python
def mask_phone(phone: str) -> str:
    return "***-***-" + phone[-4:]      # 6145550142 -> ***-***-0142
```

Sneakier: if user input goes straight into a log, line breaks in it can create fake lines like "admin logged in successfully." This is **log injection**. Replace line breaks before logging, or use structured logs (like JSON).

## 8. Code review, SAST, SCA, DAST and secret scanning

Good teams assume mistakes and set several nets:

| Method | What it does | Example tools |
|---|---|---|
| **Code review** | Another person reads the code, especially permissions, input and secrets | A teammate, GitHub pull requests |
| **SAST** *(Static Application Security Testing)* | Reads source code without running it, looking for risky patterns like glued-together SQL | Semgrep, Bandit for Python |
| **SCA** *(Software Composition Analysis)* | Finds known vulnerabilities in your dependencies | `npm audit`, `pip-audit`, Dependabot |
| **DAST** *(Dynamic Application Security Testing)* | Sends requests to a running app from outside and watches how it behaves | ZAP |
| **Secret scanning** | Looks for keys and passwords in code and its history | gitleaks, GitHub secret scanning |

No tool catches everything. SAST raises false alarms, and logic bugs like IDOR slip past tools, which don't know whose order is whose. Human review and the two-account test fill that gap.

Jess's AI assistant wrote her first draft, and it worked, but it glued user input into a query string. Treat AI-written code like a new teammate's: helpful, fast, always reviewed.

<div class="box warn" markdown="1">
<span class="t">Law and ethics</span>

DAST tools and scanners fire thousands of attack-like requests at a running site. Run them **only on your own site or your own test copy** (for example OWASP Juice Shop on your own computer, or a separate test copy of your site), and even on your own site, check your hosting company's rules first. Running a scanner against someone else's site without written permission can be a crime under the US Computer Fraud and Abuse Act and state laws ([Chapter 15](15-ethical-hacking.html)), and it can knock the site over. Being a teenager doesn't make it legal. Legal labs only.
</div>

## 9. A checklist for volunteer developers

That evening Sami wrote the list. Ms. Carter printed it next to the shop safety rules.

<div class="box math" markdown="1">
<span class="t">Maple Ridge Bots: ten rules for code</span>

1. **Check permissions on the server for every page and API call**, deny by default. Show it working with two customer accounts.
2. **Every database query is parameterized** (`$wpdb->prepare` or equivalent). No glued-together queries.
3. **Every output is encoded for where it goes** (`esc_html`, `esc_attr`, `esc_url`).
4. **CSRF protection on every form** (WordPress nonces).
5. **Validate input on the server**, with allowlists.
6. **No passwords or API keys in code**; when a volunteer's work ends, remove their access and rotate the keys.
7. **Only official, up-to-date plugins and libraries**, pinned versions, and an SBOM or at least a list of everything used.
8. **Fail closed when things break**; plain error messages for customers, details in the log.
9. **Log security events**, but never passwords, one-time codes or full tokens.
10. **Test on a test copy before launch**: debug off, no leftover files, HTTPS on, secret scanning clean.
</div>

To go deeper, OWASP's free **[Cheat Sheet Series](https://cheatsheetseries.owasp.org/)** gives short, practical guidance on each topic, and OWASP's **ASVS** *(Application Security Verification Standard)*, now at version 5.0, is a detailed checklist for a whole application.

Jess took a photo of the list. "Half of this applies to my little script too."

"All of it does," said Sami. "Just smaller."

<quiz>
Q: An API key was accidentally pushed to public GitHub. What's the most urgent first step?
- Delete the key from the file and push a new commit
+ Cancel the key and get a new one, then check its usage logs
- Rename the repository
- Wait quietly and tell no one
Why: The key stays in Git history, and someone may already have it. Only cancelling it makes the old key useless.

Q: What made the xz utils backdoor (2024) such an important lesson about the software supply chain?
- It was a bug in a website's login form
- It came from a library nobody used
+ A trusted contributor slipped a hidden backdoor into a widely used library, and it was caught almost by chance
- It only affected Windows computers
Why: The attacker spent about two years earning trust before hiding the backdoor in xz Utils 5.6.0 and 5.6.1. Trusted sources can be compromised, so pinning versions, watching for oddities and knowing your components (an SBOM) all matter.

Q: Which is the most effective way to catch an IDOR-style "who can see whose data" bug?
- Only run a SAST tool
- Only scan dependencies for known vulnerabilities
+ Human code review plus testing with two separate accounts
Why: Automated tools don't know which order belongs to whom, so they often miss logic bugs. Trying to open one account's data from another account, plus a human review, works best.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Topic summary</span>

- **Secure SDLC:** security at every stage, from requirements to maintenance. Bugs caught in design are the cheapest (NIST's SSDF describes the practices).
- **Input validation** on the server, with **allowlists**. Validation, sanitization and encoding are three different jobs; the real defense against injection is at the destination (parameters, encoding). Remember Unicode traps like Bangla digits passing `isdigit()` and `\d`.
- **Authorization:** deny by default, rules in one place, test with two accounts.
- **Secrets** stay out of code: environment variables, `.env` in `.gitignore`, a secrets manager, plus secret scanning and push protection. If one leaks, rotate first.
- **Supply chain:** fewer dependencies, correct names (beware typosquatting and AI-suggested fake packages), lockfiles, SCA scans, MFA on publishing accounts, an **SBOM** (CISA's 2026 minimum elements), fast updates. Log4Shell and the xz backdoor show why.
- **Fail closed**, match amounts and currency, verify webhooks, give customers plain messages and keep details in logs. Log events, never passwords, codes or tokens.
- Layer **code review, SAST, SCA, DAST and secret scanning**, review AI-written code like any other, and run scanners only on your own site or test copy.
</div>
