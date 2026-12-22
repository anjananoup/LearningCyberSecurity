title: XSS and Browser Security
subtitle: Same-origin policy, cookie locks, three kinds of XSS, output encoding, CSP and CSRF tokens
short: XSS and the browser
from: 7,10
---
<div class="box sum" markdown="1">
<span class="t">Who this page is for</span>

It helps to have read [Chapter 7](07-https.html) and [Chapter 10](10-web.html). Knowing roughly what an HTML tag is (`<p>`, `<img>`) helps, but you'll be fine without it. You'll learn: how the browser keeps one site apart from another, the cookie flags `Secure`, `HttpOnly` and `SameSite`, the three kinds of XSS (shown with a harmless `alert()`), how to encode output for each spot on a page, what CSP is, and how CSRF tokens work. Reading time: about 25 minutes.
</div>

The supporter-wall idea from Chapter 10 kept bugging Maya. One afternoon she asked Sami, "Here's what I don't get. My browser has the WordPress admin, my Gmail, Instagram and some sketchy link Leo sent me, all open at once. Why can't the sketchy site just read my Gmail?"

Sami looked pleased. "Great question. Because the browser has one basic rule. XSS is a way to cheat that rule. First the rule, then the cheat, then how to stop the cheat."

## 1. The same-origin policy: walls between the lockers

Think of the browser as a school hallway and each website as a locker. Every locker has its own lock and its own stuff. The student at one locker can't reach into the next one. The browser's version of this rule is the **same-origin policy**: JavaScript from one site generally can't read another site's pages, data or responses.

An **origin** is three things together: the **scheme** (`https`), the **host** (`mapleridgebots.example`) and the **port** (`443` for HTTPS when none is written). Only when all three match is it the same origin. Compare with `https://mapleridgebots.example`:

| Address | Same origin? | Why |
|---|---|---|
| `https://mapleridgebots.example/order` | Yes | Only the path differs, and the path isn't part of the origin |
| `http://mapleridgebots.example` | No | Different scheme (`http`) |
| `https://admin.mapleridgebots.example` | No | Different host (a subdomain) |
| `https://mapleridgebots.example:8443` | No | Different port |
| `https://mapleridgebots-shop.example` | No | A completely different site |

So the site behind Leo's link can't read Maya's Gmail. The wall is solid.

Sometimes a site *wants* to share data with another origin, for example an API that a separate front-end calls. **CORS** (Cross-Origin Resource Sharing) is how a server says, through response headers, which other origins may read its responses. It's a controlled door in the wall. The classic mistake is a server that echoes back whatever origin asks and also allows credentials (cookies), which lets any website read a logged-in user's data. Browsers refuse the wildcard `*` together with credentials for exactly this reason. Allow only the specific origins you trust.

<div class="box math" markdown="1">
<span class="t">Key idea</span>

**XSS** (Cross-Site Scripting): an attacker gets their own script running **inside the victim site's page**. To the browser the script now belongs to that site, so the same-origin policy doesn't stop it. It can see everything on the page, click buttons as the user and show fake login forms.

In hallway terms: the thief can't break into your locker from next door, so they put on a staff lanyard and walk up to it like they belong.
</div>

## 2. The cookie's three locks

A session cookie is your login's coat-check ticket ([Chapter 10](10-web.html)). When the server hands out a cookie, it can attach instructions, a bit like printing "show only at the counter" on the ticket:

```http
Set-Cookie: session=k3J9...Qz; Secure; HttpOnly; SameSite=Lax; Path=/
```

| Flag | What it does | Protects against |
|---|---|---|
| `Secure` | The cookie is sent only over HTTPS | Theft on the way, e.g. on public Wi-Fi ([Chapter 7](07-https.html)) |
| `HttpOnly` | The page's JavaScript can't read the cookie | Makes stealing the session cookie through XSS much harder |
| `SameSite` | Whether the cookie goes along on requests started by other sites | CSRF (below) |

