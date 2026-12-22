title: SQL Injection, Up Close
subtitle: How a visitor's typing turns into a database command, and how to stop it for good
short: SQL injection
from: 10
---
<div class="box sum" markdown="1">
<span class="t">Who this page is for</span>

It helps to have read [Chapter 10](10-web.html), especially the injection part. You don't need to know programming, but if you can run a small Python example on your own computer, it's more fun. You'll learn: SQL basics, why glued-together queries break, the textbook login bypass, the ideas behind UNION and blind SQL injection, and the right fixes in PHP and Python. Reading time: about 20 minutes.
</div>

The Friday after the order-status scare, Jess cornered Sami at robotics practice. Jess had just started a Python unit in her computer science class. "That `' OR '1'='1` thing you showed us is stuck in my head. How does one quote mark open a whole login?"

Sami grinned. "Today I'll teach you a little database language. Then you'll see it happen on your own laptop, without touching any real website."

## 1. SQL in one minute

A database keeps data in **tables**, a lot like a spreadsheet: each row is one order or one customer, each column is one piece of information. Here's a small `orders` table (the story's data):

| id | customer | city | item | price |
|---|---|---|---|---|
| 1043 | Linda | Austin, TX | Team T-shirt | 25 |
| 1044 | Priya | Dayton, OH | Hoodie | 45 |
| 1045 | David | Columbus, OH | 2 Team T-shirts | 50 |

The language for asking a database questions is **SQL** (Structured Query Language). The most common command is `SELECT`:

```sql
SELECT customer, city FROM orders WHERE id = 1045;
```

That means: "From the `orders` table, give me `customer` and `city` for the row whose `id` is 1045." The answer: David, Columbus, OH.

Four more facts are all you need today:

- **Text goes inside single quotes:** `WHERE city = 'Dayton, OH'`. Numbers don't: `WHERE id = 1045`.
- **AND and OR** combine conditions. AND is evaluated first, the way multiplication comes before addition in math.
- **`*`** means every column: `SELECT * FROM orders`.
- **`--`** (two hyphens and a space) starts a comment: the database ignores everything after it on that line.

## 2. Why glued-together queries break

Trouble starts when a programmer glues the user's text straight into the query, the way you'd join pieces of a string:

```python
query = "SELECT * FROM orders WHERE id = " + order_id   # WEAK: user text glued in
```

If the visitor types `1045`, all is well. But the database can't tell which part the programmer wrote and which part the visitor typed. To the database, it's all one command. So if someone types `1045 OR 1=1` as the `order_id`, the query becomes:

```sql
SELECT * FROM orders WHERE id = 1045 OR 1=1;
```

`1=1` is true for every row, so now **every** order comes back. The visitor's "data" changed the query's "structure." That's the heart of SQL injection.

<figure>
<svg viewBox="0 0 600 220" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<text x="20" y="30" fill="#1f2d2b" font-weight="700">What the programmer expected</text>
<rect x="20" y="42" width="330" height="36" rx="6" fill="#e8eef7" stroke="#1d4e89"/>
<text x="30" y="65" fill="#1d4e89" font-family="monospace">SELECT * FROM orders WHERE id =</text>
<rect x="360" y="42" width="90" height="36" rx="6" fill="#fff6e8" stroke="#c0561f"/>
<text x="405" y="65" text-anchor="middle" fill="#c0561f" font-family="monospace">1045</text>
<text x="465" y="65" fill="#5b6b67" font-size="12">just data</text>
<text x="20" y="115" fill="#1f2d2b" font-weight="700">What happened after injection</text>
<rect x="20" y="127" width="330" height="36" rx="6" fill="#e8eef7" stroke="#1d4e89"/>
<text x="30" y="150" fill="#1d4e89" font-family="monospace">SELECT * FROM orders WHERE id =</text>
<rect x="360" y="127" width="60" height="36" rx="6" fill="#fff6e8" stroke="#c0561f"/>
<text x="390" y="150" text-anchor="middle" fill="#c0561f" font-family="monospace">1045</text>
<rect x="425" y="127" width="155" height="36" rx="6" fill="#ffffff" stroke="#c0561f" stroke-width="2" stroke-dasharray="5 3"/>
<text x="502" y="150" text-anchor="middle" fill="#c0561f" font-family="monospace">OR 1=1</text>
<text x="300" y="195" text-anchor="middle" fill="#c0561f" font-weight="700">The text spilled out of the data box and became part of the command</text>
</svg>
<figcaption>Blue is the programmer's command, orange is the user's data. Glue them together and the database can no longer see the border between them.</figcaption>
</figure>

