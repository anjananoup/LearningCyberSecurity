title: Web App Security
subtitle: Change one number, see a stranger's address: how websites break and how to fix them
short: Web app security
---
At 10:30 on a Thursday night an email landed in the team inbox. Maya read it twice, then carried her laptop to the kitchen table, where Mom was finishing a client's invoices.

> Hi Maya, this is David Cho, Ethan's dad. Tonight I typed my order number into the order-status page from my receipt and got one digit wrong: 1044 instead of 1045. The page showed another family's name, phone number, home address and what they bought. I closed it right away and saved nothing. I'm a software developer and I recognize this kind of bug, so I wanted you to know privately. David

Mom took off her reading glasses. "So our order book is lying open on the front counter, and anyone can flip the pages?"

Maya pulled up one of her own old orders:

`https://mapleridgebots.example/order-status/?order=1045`

She changed the last digit by one. A stranger's name and street address filled the screen. She closed the tab immediately and wrote nothing down. Then she video-called Sami.

"Mr. Cho is right," Sami said. "It's a very common bug. Tonight, two things: shut that page off, and thank him. I'll come over tomorrow."

Within the hour the order-status page was replaced by one line: "For order updates, email orders@mapleridgebots.example." Maya replied to Mr. Cho: "Thank you for telling us privately. We've turned that page off while we fix it. Please don't share anyone's details."

## What a web app actually is

Saturday morning Sami arrived with donuts, and Jess came over with her notebook. "Your site isn't just a brochure," Sami began. "Parents log in, order, check old orders, post on the supporter wall. A site that does things with people is a **web application**, or web app."

A web app has three main parts:

| Part | What it does | School comparison |
|---|---|---|
| **Browser** | Runs on the visitor's phone or computer, shows pages, sends forms | A student at the front-office window |
| **Server and app code** | Takes each request and decides by the rules: who may see what, who may do what | The office staff behind the window |
| **Database** | Stores orders, customers, products | The locked filing cabinet of student records |

On mapleridgebots.example the browser talks to WordPress and WooCommerce (PHP code on the server), and the data lives in a MySQL database. Card payments never touch that database; they go to the payment processor, so no card numbers were exposed. Browser and server trade HTTP requests and responses, as in [Chapter 4](04-internet.html).

<figure>
<svg viewBox="0 0 600 230" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="a10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#5b6b67"/></marker></defs>
<rect x="20" y="60" width="140" height="90" rx="10" fill="#e8eef7" stroke="#1d4e89"/>
<text x="90" y="95" text-anchor="middle" fill="#1d4e89" font-weight="700">Browser</text>
<text x="90" y="118" text-anchor="middle" fill="#1f2d2b">a parent's phone</text>
<rect x="230" y="60" width="150" height="90" rx="10" fill="#fff6e8" stroke="#c0561f"/>
<text x="305" y="95" text-anchor="middle" fill="#c0561f" font-weight="700">Server + code</text>
<text x="305" y="118" text-anchor="middle" fill="#1f2d2b">WordPress, PHP</text>
<rect x="450" y="60" width="130" height="90" rx="10" fill="#f3effa" stroke="#7b5cc4"/>
<text x="515" y="95" text-anchor="middle" fill="#7b5cc4" font-weight="700">Database</text>
<text x="515" y="118" text-anchor="middle" fill="#1f2d2b">MySQL</text>
<line x1="160" y1="85" x2="228" y2="85" stroke="#5b6b67" stroke-width="2" marker-end="url(#a10)"/>
<line x1="228" y1="125" x2="162" y2="125" stroke="#5b6b67" stroke-width="2" marker-end="url(#a10)"/>
<line x1="380" y1="85" x2="448" y2="85" stroke="#5b6b67" stroke-width="2" marker-end="url(#a10)"/>
<line x1="448" y1="125" x2="382" y2="125" stroke="#5b6b67" stroke-width="2" marker-end="url(#a10)"/>
<text x="194" y="45" text-anchor="middle" fill="#1f2d2b">HTTP request</text>
<text x="194" y="28" text-anchor="middle" fill="#5b6b67" font-size="12">+ cookie (session token)</text>
<text x="194" y="175" text-anchor="middle" fill="#1f2d2b">HTML page</text>
<text x="414" y="45" text-anchor="middle" fill="#1f2d2b">SQL query</text>
<text x="414" y="175" text-anchor="middle" fill="#1f2d2b">data</text>
<text x="300" y="215" text-anchor="middle" fill="#c0561f" font-weight="700">Every security decision belongs in the middle box: the server</text>
</svg>
<figcaption>The three parts of a web app. Anything in the browser's hands, the visitor can change. So the server decides who sees what.</figcaption>
</figure>