`SameSite` has three values:

- **`Strict`:** the cookie never goes on requests that come from another site, not even when you click a link from another site. The strictest, but arriving by a link means you won't look logged in at first.
- **`Lax`:** the cookie goes along when you click a normal link from another site, but not on hidden form posts (POST) or background requests from other sites. A good balance for most sites.
- **`None`:** sent on every request. It requires `Secure` as well. Use it only when you really need it.

Some browsers, such as Chrome, treat a cookie with no `SameSite` as `Lax`, but not every browser behaves the same way. So set it yourself.

An important warning: `HttpOnly` doesn't prevent XSS, it only closes one route to damage. A script running inside the page can do anything the user can do without ever reading the cookie, because the browser attaches the cookie to every request by itself.

## 3. Three kinds of XSS

XSS is sorted into three kinds by how the script gets into the page. Every example here uses the harmless `alert(1)`, which only shows a message box.

| Kind | Where the script comes from | Example on the fundraiser site |
|---|---|---|
| **Stored** | Saved on the server; runs in the browser of everyone who opens the page | A script posted on the supporter wall runs for every visitor to the donation page |
| **Reflected** | Carried in a link; the server echoes it back into the page | The search page says "No results for ..." and inserts the search text without encoding |
| **DOM-based** | The server isn't involved; the page's own JavaScript takes text from the address or another source and inserts it unsafely | Showing "Welcome, ..." using a name taken from the `#` part of the address |

Stored XSS is usually the most dangerous, because once planted it hits many people and nobody has to be tricked into clicking anything. Reflected and DOM-based XSS usually need the attacker to get the victim to open a crafted link, which ties straight back to phishing ([Chapter 3](03-phishing.html)).

<figure>
<svg viewBox="0 0 600 250" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="x7" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#5b6b67"/></marker></defs>
<rect x="20" y="30" width="150" height="70" rx="10" fill="#fff6e8" stroke="#c0561f"/>
<text x="95" y="60" text-anchor="middle" fill="#c0561f" font-weight="700">Attacker</text>
<text x="95" y="82" text-anchor="middle" fill="#1f2d2b" font-size="12">posts a script</text>
<rect x="225" y="30" width="150" height="70" rx="10" fill="#f3effa" stroke="#7b5cc4"/>
<text x="300" y="60" text-anchor="middle" fill="#7b5cc4" font-weight="700">Server + database</text>
<text x="300" y="82" text-anchor="middle" fill="#1f2d2b" font-size="12">stores it as-is</text>
<rect x="430" y="30" width="150" height="70" rx="10" fill="#e8eef7" stroke="#1d4e89"/>
<text x="505" y="60" text-anchor="middle" fill="#1d4e89" font-weight="700">Regular visitor</text>
<text x="505" y="82" text-anchor="middle" fill="#1f2d2b" font-size="12">opens donation page</text>
<line x1="170" y1="65" x2="223" y2="65" stroke="#5b6b67" stroke-width="2" marker-end="url(#x7)"/>
<line x1="375" y1="65" x2="428" y2="65" stroke="#5b6b67" stroke-width="2" marker-end="url(#x7)"/>
<text x="400" y="52" text-anchor="middle" fill="#5b6b67" font-size="12">page</text>
<rect x="430" y="140" width="150" height="70" rx="10" fill="#ffffff" stroke="#c0561f" stroke-width="2"/>
<text x="505" y="170" text-anchor="middle" fill="#c0561f" font-weight="700">Script runs</text>
<text x="505" y="192" text-anchor="middle" fill="#1f2d2b" font-size="12">as the team's site</text>
<line x1="505" y1="100" x2="505" y2="138" stroke="#c0561f" stroke-width="2" marker-end="url(#x7)"/>
<rect x="20" y="140" width="355" height="70" rx="10" fill="#e8eef7" stroke="#2e8b57"/>
<text x="197" y="168" text-anchor="middle" fill="#2e8b57" font-weight="700">Fix: encode at the moment of display</text>
<text x="197" y="192" text-anchor="middle" fill="#1f2d2b" font-size="12">&lt; becomes &amp;lt; , shown but never run</text>
</svg>
<figcaption>Stored XSS: one person's script is saved on the server and runs in every visitor's browser under the site's own name.</figcaption>
</figure>