### The textbook login bypass

Weak login code often builds a query like this:

```sql
SELECT * FROM users WHERE username = 'name' AND password = 'password';
```

If any row comes back, the code assumes the login is good. Now someone types `' OR '1'='1` into the password box. After gluing:

```sql
SELECT * FROM users WHERE username = 'maya' AND password = '' OR '1'='1';
```

Read it step by step:

1. The first `'` closes the password's quotes early, leaving an empty password.
2. Then comes `OR '1'='1`, and the final `'` is closed by the programmer's own quote mark.
3. AND goes first, so the condition is: (username maya **and** empty password) **or** ('1' equals '1').
4. The second part is true for every row. So every user in the table comes back, and the code logs in as the first one.

A real site should never store passwords as plain text; it stores hashes ([Deep dive: hashing](t-3-hash.html)). Then this trick doesn't work in the password box, but if the username box is glued in, the same game works there. The real problem isn't missing hashes. The real problem is **gluing**.

<div class="box warn" markdown="1">
<span class="t">Law and ethics</span>

These examples are for understanding and for fixing your own code. Typing a quote mark or `OR 1=1` into a real website's search box, login form or link "just to see what happens" is an attempt at unauthorized access. In the US that can break the Computer Fraud and Abuse Act and state laws, and almost every other country has similar laws. Your age doesn't change that. And telling a job interviewer "I tried it on such-and-such site" earns suspicion, not praise.

Practice only in safe places: the Python example below (on your own computer, in a database you made), **DVWA**, **OWASP Juice Shop**, and the SQL injection labs of the **PortSwigger Web Security Academy**. Legal labs only.
</div>

## 3. Try it on your own computer

Python comes with a small database called `sqlite3`. The code below builds a toy database in memory: no files, no internet. The passwords are made up and stored as plain text only to keep the example simple.

```python
import sqlite3

db = sqlite3.connect(":memory:")          # a toy database in memory
db.execute("CREATE TABLE users (id INTEGER, username TEXT, password TEXT)")
db.execute("INSERT INTO users VALUES (1, 'maya', 'Gearbox-Pancake-Rally-42')")
db.execute("INSERT INTO users VALUES (2, 'jess', 'Robot-Taco-Tuesday-7')")

def login_unsafe(u, p):                   # WEAK: glued together
    q = "SELECT id, username FROM users WHERE username = '" + u + "' AND password = '" + p + "'"
    print("query:", q)
    return db.execute(q).fetchone()

def login_safe(u, p):                     # SAFE: parameters
    q = "SELECT id, username FROM users WHERE username = ? AND password = ?"
    return db.execute(q, (u, p)).fetchone()

print(login_unsafe("maya", "wrong-password"))
print(login_unsafe("maya", "' OR '1'='1"))
print(login_safe("maya", "' OR '1'='1"))
```

Run it and you get:

```text
query: SELECT id, username FROM users WHERE username = 'maya' AND password = 'wrong-password'
None
query: SELECT id, username FROM users WHERE username = 'maya' AND password = '' OR '1'='1'
(1, 'maya')
None
```

A wrong password gives `None`: no login, as it should be. But with `' OR '1'='1`, the weak function happily returns `(1, 'maya')`. The safe function gets the exact same text and still returns `None`, because it searched for the whole string `' OR '1'='1` as a strange password that nobody has.

Jess's eyes went wide. "One line of difference!"

"Yes. And that one line of difference is behind a lot of real-world data breaches."

<div class="box think" markdown="1">
<span class="t">Think it through</span>

In `login_unsafe`, someone leaves the password alone and types `maya' -- ` (with a space at the end) as the username. What does the query look like, and what happens?

<details markdown="1"><summary>Show answer</summary>

The query becomes: `SELECT id, username FROM users WHERE username = 'maya' -- ' AND password = '...'`. Everything after `--` is now a comment, so the password check is gone. Whatever password is typed, the login succeeds as maya. That's why gluing is unsafe even when passwords are hashed.
</details>
</div>