### Cookies and sessions: how the server remembers you

Jess frowned. "Once I log in, how does the site know it's still me on the next page?"

"HTTP has no memory," Sami said. "So after you log in, the server gives your browser a long random token, a **session ID**. The browser keeps it in a **cookie** and sends it with every later request."

> It's a coat-check ticket. You hand over your coat once, get a numbered ticket, and later the ticket alone gets your coat back. Nobody asks your name again. And if someone else gets your ticket, they get your coat.

In [Chapter 9](09-malware.html), the infostealer on Leo's laptop stole exactly these tickets to get into the team's Google account without a password or code.

## Where the bug was: broken access control

Sami opened the code for the order-status page. A team alum had written it two years ago as a small custom plugin, before graduating. The heart of it looked roughly like this:

```php
// WEAK code (simplified): only checks that the order exists
$order = wc_get_order( $_GET['order'] );
show_order_details( $order );   // nobody checks whose order it is
```

"See it? The server asks only one question: 'Is there an order number 1044?' Yes? Then show it. It never asks: 'Does this order belong to the person asking?'"

Mom shook her head. "In my business, every client has a folder in my cabinet. If someone walked in and said 'give me folder 1044,' I wouldn't hand it over just because they read the number off the tab. I'd check it's theirs."

"Exactly. Remember [Chapter 2](02-password.html)? **Authentication** is 'who are you?' **Authorization** is 'what are you allowed to do?' The site knew who Mr. Cho was, because he was logged in. What it never checked was which orders he was allowed to see."

<div class="box math" markdown="1">
<span class="t">Key idea</span>

**Broken access control**: a user can see data or do things they have no permission for. Seeing someone else's order, opening an admin page as a regular customer, editing another person's profile.

A very common form is **IDOR** (Insecure Direct Object Reference): a link or form carries an object's number directly (order 1045, invoice 337), and the server neither blocks changing it nor checks ownership. In APIs the same bug is called **BOLA**, Broken Object Level Authorization.
</div>

### The fix: check ownership on the server, every time

Sami rewrote the code like this:

```php
// FIXED code: require login, then check this order belongs to this customer
if ( ! is_user_logged_in() ) {
    auth_redirect();                 // send to the login page
}
$order = wc_get_order( absint( $_GET['order'] ?? 0 ) );
if ( ! $order || $order->get_customer_id() !== get_current_user_id() ) {
    wp_die( 'Order not found', '', array( 'response' => 404 ) );
}
show_order_details( $order );
```

Notice three things:

1. **The check happens on the server.** Hiding the number from the link or not showing a button is not protection. Whatever is in the browser, the user can change.
2. **Someone else's order says "not found."** A message like "this isn't yours" confirms the order exists. A plain "not found" gives nothing away.
3. **The default answer is no.** Until it's proven you're allowed, you don't get it. This is called **deny by default**.