<div class="box warn" markdown="1">
<span class="t">Law and ethics</span>

`<script>alert(1)</script>` looks harmless, but typing it into a real site's reviews, comments or search box is still unauthorized testing. With stored XSS your "test" runs in other people's browsers, people who know nothing about it. Interfering with someone's system this way without permission is a crime under the US Computer Fraud and Abuse Act and state laws, and in almost every other country.

Practice only on a page you made yourself (the example below), **OWASP Juice Shop**, **DVWA**, and the XSS labs of the **PortSwigger Web Security Academy**. Legal labs only.
</div>

## 4. Try it yourself: `innerHTML` versus `textContent`

DOM-based XSS is the easiest kind to see on your own computer, with no server at all. Paste the text below into an empty text file, save it as `xss-demo.html`, and open it in your browser:

```html
<!doctype html>
<meta charset="utf-8">
<p>Write a supporter message:</p>
<input id="box" size="50">
<button onclick="showUnsafe()">Show unsafely</button>
<button onclick="showSafe()">Show safely</button>
<div id="out"></div>
<script>
  function showUnsafe() {            // WEAK: inserts the text as HTML
    document.getElementById('out').innerHTML = document.getElementById('box').value;
  }
  function showSafe() {              // SAFE: inserts the text as plain text
    document.getElementById('out').textContent = document.getElementById('box').value;
  }
</script>
```

Now type `<b>Go Maple Ridge!</b>` into the box and press both buttons. The first makes the text bold (the browser read it as HTML); the second shows it exactly as typed, tags and all.

Then type `<img src=x onerror=alert(1)>`. Press "Show unsafely" and a message box pops up: the image `x` couldn't load, so the `onerror` code ran. Press "Show safely" and you see only the text. Nothing runs.

Notice that a `<script>` tag won't work here, because browsers don't run `<script>` tags inserted through `innerHTML`. That's no comfort: an event like `onerror` does the same job. That's why "just block the `<script>` tag" never works.

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Leo says: "Simple. Delete the word `script` from every message and XSS is over." Using the experiment above, give two reasons that's wrong.

<details markdown="1"><summary>Show answer</summary>

One: `<img src=x onerror=alert(1)>` doesn't contain the word `script`, yet the code ran. HTML has many ways to run code (`onerror`, `onload`, `javascript:` links and more). Two: blocklists always miss something, and attackers mix upper and lower case or break up words to slip past. The real fix is to insert text as text (encoding or `textContent`), so no tag is ever read as HTML.
</details>
</div>

## 5. Output encoding: the right wrapper for each spot

The main defense against XSS is **output encoding**: at the moment you put user text into the page, turn special characters into harmless forms. The five key ones for HTML:

| Character | Encoded form |
|---|---|
| `<` | `&lt;` |
| `>` | `&gt;` |
| `&` | `&amp;` |
| `"` | `&quot;` |
| `'` | `&#x27;` |

When the browser sees `&lt;b&gt;`, it displays `<b>` on screen but doesn't treat it as a tag.

The most important point: **the right encoding depends on where in the page the text lands.** What's safe in normal HTML text may not be safe inside JavaScript or inside a link address.

| Where it goes | What to do | In WordPress |
|---|---|---|
| Normal HTML text | HTML-encode | `esc_html()` |
| Inside an HTML attribute (`value="..."`) | Attribute-encode, and always quote the value | `esc_attr()` |
| A link address (`href="..."`) | Allow only safe schemes (`https:` and similar), never `javascript:` | `esc_url()` |
| Inside JavaScript | Encode as JSON | `wp_json_encode()` |
| You want to allow some HTML (bold, lists) | Keep allowed tags, strip the rest (sanitize) | `wp_kses_post()` |

