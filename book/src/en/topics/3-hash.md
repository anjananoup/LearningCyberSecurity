title: Hashing and Password Storage
subtitle: Fingerprints, salt, and the clever idea of being slow on purpose
short: Hashing and passwords
from: 2,6
---
<div class="box sum" markdown="1">
<span class="t">Who this page is for</span>

It helps to have read Chapter 2 (passwords) and Chapter 6 (cryptography). You'll learn why a good hash needs certain properties, what a collision is and why MD5 and SHA-1 are retired, how a website should store passwords so that a stolen database does little harm (salt, slow hashes), what a thief does with stolen hashes, and how to check your own downloads with `sha256sum`. Reading time: about 20 minutes.
</div>

One evening Sami was helping Jess clean up the customer list on `mapleridgebots.example`, the robotics team's fundraiser site. About 300 parents, grandparents and neighbors had made customer accounts to buy T-shirts (the story's number). Jess leaned over. "So everyone's password is in here? Can we see them?"

"Yes and no," Sami said. "There's no real password anywhere in the site's database. There's only a fingerprint of each one. Tonight: why, and how to make that fingerprint so that even if a thief steals the database, it's close to useless."

## 1. Hashing, once more

As you saw in Chapter 6, a **hash function** *(Hash Function)* takes data of any size and produces a fingerprint of fixed size. `SHA-256` always gives 256 bits, which is 64 characters in hexadecimal. A few real examples (you can check them on your own computer with `printf '%s' 'abc' | sha256sum`):

| Input | First 16 characters of the SHA-256 fingerprint |
|---|---|
| `abc` | `ba7816bf8f01cfea` |
| `Maya` | `031e45c699d1aace` |
| `maya` (lowercase m) | `a95db5b0ac159e43` |
| (empty, nothing at all) | `e3b0c44298fc1c14` |
| `মায়া` (Maya in Bangla, UTF-8 bytes) | `088cad62ed9e25e0` |

Change capital M to lowercase m and the whole fingerprint is different. Bangla text has a fingerprint too, because to a computer every script is just bytes in the end ([Deep dive: numbers and encoding](t-1-encoding.html)).

We want three hard promises from a cryptographic hash:

| Promise | Meaning | Danger without it |
|---|---|---|
| **Preimage resistance** *(Preimage Resistance)* | Given a fingerprint, you can't find any input that produces it | A password fingerprint would give away the password |
| **Second-preimage resistance** | Given one specific file, you can't make a different file with the same fingerprint | A fake download with the same fingerprint as the real software |
| **Collision resistance** *(Collision Resistance)* | You can't find any two different inputs with the same fingerprint | Two contracts: get a signature on one, then show the other |

## 2. Collisions always exist, so why is it safe?

Jess thought about it. "A fingerprint is only 64 characters, but there are infinitely many possible files. So some two files must share a fingerprint."

"They must. Put eleven pigeons in ten boxes and at least one box has two. That's the **pigeonhole principle** *(Pigeonhole Principle)*. Collisions exist. The question is how hard they are to **find**."

A famous puzzle helps here. How many people do you need in a room for a better-than-even chance that two share a birthday? Most people guess around 180. The real answer is just **23**. The math: the chance that 23 people all have different birthdays is (365/365) × (364/365) × ... × (343/365) ≈ 0.493, so the chance that at least two match is about 1 − 0.493 = **0.507**. The reason is that every pair is a chance, and 23 people make 253 pairs.

This is the **birthday paradox** *(Birthday Paradox)*, and for hashes it means: with an *n*-bit fingerprint, random searching finds a collision after roughly 2^(*n*/2) tries. For SHA-256 that's 2<sup>128</sup>, the 39-digit number from Chapter 6. In practice, impossible. But a 128-bit hash would need only about 2<sup>64</sup>, which is no longer out of reach today. And if someone finds a weakness in the algorithm itself, the number drops much further.

## 3. MD5 and SHA-1: retired guards

| Algorithm | Fingerprint size | Status |
|---|---|---|
| `MD5` | 128 bits | Collision methods published since 2004, now possible on an ordinary computer. **Broken** for security use. |
| `SHA-1` | 160 bits | In February 2017, Google and the Dutch research institute CWI showed the first practical collision (SHAttered): two different PDFs with the same SHA-1 fingerprint. NIST has said it should be phased out completely by December 31, 2030. |
| `SHA-256` (SHA-2 family) | 256 bits | Today's standard, considered secure. |
| `SHA-3` | various sizes | A newer family with a different internal design, considered secure. |