<figure>
<svg viewBox="0 0 600 270" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="b10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#5b6b67"/></marker></defs>
<text x="300" y="22" text-anchor="middle" fill="#1f2d2b" font-weight="700">Mr. Cho (owner of order 1045) asks for ?order=1044</text>
<rect x="20" y="45" width="270" height="200" rx="10" fill="#fff6e8" stroke="#c0561f"/>
<text x="155" y="70" text-anchor="middle" fill="#c0561f" font-weight="700">Before: no check</text>
<rect x="45" y="85" width="220" height="40" rx="6" fill="#ffffff" stroke="#5b6b67"/>
<text x="155" y="110" text-anchor="middle" fill="#1f2d2b">Does order 1044 exist? Yes</text>
<line x1="155" y1="125" x2="155" y2="160" stroke="#5b6b67" stroke-width="2" marker-end="url(#b10)"/>
<rect x="45" y="165" width="220" height="55" rx="6" fill="#ffffff" stroke="#c0561f" stroke-width="2"/>
<text x="155" y="188" text-anchor="middle" fill="#c0561f" font-weight="700">Shows a stranger's name,</text>
<text x="155" y="208" text-anchor="middle" fill="#c0561f">phone and address</text>
<rect x="310" y="45" width="270" height="200" rx="10" fill="#e8eef7" stroke="#2e8b57"/>
<text x="445" y="70" text-anchor="middle" fill="#2e8b57" font-weight="700">After: ownership check</text>
<rect x="335" y="85" width="220" height="40" rx="6" fill="#ffffff" stroke="#5b6b67"/>
<text x="445" y="102" text-anchor="middle" fill="#1f2d2b">Is this Mr. Cho's order?</text>
<text x="445" y="118" text-anchor="middle" fill="#1f2d2b">No</text>
<line x1="445" y1="125" x2="445" y2="160" stroke="#5b6b67" stroke-width="2" marker-end="url(#b10)"/>
<rect x="335" y="165" width="220" height="55" rx="6" fill="#ffffff" stroke="#2e8b57" stroke-width="2"/>
<text x="445" y="188" text-anchor="middle" fill="#2e8b57" font-weight="700">"Order not found"</text>
<text x="445" y="208" text-anchor="middle" fill="#2e8b57">(404)</text>
</svg>
<figcaption>IDOR before and after. The server must ask not just "does this exist?" but "does this belong to the person asking?" on every request.</figcaption>
</figure>

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Leo suggests: "Instead of order numbers like 1045, let's use long random ones like `8f3a91c2e7`. Nobody can guess those." Does that solve the problem?

<details markdown="1"><summary>Show answer</summary>

Not fully. Random IDs make guessing much harder, which is a good extra layer. But if an ID ever leaks (a screenshot, a shared link, a shipping text, browser history), whoever has it can see the order. The real fix is the ownership check on the server. A random ID is an extra latch on the door, not a replacement for the lock.
</details>
</div>

### Did someone already flip through the book?

The hole was closed, but Sami had Maya download the web server's **logs**, which record each request's time, IP address and page. Mr. Cho's two requests were there. But four days earlier, one address, `203.0.113.45`, had requested orders 700 through 1030 in ten minutes (the story's numbers).

Mom sat down hard. "So someone may have three hundred families' names, phone numbers and home addresses?"

"Probably," Sami said. "And we know what usually comes next, from [Chapter 3](03-phishing.html). A text to a parent: 'Maple Ridge Robotics: your T-shirt delivery failed, pay $4.99 shipping by Venmo.' It sounds real, because the scammer knows their name and exactly what they ordered."

So Ms. Carter brought in the school's administration, since the school has its own incident rules and state law may require notifying people when some personal information leaks ([Chapter 13](13-incident.html), [Chapter 14](14-risk-law.html)). Families got an honest message: a bug exposed some order details; it's fixed; the team will never ask you to pay by text or phone; report anything suspicious. Honesty protects trust and blunts the scam before it starts.

## The OWASP Top 10: the web's biggest risks

"What other bugs like this are there?" Jess asked.

"There's a list for that. **OWASP**, the Open Worldwide Application Security Project, is a nonprofit community working on application security. Its best-known project, the **OWASP Top 10**, ranks the most serious web app risks using testing data from many organizations plus a community survey. The current edition is 2025."