So the supporter wall's display code should look like this:

```php
<!-- SAFE: name and message encoded before display -->
<p class="supporter">
  <strong><?php echo esc_html( $msg->name ); ?></strong>:
  <?php echo esc_html( $msg->text ); ?>
</p>
```

Modern frameworks do a lot of this for you: React, Vue, Django and Jinja2 templates encode automatically in normal use. Danger arrives when a programmer deliberately switches that protection off, as with React's `dangerouslySetInnerHTML`, Vue's `v-html` or Django's `|safe`. The warning is right in the name, and people still use them. If user text has to go there, clean it first with a well-tested sanitizer such as **DOMPurify**.

Input validation helps too (a name no longer than 60 characters, a ZIP code of digits), but in free text like a supporter message almost any character can be legitimate. So the main defense is encoding at output time.

## 6. CSP: telling the browser whose scripts may run

What if an encoding mistake slips through somewhere? As a second layer, the server can send a header with each response, a **Content Security Policy (CSP)**. It tells the browser which sources of scripts, images and styles are allowed:

```http
Content-Security-Policy: default-src 'self'; script-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'self'
```

Roughly: only scripts from our own site may run, no old plugin-style `object` content at all, and only our own site may show our pages inside a frame. A strict policy like this also blocks scripts written directly in the page (`<script>...</script>`) and event code like `onerror=`, unless each approved script is marked individually (with a **nonce** or a **hash**, in CSP terms). So even if an XSS hole exists, the attacker's script struggles to run. The `frame-ancestors` part also stops **clickjacking**, where another site loads your page invisibly in a frame and tricks people into clicking on it.

> CSP is a delivery list handed to the school's front desk: "Only packages from these suppliers come inside." Someone wearing a staff lanyard still gets stopped if their name isn't on the list.

In practice, many older WordPress themes and plugins write scripts directly into pages, so switching on a strict CSP overnight can break parts of the site. You can start with the `Content-Security-Policy-Report-Only` header: the browser blocks nothing and just reports what it would have blocked. Then tighten step by step. Remember, CSP is an extra layer, not a replacement for encoding.

## 7. CSRF: a letter sent with your cookie

You met the CSRF idea in [Chapter 10](10-web.html). Here's a closer look. Maya is logged in to the site's admin. In another tab she opens a "free robotics stickers" page. Hidden on that page is a form that submits itself the moment the page loads:

```html
<!-- Hidden form on the attacker's page (to illustrate the idea) -->
<form action="https://mapleridgebots.example/account/change-email" method="POST">
  <input type="hidden" name="email" value="attacker@evil.example">
</form>
<script>document.forms[0].submit()</script>
```

The browser sends the request to the team's site. If the cookie has no `SameSite` protection, or the browser sends it anyway, Maya's session cookie goes along. The server sees a valid login and changes the admin email. After that, "forgot password" hands the whole site to the attacker.

Notice: the same-origin policy stops the attacker from **reading** the response, but not from **sending** the request. CSRF doesn't need to read anything; the action just has to happen.

The defenses come in layers:

1. **CSRF token:** the server puts a secret, unguessable token in each form, tied to that user's session. When the form comes back, the server checks it. The attacker's page doesn't know the token (and, thanks to the same-origin policy, can't read it), so the forged form is rejected.
2. **`SameSite` cookies:** with `Lax` or `Strict`, form posts started from another site don't carry the cookie.
3. **Never change state with GET:** if "delete" or "change email" works through a plain link (GET), a single image tag can fire the request, and `Lax` cookies do travel on normal link navigation. Use POST, with a token.
4. **Re-check for important actions:** ask for the current password before changing an email address or password.