You can read the SHAttered announcement on [Google's security blog](https://security.googleblog.com/2017/02/announcing-first-sha1-collision.html) and NIST's decision at [nist.gov](https://www.nist.gov/news-events/news/2022/12/nist-retires-sha-1-cryptographic-algorithm).

Old software still uses MD5, for example as a checksum to notice a file damaged by accident. Nobody is trying to trick you there, so it's fine. But wherever there's an opponent (signatures, certificates, passwords, download verification), don't use MD5 or SHA-1.

## 4. How a website should store passwords: four mistakes and one right way

Suppose one day a thief steals the fundraiser site's database (maybe through SQL injection or an outdated plugin, Chapter 10). How much harm that does depends on how the passwords were stored.

### Mistake 1: storing them in plain text

`grandma.texas@... | Nasreen1979`. The thief opens the database and has everything. And because people reuse passwords (Chapter 2), the thief now tries the same pair on that customer's Gmail and bank. That's **credential stuffing** *(Credential Stuffing)*.

### Mistake 2: encrypting them

Sounds good, but encryption can be reversed. The key has to live somewhere on the server, because it's needed at every login. A thief who gets into the server often finds the key too. And anyone at the company with the key can read every password. Nobody ever needs to read a password, only to check it.

### Mistake 3: a plain, fast hash

One step in the right direction: store only the hash, and at login hash what was typed and compare. But there are three dangers:

- **Same password, same fingerprint.** If two customers both chose `123456`, both rows say `8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92`. The thief sees at a glance who shares a password, and cracking one cracks them all.
- **Precomputed lists.** Criminals calculate the hashes of billions of leaked passwords in advance. Search the web for `5f4dcc3b5aa765d61d8327deb882cf99`, the MD5 of `password`, and the answer pops right up. A clever, space-saving form of such a giant lookup list is called a **rainbow table** *(Rainbow Table)*.
- **Speed.** SHA-256 was designed to be fast, so it can fingerprint a huge file in a blink. For passwords that speed is the enemy, because the thief can check billions of guesses in a blink too.

### Mistake 4: a salted, fast hash

The cure for the first two dangers is **salt** *(Salt)*. For each customer, generate a random, unique value, mix it with the password, then hash. The salt isn't secret; it's stored right next to the hash. Its only job is to make everyone's fingerprint different.

Same password `Nasreen1979`, two customers, two salts (to keep it readable, these salts are only 4 characters; real ones are at least 16 random bytes):

| Customer | Salt | What gets hashed | Start of the SHA-256 fingerprint |
|---|---|---|---|
| No salt | none | `Nasreen1979` | `3a24539ddfd26be5...` |
| Customer 1 | `k3P9` | `k3P9Nasreen1979` | `9a7fe410ba161d4a...` |
| Customer 2 | `Zq71` | `Zq71Nasreen1979` | `677d3c4d4543422e...` |

Now the same password gives different fingerprints. Precomputed lists are useless, because the thief would need a separate list for every salt. But the third danger, speed, is still there. If the thief targets one customer, they can take that customer's salt and still test billions of guesses quickly.

### The right way: a salted, deliberately slow hash

There are hash functions designed specifically for passwords. They are **slow on purpose**, and you can tune how slow. If one login takes a fraction of a second to hash, the customer never notices. But add that time to each of a thief's billions of guesses and the whole game changes.

<figure>
<svg viewBox="0 0 600 210" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<rect x="15" y="30" width="130" height="44" rx="8" fill="#e8eef7" stroke="#1d4e89"/><text x="80" y="50" text-anchor="middle" fill="#1f2d2b">Password</text><text x="80" y="66" text-anchor="middle" fill="#5b6b67" font-size="12" font-family="monospace">Nasreen1979</text>
<rect x="15" y="110" width="130" height="44" rx="8" fill="#fff6e8" stroke="#c0561f"/><text x="80" y="130" text-anchor="middle" fill="#1f2d2b">Random salt</text><text x="80" y="146" text-anchor="middle" fill="#5b6b67" font-size="12">unique per person</text>
<rect x="200" y="60" width="200" height="70" rx="10" fill="#f3effa" stroke="#7b5cc4"/><text x="300" y="88" text-anchor="middle" fill="#7b5cc4" font-weight="700">Slow hash</text><text x="300" y="108" text-anchor="middle" fill="#5b6b67" font-size="12">Argon2id / scrypt / bcrypt</text>
<rect x="440" y="60" width="145" height="70" rx="10" fill="#fff" stroke="#2e8b57"/><text x="512" y="82" text-anchor="middle" fill="#2e8b57" font-weight="700">Saved in database</text><text x="512" y="102" text-anchor="middle" fill="#1f2d2b" font-size="12">algorithm + cost</text><text x="512" y="118" text-anchor="middle" fill="#1f2d2b" font-size="12">+ salt + hash</text>
<g stroke="#1f2d2b" stroke-width="1.6" fill="none"><path d="M145 52 L194 82"/><path d="M186 81 L196 83 L190 75"/><path d="M145 132 L194 108"/><path d="M190 115 L196 107 L186 107"/><line x1="400" y1="95" x2="434" y2="95"/><path d="M428 90 L436 95 L428 100"/></g>
<text x="300" y="175" text-anchor="middle" fill="#1f2d2b">The real password is never stored anywhere</text>
<text x="300" y="195" text-anchor="middle" fill="#5b6b67" font-size="12">At login, the typed password and the stored salt are hashed again and compared</text>
</svg>
<figcaption>The right way to store passwords: a unique salt for each person, and a slow hash made for passwords.</figcaption>
</figure>

Three well-known names:

- **bcrypt** (1999): older and very widely used. It has a "cost" *(cost)* number, and each +1 doubles the time. Its output looks like `$2b$12$` followed by a 22-character salt and a 31-character hash: `2b` is the version, `12` is the cost. One limit: most versions only look at the first 72 bytes of the password.
- **scrypt**: uses a lot of **memory** as well as time. If a thief builds special hardware to run thousands of guesses at once, each guess needs lots of memory, which makes it expensive.
- **Argon2**: winner of the 2015 Password Hashing Competition, with tunable time and memory. Its **Argon2id** variant is today's first choice.

<div class="box math" markdown="1">
<span class="t">Key idea: what OWASP recommends</span>

The OWASP [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) gives this order of preference:

1. **Argon2id**: at least 19 MiB of memory, 2 iterations, parallelism 1.
2. If Argon2id isn't available, **scrypt** (N = 2<sup>17</sup>, r = 8, p = 1).
3. For legacy systems, **bcrypt** with a cost of at least 10.
4. If FIPS-140 compliance is required, **PBKDF2** with HMAC-SHA-256 and 600,000 iterations.

These numbers change over time as computers get faster. If you build a site, check the current version.
</div>

And the fundraiser site? WordPress used to hash passwords with an older method called phpass. Since **WordPress 6.8** (2025), the default is bcrypt. To get around bcrypt's 72-byte limit, WordPress first hashes the password with SHA-384, and those hashes start with `$wp$2y$`. Old hashes are upgraded automatically the next time each customer logs in. One more reason to keep WordPress updated.

Some sites add a **pepper** *(Pepper)* on top of the salt: one secret value used for all passwords, kept not in the database but somewhere separate and protected, like a secrets vault. If only the database is stolen, the thief doesn't have the pepper. It's an extra layer, not a replacement for a slow hash.

## 5. Thieves with hashes: online and offline guessing

In Chapter 2 you read about cracking passwords by guessing. There are two situations:

- **Online guessing:** the thief types one password after another into the real login page. The site can block after a few failures, show a CAPTCHA, or send alerts. Guessing is very slow.
- **Offline guessing:** the thief has stolen the list of hashes and taken it home. Nobody can stop them now. They guess, hash, compare, as fast as their machine allows.

For offline guessing, the speed of the hash is everything. Here's an example where the speeds are **our assumptions for the sake of the math**, not measurements of any particular machine:

The password is 8 lowercase English letters. Possible passwords: 26<sup>8</sup> = 208,827,064,576 (about 209 billion).

| Kind of hash | Assumed guesses per second | Time to try them all |
|---|---|---|
| Fast hash (plain SHA-256) | 1 billion (10<sup>9</sup>) | 208,827,064,576 ÷ 10<sup>9</sup> ≈ 209 seconds, about three and a half minutes |
| Slow hash (bcrypt or Argon2id) | 10 thousand (10<sup>4</sup>) | 208,827,064,576 ÷ 10<sup>4</sup> ≈ 20,882,706 seconds ≈ 242 days |

Same password; just the choice of hash turns three and a half minutes into eight months. And if the password is a long passphrase of four or five words (Chapter 2), a slow hash pushes the time into thousands of years.

<div class="box think" markdown="1">
<span class="t">Think it through</span>

A site uses both salt and a slow hash, correctly. Even so, Ayaan's password `123456` gets cracked fast. Why? And what should Ayaan learn from it?

<details markdown="1"><summary>Show answer</summary>

Thieves don't try every possible password. They start with lists of the most popular and leaked passwords (a dictionary attack). `123456` is right at the top. Even at ten thousand guesses per second, it's found within the first few tries.

A slow hash buys time, but it can't save a weak password. Security is a two-sided job: the site stores passwords with a slow hash, and Ayaan uses a long, unique passphrase, ideally generated by a password manager.
</details>
</div>

<div class="box warn" markdown="1">
<span class="t">Law and ethics</span>

Trying to crack hashes from someone else's account, collecting leaked databases to recover people's passwords, or running guesses against a system without permission is a crime in the US (the federal Computer Fraud and Abuse Act and state laws) and in almost every other country. If you want to learn cracking techniques, practice only on hashes you made yourself, or on platforms built for learning, like picoCTF or TryHackMe.

To see whether your own password has appeared in a breach, use [haveibeenpwned.com](https://haveibeenpwned.com) (Chapter 2).
</div>

## 6. Hands-on: verifying a download

The most useful thing you can do with hashing today: check that a file you downloaded is the real thing.

<div class="box lab" markdown="1">
<span class="t">Hands-on</span>

Say Jess writes the T-shirt price list in a file containing just one line: `Fundraiser T-shirt price list`. On Linux or WSL:

```bash
printf 'Fundraiser T-shirt price list\n' > pricelist.txt
sha256sum pricelist.txt
```

```text
84ae669d0db0e2af225dec1a7fda2dcb9ab278d91ff2d97f5df7d1a832db1f6c  pricelist.txt
```

Type the same line and you'll get exactly this fingerprint. Now change one character in the file and run it again: the fingerprint changes completely.

**With real software:** many official download pages list each file's SHA-256 fingerprint next to it (Linux distributions, for example, or [Wireshark](https://www.wireshark.org)). After downloading:

- Linux: `sha256sum file-name`
- Mac: `shasum -a 256 file-name`
- Windows PowerShell: `Get-FileHash .\file-name -Algorithm SHA256`

If your fingerprint and the page's fingerprint match character for character, the file wasn't changed on the way. (PowerShell shows capital letters; in hexadecimal, capital and lowercase mean the same.)
</div>

One subtle point: where did you get the fingerprint from? If a thief takes over the download page itself, they'll change both the file and the fingerprint. So take the fingerprint from the official site over HTTPS ([Chapter 7](07-https.html)). Even better is checking the maker's **digital signature**, where the fingerprint itself is signed with the maker's private key ([Deep dive: the math of public keys](t-4-rsa.html)).

<quiz>
Q: A site mixes a different random salt into each customer's password before hashing. Which danger does that mainly reduce?
- Thieves can no longer guess passwords on the online login page
+ The same password no longer gives the same fingerprint, and precomputed hash lists or rainbow tables become useless
- Passwords can be reversed, but only by the admin
- Weak passwords become safe
Why: Salt makes everyone's fingerprint different, so one calculation can't crack everyone's password. Weak passwords can still fall to a dictionary attack, which is why a slow hash is also needed.

Q: Why is Argon2id better than plain SHA-256 for storing passwords?
- Argon2id fingerprints can be reversed to recover the password
- SHA-256 is broken, collisions have been found
+ Argon2id is deliberately slow and memory-hungry, so offline guessing on stolen hashes becomes far slower
Why: SHA-256 itself is secure, but it's fast. For passwords, that speed helps the thief. Argon2id raises the cost of every single guess.

Q: What did the SHAttered research show in 2017?
- MD5 can be reversed to recover passwords
- The first collision in SHA-256 was found
- Rainbow tables can break any hash
+ Two different PDF files with the same SHA-1 fingerprint
Why: Researchers from Google and CWI demonstrated the first practical SHA-1 collision. After that, retiring SHA-1 from security uses became even more urgent.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Topic summary</span>

- A cryptographic hash makes three promises: **preimage**, **second-preimage** and **collision** resistance.
- Collisions always exist (pigeonhole), but by the **birthday paradox**, finding one in an *n*-bit hash takes about 2^(*n*/2) tries. For SHA-256 that's 2<sup>128</sup>, impossible in practice.
- **MD5** and **SHA-1** are retired for security (SHAttered, 2017; NIST's 2030 deadline). Use **SHA-256** or **SHA-3**.
- Never store passwords in plain text or encrypted. Store them with a **unique salt per person + a deliberately slow hash** (Argon2id, scrypt, bcrypt). WordPress switched to bcrypt in version 6.8.
- In **offline guessing**, hash speed is everything. Slow hashes buy time but can't save weak passwords: long, unique passphrases are still a must.
- To verify a download: `sha256sum` or `Get-FileHash`, with the fingerprint taken from the official HTTPS page.
</div>