## 4. Going deeper: the main attack styles (concepts only)

The login bypass is only the beginning. To defend well, you should recognize the main styles in broad strokes. Step-by-step methods aren't given here; you'll learn those in the labs.

| Style | What happens | School comparison |
|---|---|---|
| **UNION-based** | `UNION` bolts a second query onto the first, so data from another table (like the user list) shows up on the page | You ask for your own report card, and the whole class's grades come printed on the back |
| **Error-based** | Deliberately broken queries make the database's error messages leak table names or data | The office clerk snaps, "That file isn't in drawer three!" and gives away where things are |
| **Boolean-based blind** | The page shows no data, but looks one way when a condition is true and another when false. Thousands of yes/no questions pull the data out letter by letter | Twenty Questions, reading only nods |
| **Time-based blind** | The page looks identical, but a true condition makes the database wait a few seconds. A slow answer means "yes" | The clerk says nothing but takes a bit longer to answer whenever the answer is yes |
| **Second-order** | Harmful text is stored safely today; later, other code pulls it from the database and glues it into a query | A note slipped into a club sign-up form, read and obeyed weeks later in a different office |

Two lessons hide in this table:

- **"Nothing shows on the page" doesn't mean safe.** Blind injection is slow, but automated tools can pull out a whole database that way.
- **Data from your own database is still outside data.** Second-order attacks show you can't glue your own stored text into queries either.

The same root problem shows up beyond SQL: **OS command injection** (user text glued into a system command), **NoSQL injection**, LDAP injection and more. The fix has the same shape everywhere: keep data separate from commands. Even prompt injection against AI chatbots is a cousin of this idea ([Deep dive: AI security](t-13-ai-security.html)). The OWASP Top 10:2025 lists all of these under A05, Injection.

## 5. Prevention: the right way

### The main tool: parameterized queries

Send the query's structure first and the data separately. The database then never reads data as a command. Almost every language supports this.

**PHP (PDO):**

```php
// SAFE: named parameters
$stmt = $pdo->prepare('SELECT customer, city FROM orders WHERE id = :id AND customer_id = :cid');
$stmt->execute([':id' => $orderId, ':cid' => $currentUserId]);
$order = $stmt->fetch();
```

Notice the ownership condition too (the IDOR fix from [Chapter 10](10-web.html)). Injection and access control, handled together.

**WordPress:**

```php
// SAFE: $wpdb->prepare, %d means integer, %s means string
global $wpdb;
$row = $wpdb->get_row( $wpdb->prepare(
    "SELECT * FROM {$wpdb->prefix}mrb_supporters WHERE id = %d", $message_id
) );
```

**Python:**

```python
cur.execute("SELECT customer, city FROM orders WHERE id = ?", (order_id,))   # SAFE

cur.execute(f"SELECT customer, city FROM orders WHERE id = {order_id}")      # WEAK: never
```

In `sqlite3` the placeholder is `?`; many other database libraries use `%s`. The last line matters most: building a query with a modern-looking f-string or `.format()` is the same mistake as gluing with `+`.

### ORMs: convenient, with a gap

Many frameworks offer an **ORM** (Object-Relational Mapper), where you ask questions in code instead of SQL, such as `Order.objects.filter(id=order_id)` in Django. ORMs use parameters underneath, so normal use is safe. But ORMs also let you write "raw SQL," and gluing there brings back the same danger:

```python
Order.objects.raw(f"SELECT * FROM shop_order WHERE city = '{city}'")   # WEAK
Order.objects.raw("SELECT * FROM shop_order WHERE city = %s", [city])   # SAFE: parameters in a separate list
```

The same warning applies to **stored procedures**: they're only safe if they don't glue user data into SQL inside themselves.

### What can't be a parameter: allowlists

Parameters work only for **values**. Table names, column names and sort direction (`ASC`/`DESC`) can't be sent as parameters. Say the customer chooses whether to sort T-shirts by price or name. Don't drop their text into the query; pick from a list you wrote in advance:

```python
SORT_COLUMNS = {"price": "price", "name": "item"}      # allowlist
column = SORT_COLUMNS.get(user_choice, "item")          # anything else falls back to a default
cur.execute(f"SELECT item, price FROM products ORDER BY {column}")
```