| # | Risk | What it means | How it could look on our site |
|---|---|---|---|
| A01 | Broken Access Control | Permission checks missing or broken | Change the order number, see a stranger's address (our bug) |
| A02 | Security Misconfiguration | Wrong or sloppy settings | Debug mode on, a backup file open to everyone |
| A03 | Software Supply Chain Failures | Bugs or poison in parts others built | An outdated or cracked plugin |
| A04 | Cryptographic Failures | Missing or weak encryption | Login without HTTPS, passwords stored as plain text |
| A05 | Injection | Input treated as code | SQL injection in the search box, XSS on the supporter wall |
| A06 | Insecure Design | The flaw is in the plan itself | A discount code that works unlimited times |
| A07 | Authentication Failures | Weak login and session handling | Username `admin`, weak password, unlimited guesses |
| A08 | Software or Data Integrity Failures | Trusting code or data without checking | Installing an "update" from an unverified source |
| A09 | Security Logging and Alerting Failures | No logs, or nobody alerted | 300 orders scraped and nobody noticed for four days |
| A10 | Mishandling of Exceptional Conditions | Unsafe behavior when things go wrong | Treating an order as paid when the payment check times out |

The full list with details is at [owasp.org/Top10](https://owasp.org/Top10/). Compared with the 2021 edition, the order and some names changed: software supply chain failures and mishandling of exceptional conditions are new entries, and server-side request forgery (SSRF), which had its own spot in 2021, is now counted under A01. Broken access control is still number one.

Mom looked at the table. "So the world's number-one bug was in our T-shirt shop. At least we're on trend."

<div class="box warn" markdown="1">
<span class="t">Law and ethics</span>

This chapter shows attack ideas and textbook examples so you can understand and prevent them. **Trying them on a website without permission is a crime**, under the US Computer Fraud and Abuse Act, state laws, and the laws of almost every other country. Being a teenager doesn't make it legal, and "I was just looking" or "I didn't hurt anything" is not a defense.

Mr. Cho mistyped one number, saw the bug, stopped and reported it. That is the right behavior. Someone who deliberately walks through hundreds of numbers and downloads the data is stealing.

Practice only in places built for it: **OWASP Juice Shop** and **DVWA** on your own computer, and the online labs of the **PortSwigger Web Security Academy**. Legal labs only.
</div>

## Injection: when input becomes a command

When someone types "hoodie" into the site's search box, the code sends the database a question in **SQL** (Structured Query Language):

```sql
SELECT * FROM products WHERE name LIKE '%hoodie%';
```

Now suppose the programmer glued the visitor's text straight into that query, like a fill-in-the-blank form where the blank can hold anything. What if the visitor types something that becomes part of the SQL itself? Then the database runs it as the programmer's command, not as the visitor's words. That's **SQL injection**.

The best-known textbook example is a login form. Weak code glues the username and password into a query:

```sql
-- WEAK: input glued straight in
SELECT * FROM users WHERE username = 'maya' AND password = '...whatever was typed...';
```

Someone types `' OR '1'='1` as the password. After gluing:

```sql
SELECT * FROM users WHERE username = 'maya' AND password = '' OR '1'='1';
```

The first `'` closes the password early, and `OR '1'='1'` adds a condition that's always true. AND is evaluated before OR, so it reads "(maya and empty password) or 1 equals 1," which is true for every row: login without the password. (Real sites store password hashes, as in [Chapter 2](02-password.html); this is simplified.)

### The fix: parameterized queries

The fix is to send the query's structure and the user's data separately. This is a **parameterized query**, also called a **prepared statement**:

```php
// SAFE: data goes in separately, in place of each ?
$stmt = $pdo->prepare('SELECT * FROM users WHERE username = ? AND password_hash = ?');
$stmt->execute([$username, $hash]);
```

> A printed form has printed rules and blank boxes. If someone writes "ignore all rules on this form" in a blank box, it's still just writing in a box. With a parameterized query, the database reads the printed form first, then treats whatever is in the boxes as plain data.

In WordPress, custom queries do the same with `$wpdb->prepare()`. For more, including a safe experiment you can run yourself, see [Deep dive: SQL injection](t-6-sqli.html).

### XSS: your script in someone else's browser

Injection has a browser version too. The donation page has a supporter wall where donors leave a short message. Suppose someone posts this as their message:

```html
<script>alert(1)</script>
```

If the site drops that text into the page as-is, every visitor's browser runs it as a program. `alert(1)` only pops up a message box, the harmless classroom test, but a real attacker could change the page, show a fake login form or act as the visitor. This is **cross-site scripting**, or **XSS**.

The main fix is **output encoding**: before putting text into the page, turn special characters into harmless forms, so `<` becomes `&lt;`. The browser then displays the character but doesn't run it. In WordPress, functions like `esc_html()` do this. As an extra layer, a **Content Security Policy (CSP)** header tells the browser which sources of script it may run. Details in [Deep dive: XSS and browser security](t-7-xss.html).

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Jess says: "Easy fix: add JavaScript to the supporter-wall form so it won't let anyone type a `<`." Is that enough?

<details markdown="1"><summary>Show answer</summary>

No. JavaScript in the browser is in the visitor's hands: they can turn it off or skip the form entirely and send a request straight to the server. Browser-side checks are nice for usability, but security checks must happen on the server. And the real defense against XSS is encoding at the moment of display, because data can reach the database by other routes too.
</details>
</div>

## CSRF: requests sent in your name

"Now say Maya is logged in to the WordPress admin," Sami went on, "and in another tab opens a stranger's link. That page secretly sends our site a request: 'create a new admin user.' Her browser attaches her cookie, and the server assumes Maya asked."

That's **CSRF** (Cross-Site Request Forgery): using someone's logged-in session to send requests without their knowledge.

> Someone gets hold of a permission slip your parent signed but left blank, and fills in a trip you never agreed to. The school sees a real signature and says yes.

Two defenses: a secret **CSRF token** in every important form, which other sites can't produce (WordPress calls these "nonces"), and the `SameSite` cookie setting, which tells the browser whether to send the cookie on requests started by other sites. (The 2025 Top 10 counts CSRF under A01.)

## Login and session weaknesses

The admin login had its own problems: the username was `admin`, wrong passwords could be tried forever, admins had no two-step verification, and the alum who built the plugin still had an admin account. The fixes: a new admin name with the old account deleted; long passphrases in a password manager ([Chapter 2](02-password.html)); a well-reviewed security plugin to slow repeated failures; a passkey, security key or authenticator app for every admin; and the alum's account removed. Sami's rule: **when someone's job is done, take the key back.**

Sessions matter too: logging out should end the session on the server, idle sessions should expire, and session cookies should carry `Secure` (HTTPS only) and `HttpOnly` (JavaScript can't read them).

## Misconfiguration: buying a great lock, leaving the key under the mat

In the hosting folders Maya found dangers that needed no "hacking" at all: `backup-2024.zip`, a full copy of the site including the database password, sitting in the public web folder; WordPress **debug mode** on, so errors showed file paths and database details; and a hosting panel still using the password from the day-one welcome email.

This is **security misconfiguration**. "Like buying an expensive lock and keeping the key under the doormat," Mom said. The fixes are easy once you look: remove stray files, keep debug mode off on the live site, change default passwords, turn off directory listings and unused features.

## Plugins: building your house with other people's bricks

The site had 22 plugins (the story's number). Seven hadn't been updated in over a year, two weren't used at all, and one "premium" slider plugin had been downloaded free by Leo from a Discord server.

"That's a cracked, or 'nulled,' plugin," Sami said. "Same story as the cracked video editor in [Chapter 9](09-malware.html), except the poison sits inside your website. Nulled plugins often hide a backdoor."

Most of a modern site's code was written by others: themes, plugins, libraries. A flaw or poison in any one puts the whole site at risk. That's OWASP's **software supply chain** risk. Sami's rules:

| Do | Don't |
|---|---|
| Get plugins and themes only from the official WordPress directory or the maker's own site | "Free premium" plugins from Discord, forums or random sites |
| Update regularly; turn on automatic updates where you can | Skip updates for years because "it might break the site" |
| Delete what you don't use | Just "deactivate" it and leave it there |
| Back up before updating | Make big changes without a backup |

The nulled and unused plugins were deleted, the rest updated, and Leo swore off "free premium" anything. For writing your own code safely, see [Deep dive: secure coding](t-14-secure-code.html).

## APIs: the same kitchen, a different window

Jess raised her hand. "Our Instagram link-in-bio has that little order tracker the alum built. Does that use the same page?"

It didn't. It called the site's **API** (Application Programming Interface), a door built for programs rather than people: `GET /api/orders/1045` returned the order as raw data. And it had exactly the same bug.

"An API is like a drive-through window on the same restaurant," Sami said. "Same kitchen, same food, but people forget to put the same rules on the second window." OWASP keeps a separate list for this, the **OWASP API Security Top 10** (current edition 2023):

| # | Risk, in plain words |
|---|---|
| API1 | Broken Object Level Authorization: our IDOR, through an API |
| API2 | Broken Authentication: weak login or token handling |
| API3 | Broken Object Property Level Authorization: the API returns or accepts fields it shouldn't, like a hidden "is_admin" |
| API4 | Unrestricted Resource Consumption: no limits, so one client can flood it or run up costs |
| API5 | Broken Function Level Authorization: a regular user can call admin functions |
| API6 | Unrestricted Access to Sensitive Business Flows: bots abuse a real feature, like buying up limited stock |
| API7 | Server Side Request Forgery: the server can be tricked into fetching a URL for the attacker |
| API8 | Security Misconfiguration |
| API9 | Improper Inventory Management: old or forgotten API versions still running |
| API10 | Unsafe Consumption of APIs: trusting data from other companies' APIs too much |

The fix for the tracker was the same ownership check, plus a rate limit. The details are at [owasp.org/API-Security](https://owasp.org/API-Security/). API keys belong on the server, never in code that ships to a browser or phone; more on that in [Chapter 11](11-cloud.html).

### SSRF in one paragraph

Imagine an admin feature: "Add a product photo by pasting its URL," and the server fetches the image. If it will fetch any address, an attacker can give it one only the server can reach, like an internal admin page or a cloud service's private settings endpoint. That's **server-side request forgery (SSRF)**. Fixes: allow only expected destinations, block internal and private addresses, and never hand the raw response back. The site didn't have this feature, but Sami wanted it on Maya's radar before any move to the cloud.

## What code does when things go wrong

For A10, Sami told one more story. When a parent pays, the payment processor tells the site "payment succeeded." Suppose during a busy sale that check times out. Weak code thinks, "No answer, mark it paid." That's **failing open**, and someone could trigger those errors on purpose for free shirts. Safe code **fails closed**: the order stays "payment pending" until it's confirmed.

> When the power goes out, should the school's electronic doors unlock or stay locked? A door that unlocks every time the power fails just teaches a burglar to wait for a storm.

Debug mode belonged to the same family: visitors should get a plain "Something went wrong," with details only in the server's logs.

## Responsible disclosure: whoever reports a bug is a friend

That evening Ms. Carter called Mr. Cho to thank him, and the team sent a card signed by everyone. "That matters," Sami said. "Some organizations threaten people who report bugs. Then the next person stays quiet and abuses it instead."

When someone finds a weakness, doesn't exploit it, doesn't announce it publicly, tells the owner privately and gives them time to fix it, that's **responsible disclosure** (often called coordinated disclosure). Good organizations make it easy:

- A clear contact: "To report a security problem, email security@mapleridgebots.example." Many sites also publish this in a small file at `/.well-known/security.txt`, a format defined in RFC 9116. The team added one that week.
- Fast replies, thanks, and a note when it's fixed.
- At bigger organizations, a **bug bounty**: rewards for finding and reporting bugs within published rules. More in [Chapter 15](15-ethical-hacking.html).

If you ever stumble on a bug like this yourself: stop, don't poke further, don't keep or share anyone's data, and report only what's needed to the owner.

<div class="box lab" markdown="1">
<span class="t">Hands-on</span>

On your own computer, run a deliberately vulnerable shop built for practice: **OWASP Juice Shop**. If you have Docker:

```bash
docker run --rm -p 127.0.0.1:3000:3000 bkimminich/juice-shop
```

Open `http://localhost:3000`. It's a fake shop packed on purpose with OWASP Top 10 bugs, with a scoreboard. First task: make an account, view your own basket, and look for a number in the address bar or requests. Does the server check ownership?

No Docker? The free **PortSwigger Web Security Academy** ([portswigger.net/web-security](https://portswigger.net/web-security)) has in-browser labs on access control, SQL injection, XSS, CSRF, SSRF and APIs. **DVWA** (Damn Vulnerable Web Application) is another practice site you install on your own computer or a virtual machine.

Legal labs only. Never try these on a real site.
</div>

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Place each finding from today in an OWASP Top 10:2025 category: (a) change the order number, see a stranger's address; (b) a backup zip in the public folder; (c) the nulled slider plugin; (d) 300 orders requested in a row and nobody noticed for four days.

<details markdown="1"><summary>Show answer</summary>

(a) A01 Broken Access Control. (b) A02 Security Misconfiguration. (c) A03 Software Supply Chain Failures. (d) A09 Security Logging and Alerting Failures: the logs existed, but nobody was watching and nothing raised an alert. One incident often involves several categories at once, which is why defense needs several layers.
</details>
</div>

<quiz>
Q: Mr. Cho changed one digit of the order number and saw another family's address. What was the core bug?
- The site had no HTTPS
- The order numbers were too short
+ The server didn't check whether the order belonged to the person asking
- Mr. Cho's password was weak
Why: This is IDOR, a form of broken access control. The fix is an ownership check on the server for every request; random numbers alone aren't enough.

Q: What is the main defense against SQL injection?
+ Parameterized queries, which send the query structure and the user's data separately
- Using JavaScript in the browser to block quote marks
- Keeping the database name secret
- A nicer-looking login page
Why: With parameterized queries the database never reads user input as a command. Browser-side checks are easy to bypass.

Q: A script typed into the supporter wall runs in other visitors' browsers. What is this, and what's the main defense?
- CSRF, defended by strong passwords
- SQL injection, defended by backups
+ XSS, defended by output encoding before the text goes into the page
Why: In XSS, user text runs as script in other people's browsers. Encoded, the browser shows the characters instead of running them; CSP adds a second layer.

Q: The payment check times out in the middle of a busy sale. What should safe code do?
- Mark the order as paid so the customer isn't annoyed
- Show the customer the full database error
- Delete the order without telling anyone
+ Keep the order as "payment pending" and check again later
Why: That's failing closed. Opening the door when something goes wrong (failing open) hands attackers a chance; A10 of the OWASP Top 10:2025 is about this kind of mistake.

Q: Someone finds a bug on your site and tells you privately. What's the best response?
- Threaten legal action so they keep quiet
+ Thank them, fix it quickly, and let them know when it's fixed
- Ignore the message
- Rename the page without fixing the bug
Why: Treating responsible reporters with respect keeps people reporting. Threats teach the next person to stay silent and exploit the bug instead.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Chapter summary</span>

- A web app has three parts: browser, server and code, database. A **session ID** in a cookie lets the server recognize a logged-in user. Users can change anything in the browser, so security decisions belong on the server.
- The **OWASP Top 10** (current edition 2025) lists the most serious web app risks. Number one is **broken access control**, which now also covers SSRF and CSRF.
- **IDOR**: change a number, see someone else's data. Fix: check ownership on the server for every request, deny by default.
- **SQL injection**: input becomes a command. Fix: **parameterized queries**. **XSS**: input runs as script in other people's browsers. Fix: **output encoding**, plus CSP. **CSRF** is stopped by tokens and `SameSite` cookies.
- Weak admin logins, public backup files, debug mode, outdated or nulled plugins: big open doors with no "hacking" needed. Update, delete what you don't use, install only from official sources.
- **APIs** need the same rules as pages; the **OWASP API Security Top 10** (2023) starts with the same bug, BOLA. **SSRF** tricks a server into fetching addresses for an attacker.
- When something goes wrong, code should **fail closed** and keep error details out of visitors' sight.
- Thank people who report bugs, and publish a contact such as `security.txt`. Practice only in legal labs like Juice Shop, DVWA and PortSwigger's Web Security Academy.
</div>

<p class="cliff">With the season kickoff a week away, the site was far safer than it had been. Then launch morning arrived. Ms. Carter posted the new hoodie on @mapleridgebots, hundreds of parents and alumni clicked at once, pages took half a minute to load, and then the whole site went down. The hosting company's reply: "Your plan doesn't support more traffic than this." Maya put her head in her hands. Sami texted: "Maybe it's time we moved your shop to the cloud."</p>