In WordPress, CSRF tokens are called **nonces**. In a well-written plugin you'll see:

```php
// put the token in the form
wp_nonce_field( 'mrb_update_settings' );

// check it after submission; stops the request if it doesn't match
check_admin_referer( 'mrb_update_settings' );
```

One key connection: **if there's XSS, CSRF tokens can't save you.** A script running inside the page is from the same origin, so it can read the token and send a valid request. That's why closing XSS matters so much: many other defenses stand on it.

<div class="box lab" markdown="1">
<span class="t">Hands-on</span>

1. Run `xss-demo.html` from above on your own computer. Then open your browser's developer tools (usually `F12`) and, in the Application or Storage section, look at the cookies for a site where you're logged in to your own account: which have `Secure`, `HttpOnly`, `SameSite`? (Just look. Never give a cookie value to anyone or paste it anywhere.)

2. In the XSS section of the **PortSwigger Web Security Academy** ([portswigger.net/web-security/cross-site-scripting](https://portswigger.net/web-security/cross-site-scripting)), do the beginner reflected and stored XSS labs, then the first lab in the CSRF section.

3. In **OWASP Juice Shop** (on your own computer, run the way [Chapter 10](10-web.html) shows), find the XSS challenges. After each one, ask yourself: where would encoding have prevented this?
</div>

<quiz>
Q: Which two addresses have the same origin?
- `https://mapleridgebots.example` and `http://mapleridgebots.example`
- `https://mapleridgebots.example` and `https://admin.mapleridgebots.example`
+ `https://mapleridgebots.example/cart` and `https://mapleridgebots.example/order/1045`
- `https://mapleridgebots.example` and `https://mapleridgebots.example:8443`
Why: An origin is the scheme, host and port. The path (`/cart`, `/order/1045`) isn't part of it, so if only the path differs, the origin is the same.

Q: The session cookie has `HttpOnly`. So XSS is nothing to worry about, right?
- Right, with HttpOnly an XSS script can't do anything
+ No, the script can't read the cookie but can still act as the user on the page and show fake forms
- No, because HttpOnly only works on HTTP sites
Why: HttpOnly only stops JavaScript from reading the cookie. The browser still attaches the cookie to requests the script makes, so damage is still possible.

Q: Forms have CSRF tokens, but a stored XSS hole remains on the site. What happens?
- The tokens mean there's no problem
- With or without CSP, the browser will block the attack by itself
- XSS only changes how pages look, so it has nothing to do with CSRF
+ The XSS script is from the same origin, so it can read the token and send valid requests
Why: CSRF tokens protect against outside sites. An XSS script running in the same origin can read the token, which is why closing XSS is the foundation for other defenses.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Topic summary</span>

- **Same-origin policy:** scheme, host and port must all match; one site's script can't read another site's data. **CORS** is a controlled door through that wall: allow only origins you trust. **XSS** cheats the wall by running a script inside the victim site itself.
- Cookie locks: `Secure` (HTTPS only), `HttpOnly` (JavaScript can't read it), `SameSite` (`Strict`/`Lax`/`None`, whether it goes on other sites' requests). Set them yourself.
- Three kinds of XSS: **stored** (saved on the server), **reflected** (echoed from a link), **DOM-based** (the page's own JavaScript). `innerHTML` is dangerous, `textContent` is safe.
- The main defense is **output encoding**, matched to the spot: `esc_html`, `esc_attr`, `esc_url`, JSON. Blocklists don't work. Don't switch off a framework's automatic encoding.
- **CSP** is an extra layer that tells the browser whose scripts may run; `frame-ancestors` also stops clickjacking. Start with Report-Only.
- **CSRF** is stopped by tokens (nonces in WordPress), `SameSite` cookies, POST for changes and re-checks for important actions. XSS defeats tokens.
- Practice only on your own page and in legal labs like Juice Shop, DVWA and PortSwigger.
</div>