Even with the f-string, this is safe, because `column` can only ever be one of two words that we wrote ourselves. Escaping special characters by hand is a last resort for rare cases nothing else covers; OWASP calls it error-prone.

### Extra layers: never trust one lock

Parameterized queries are the main fix. More layers keep the damage small if a mistake slips through somewhere:

- **Input validation:** an order number is digits only; a US ZIP code is five digits (or ZIP+4). Reject what can't be right. (Validation helps, but doesn't replace parameters.)
- **A least-privilege database user:** the account the website uses shouldn't be able to drop tables or read other databases. Just what it needs. Even if injection happens, the blast radius stays small.
- **Hide error details:** visitors see "Something went wrong"; details go only to the server log. That makes error-based attacks harder.
- **A WAF** (Web Application Firewall): a filter in front of the site that blocks requests matching known attack patterns. Useful, but clever attackers often find a way around it. A WAF is a security guard, not a fix for a weak lock.
- **Logs and alerts:** if one IP sends lots of odd, symbol-filled requests, someone should hear about it ([Chapter 12](12-soc.html)).

<div class="box think" markdown="1">
<span class="t">Think it through</span>

A freelancer says: "I delete every `'` I see, so my code can't have SQL injection." Give two reasons that's not reliable.

<details markdown="1"><summary>Show answer</summary>

One: number queries don't need quotes at all. `WHERE id = 1045 OR 1=1` has no `'` in it. Two: blocklists always miss something (comment markers, other encodings, rules that differ between databases), and real names contain quotes, like O'Brien. Deleting characters is guessing; parameterized queries are a guarantee built into the rules.
</details>
</div>

<div class="box lab" markdown="1">
<span class="t">Hands-on</span>

1. Run the Python example above on your own computer. Then try `maya' -- ` as the username in `login_unsafe`. Finally, fix `login_unsafe` yourself with parameters and run it again.

2. In the SQL injection section of the **PortSwigger Web Security Academy** ([portswigger.net/web-security/sql-injection](https://portswigger.net/web-security/sql-injection)), start with the Apprentice-level labs, such as the one where you reveal hidden products and the one where you bypass a login. The labs are free with an account, and each runs on its own site built for exactly this.

3. If you install **DVWA** on your own computer, switch its "SQL Injection" page between the low, medium and high security levels and see how the code changes. Each level has a button to view the source code; that's the real lesson.
</div>

<quiz>
Q: Which of these is the main, reliable defense against SQL injection?
- Deleting every quote mark
- Putting a WAF in front of the site
+ Parameterized queries, also called prepared statements
- Giving database tables strange names
Why: Parameterized queries send structure and data separately, so data never becomes a command. A WAF and input validation are extra layers, not replacements.

Q: A page never shows data or errors, but when a condition is true, the response takes a few seconds longer. Which kind of attack idea is this?
+ Time-based blind SQL injection
- UNION-based SQL injection
- Error-based SQL injection
Why: In blind injection the page shows nothing; in the time-based kind, the delay itself is the "yes" signal. "Nothing shows on the page" doesn't mean safe.

Q: Customers want to sort products by price or by name, and column names can't be sent as parameters. What's the safe approach?
- Put the customer's column name straight into the query
- Remove spaces from the column name, then insert it
+ Pick the column from a pre-written allowlist, with a default for anything else
- Dropping the sort feature is the only option
Why: With an allowlist, only values the programmer wrote can reach the query, so the user can't change its structure.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Topic summary</span>

- SQL asks the database questions: `SELECT ... FROM ... WHERE ...`. Text goes in quotes, AND comes before OR, `--` starts a comment.
- **Gluing** user text into a query lets data spill over into commands: `1045 OR 1=1` returns every order, `' OR '1'='1` bypasses a login.
- Attack styles: UNION, error-based, blind (yes/no and time), second-order. A page that shows nothing can still be vulnerable. Command, NoSQL and other injections share the same root.
- The main fix is **parameterized queries** (PDO, `$wpdb->prepare`, `?` or `%s` in Python). Never build queries with f-strings or `+`. Use parameters in ORM raw SQL and stored procedures too.
- For what can't be a parameter (columns, tables, sort direction), use an **allowlist**.
- Extra layers: input validation, a least-privilege database user, hidden error details, a WAF, logging. Practice only on your own toy database and in legal labs.
</div>
