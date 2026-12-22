title: The Math of Public Keys
subtitle: RSA and Diffie-Hellman with clock math, worked out by hand
short: Public-key math
from: 6,7
---
<div class="box sum" markdown="1">
<span class="t">Who this page is for</span>

It helps to have read [Chapter 6](06-crypto.html) (cryptography), and [Chapter 7](07-https.html) (HTTPS) is even better. All you need is school multiplication and division, a little patience, and a pencil. You'll learn: clock math (modular arithmetic), a trick for keeping huge powers small, a complete toy RSA by hand (making keys, locking, unlocking, signing), Diffie-Hellman with numbers, why real keys are so big, elliptic curves, and what quantum computers change. Reading takes about 25 minutes, a bit more if you work along.
</div>

The mailbox story from Chapter 6 didn't satisfy Ayaan. "Computers don't have mail slots, they just have numbers. One number locks, a different number unlocks, and even if you know the first one you can't figure out the second? How is that possible?"

Sami pulled over Maya's notebook. "Let's build an RSA with small numbers, by hand. By the end you'll see the whole trick is school multiplication and a clock."

## 1. Clock math

"It's 9 a.m. What time is it five hours later?"

"Two," Ayaan said instantly.

"But 9 + 5 = 14, not 2."

"On a clock you start over after 12. So 14 minus 12 is 2."

"You just did **modular arithmetic**. Divide 14 by 12 and the remainder is 2. We write that as 14 mod 12 = 2."

<figure>
<svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<circle cx="130" cy="120" r="90" fill="#e8eef7" stroke="#1d4e89" stroke-width="2"/>
<g fill="#1f2d2b" text-anchor="middle"><text x="130" y="53">12</text><text x="166" y="63">1</text><text x="192" y="89">2</text><text x="202" y="125">3</text><text x="192" y="161">4</text><text x="166" y="187">5</text><text x="130" y="197">6</text><text x="94" y="187">7</text><text x="68" y="161">8</text><text x="58" y="125">9</text><text x="68" y="89">10</text><text x="94" y="63">11</text></g>
<path d="M80 120 A50 50 0 0 1 173.3 95" fill="none" stroke="#c0561f" stroke-width="2.5"/>
<path d="M172.5 86 L173.3 95 L165.5 90" fill="none" stroke="#c0561f" stroke-width="2.5"/>
<circle cx="80" cy="120" r="4" fill="#c0561f"/>
<text x="130" y="128" text-anchor="middle" fill="#c0561f" font-weight="700">+5</text>
<text x="260" y="70" fill="#1f2d2b" font-weight="700">9 + 5 = 14, but on the clock it's 2</text>
<text x="260" y="95" fill="#1f2d2b">14 mod 12 = 2 (14 ÷ 12 = 1, remainder 2)</text>
<text x="260" y="130" fill="#5b6b67">Caesar is clock math too (26 hours):</text>
<text x="260" y="152" fill="#5b6b67">Y (24) + 3 = 27, and 27 mod 26 = 1 = B</text>
<text x="260" y="187" fill="#1d4e89">mod means: divide, throw away the quotient,</text>
<text x="260" y="209" fill="#1d4e89">keep only the remainder</text>
</svg>
<figcaption>Clock math: once a number passes a fixed limit, it wraps back around from zero.</figcaption>
</figure>

Two more: 17 mod 5 = 2 (5 × 3 = 15, leaving 2), and 343 mod 55 = 13 (55 × 6 = 330, leaving 13).

Here's a great shortcut: **you can take the mod partway through a multiplication to keep numbers small, and the answer doesn't change.** For example, (13 × 13) mod 55: 169 mod 55 = 4. Then 4 × 13 = 52, which equals 13³ mod 55, without ever computing 13³ = 2197.

## 2. Big powers, small arithmetic

RSA needs calculations like 13²⁷ mod 55. The number 13²⁷ has 31 digits! But by squaring again and again and taking the mod each time, you can do it on paper. This trick is called **square-and-multiply**.

**Step 1: square repeatedly, mod 55 each time.**

| Power | Calculation | mod 55 |
|---|---|---|
| 13¹ | 13 | 13 |
| 13² | 13 × 13 = 169 | 169 − 165 = **4** |
| 13⁴ | 4 × 4 = 16 | **16** |
| 13⁸ | 16 × 16 = 256 | 256 − 220 = **36** |
| 13¹⁶ | 36 × 36 = 1296 | 1296 − 1265 = **31** |

**Step 2: break the exponent into powers of two.** 27 = 16 + 8 + 2 + 1. So 13²⁷ = 13¹⁶ × 13⁸ × 13² × 13¹.

**Step 3: multiply them in one at a time, mod 55 each time.**

- 31 × 36 = 1116 → 1116 − 1100 = **16**
- 16 × 4 = 64 → 64 − 55 = **9**
- 9 × 13 = 117 → 117 − 110 = **7**

So 13²⁷ mod 55 = **7**. Only seven small multiplications, and no number got bigger than four digits. Computers compute powers of 600-digit numbers exactly this way, in a blink.

## 3. A one-way street: multiplying is easy, splitting is hard

"What's 61 × 53?" Sami asked. Ayaan punched it into his phone in a second: "3233."

"Now the reverse: 3233 is the product of which two primes?" Ayaan started dividing by 2, 3, 5, 7, 11... The square root of 3233 is about 56.9, so he'd have to try every prime up to 56. On the sixteenth try, at 53, it worked.

"Sixteen tries for a four-digit number. Real RSA numbers are 2048 bits, which is **617 digits**. Nobody knows a fast way to split a number that big into its two prime factors. That's where RSA's security comes from."

> Sami's analogy: mixing two paints is easy, unmixing them is hard. Multiplying two primes is easy, finding them from the product is hard. A road like this is called a **one-way function**: easy to go, practically impossible to come back.

How hard? In 2020, researchers factored a 250-digit (829-bit) number called RSA-250. It took the equivalent of about 2,700 years of computer-core time ([UC San Diego news](https://cse.ucsd.edu/node/2053)). Everyday RSA keys today are much bigger than that.

## 4. Hands-on: toy RSA

Now the real work. Let's make a key pair for Maya with two tiny primes.

**Step 1, pick two primes:** p = 5, q = 11. These are secret.

**Step 2, compute n:** n = p × q = 5 × 11 = **55**. This is public. It's our "clock."

**Step 3, compute φ:** φ = (p − 1) × (q − 1) = 4 × 10 = **40**. (The Greek letter φ is pronounced "fee" or "fie." It's secret too. Easy to get if you know p and q, not if you only know n.)

**Step 4, choose the public exponent e:** a number that shares no common factor with 40 except 1. Since 40 = 2 × 2 × 2 × 5, anything divisible by 2 or 5 is out. We pick e = **3**.

**Step 5, find the private exponent d:** we want d such that (e × d) mod 40 = 1. So 3 × d must leave remainder 1 when divided by 40. Try 41: not divisible by 3. Try 81: 81 ÷ 3 = 27. Got it! 3 × 27 = 81 = 2 × 40 + 1. So d = **27**.

| | What | Who has it |
|---|---|---|
| **Public key** | (e = 3, n = 55) | Everyone: the mailbox slot |
| **Private key** | (d = 27, n = 55) | Only Maya: the mail carrier's key |
| Throw-away secrets | p = 5, q = 11, φ = 40 | Not needed after making the keys; dangerous if leaked |

### Locking

The print shop wants to send Maya a secret number: m = **7** (say, one digit of a pickup-locker code, or in real life a piece of an AES key). The shop uses Maya's public key:

**c = mᵉ mod n = 7³ mod 55 = 343 mod 55 = 13**

The shop sends **13** over the open internet. Anyone watching sees only 13.

### Unlocking

Maya uses her private key:

**m = cᵈ mod n = 13²⁷ mod 55**

We just worked this out with square-and-multiply in section 2: **7**. The original number is back!

<div class="box math" markdown="1">
<span class="t">Key idea: why it comes back</span>

Locking raises to the power e, unlocking to the power d, so overall the exponent is e × d = 81. We chose d so that e × d = 1 + (a multiple of 40). A theorem by the mathematician Euler says that on a clock like this, raising to the power φ (here 40) brings a number right back where it started, as if nothing happened. So m⁸¹ = m¹ × (m⁴⁰)², which mod 55 is just m. (Strictly, Euler's theorem needs m to share no factor with 55, but RSA works for every m from 0 to 54 anyway.)

Why can't a thief find d? Making d needed φ = 40, and φ needed p and q. The thief only knows n = 55. They'd have to split 55 into 5 and 11, which is the hard job from section 3.
</div>

<div class="box think" markdown="1">
<span class="t">Think it through</span>

With the same public key (e = 3, n = 55), the shop wants to send m = 2. What is the ciphertext c? Then check that Maya gets 2 back using d = 27.

<details markdown="1"><summary>Show answer</summary>

Locking: 2³ = 8, so c = **8**.

Unlocking: 8²⁷ mod 55. Squares: 8² = 64 → 9; 8⁴ = 81 → 26; 8⁸ = 676 → 16; 8¹⁶ = 256 → 36. Then multiply using 27 = 16 + 8 + 2 + 1: 36 × 16 = 576 → 26; 26 × 9 = 234 → 14; 14 × 8 = 112 → **2**. It's back.

Notice that just seeing c = 8, a thief could guess m = 2, since 8 is 2 cubed. More on this weakness of toy RSA in a moment.
</details>
</div>

## 5. Signing with the same keys

Chapter 6 said that playing the mailbox game backwards gives a signature. Here it is in numbers.

Maya wants to tell the print shop: "Order 145's address has NOT changed." The message gets hashed, and let's say on our toy clock (mod 55) the hash comes out to h = **9**.

**Making the signature (with Maya's private key):** s = hᵈ mod n = 9²⁷ mod 55. Squares: 9² = 81 → 26; 9⁴ = 676 → 16; 9⁸ = 256 → 36; 9¹⁶ = 1296 → 31. Then multiply using 27 = 16 + 8 + 2 + 1: 31 × 36 = 1116 → 16; 16 × 26 = 416 → 31; 31 × 9 = 279 → **4**. Maya sends the message plus the signature s = **4**.

**Checking (with Maya's public key, which anyone can do):** sᵉ mod n = 4³ mod 55 = 64 mod 55 = **9**.

The shop hashes the message itself and also gets 9. It matches, so the signature is genuine. If one character of the message changed, the hash wouldn't be 9 anymore, and with real-sized numbers nobody can make a matching signature without the private key.

## 6. A slightly bigger toy: the textbook example

Many books use a classic example: p = 61, q = 53. Then n = **3233**, φ = 60 × 52 = **3120**, e = **17** (3120 = 2⁴ × 3 × 5 × 13, which shares no factor with 17), and d = **2753**. Check: 17 × 2753 = 46801 = 15 × 3120 + 1. With m = 65, c = 65¹⁷ mod 3233 = **2790**. Rather than do powers that big by hand, let Python do it.

<div class="box lab" markdown="1">
<span class="t">Hands-on</span>

Open Python on your computer (or any online Python notebook). `pow(base, exponent, mod)` uses exactly the square-and-multiply trick.

```python
print(pow(7, 3, 55))      # toy RSA 1 (p=5, q=11), lock: 13
print(pow(13, 27, 55))    # unlock: 7
print(pow(3, -1, 40))     # find d: 27  (needs Python 3.8 or newer)

n, phi, e = 61 * 53, 60 * 52, 17   # toy RSA 2 (p=61, q=53)
d = pow(e, -1, phi)
print(n, phi, d)          # 3233 3120 2753
c = pow(65, e, n)
print(c, pow(c, d, n))    # 2790 65
```

`pow(e, -1, phi)` does step 5's job: find d so that e × d mod φ = 1. Now try making keys from two other small primes yourself.
</div>

### What real RSA keys look like

Real keys follow the same recipe with giant numbers. The primes p and q are each about 1024 bits (over 300 digits), chosen at random, so n is 2048 bits or more. And almost everyone uses the same public exponent: **e = 65537**. It's prime, and in binary it's 1 followed by fifteen 0s and a final 1, so square-and-multiply needs only 16 squarings and one extra multiplication. That makes locking and signature checks fast. The private exponent d, on the other hand, is as big as n itself.

<div class="box warn" markdown="1">
<span class="t">Careful: toys are toys</span>

These calculations are only for understanding. Never use homemade RSA for anything real:

- **The numbers are tiny:** anyone can split 55 or 3233 instantly. Real keys are at least 2048 bits.
- **"Textbook RSA" is predictable:** the same m always gives the same c, so if the message is just "yes" or "no," an attacker locks both and compares. Real systems mix in random padding (OAEP for encryption, PSS for signatures).
- **Details are traps:** small things like how primes are picked, or how long a calculation takes, can leak secrets.

Always use well-tested libraries and standard protocols such as TLS, or apps like Signal.
</div>

## 7. Diffie-Hellman with numbers

Remember the paint mixing from Chapter 6? Now swap paint for clock math.

**Agreed in public (the common color):** a prime p = **23** (the clock) and a base g = **5**.

**Secret colors:** Maya secretly picks a = **6**, the print shop picks b = **15**. Neither tells anyone.

**Making the mixes:**

- Maya: A = gᵃ mod p = 5⁶ mod 23. 5² = 25 → 2; 5⁴ = 2 × 2 = 4; 5⁶ = 5⁴ × 5² = 4 × 2 = **8**.
- Shop: B = gᵇ mod p = 5¹⁵ mod 23. 5⁸ = 4 × 4 = 16. Since 15 = 8 + 4 + 2 + 1: 16 × 4 × 2 × 5 = 640 → 640 − 621 = **19**.

In the open, Maya sends 8 and the shop sends 19.

**Mixing in your own secret:**

- Maya: Bᵃ mod p = 19⁶ mod 23. 19² = 361 → 361 − 345 = 16; 19⁴ = 16 × 16 = 256 → 256 − 253 = 3; 19⁶ = 3 × 16 = 48 → 48 − 46 = **2**.
- Shop: Aᵇ mod p = 8¹⁵ mod 23. 8² = 64 → 18; 8⁴ = 18 × 18 = 324 → 324 − 322 = 2; 8⁸ = 2 × 2 = 4. Then 4 × 2 × 18 × 8 = 1152 → 1152 − 1150 = **2**.

Both now hold the same secret number: **2**. It never crossed the wire.

| Paint analogy | In numbers | Who knows |
|---|---|---|
| Common yellow | p = 23, g = 5 | Everyone |
| Maya's secret red | a = 6 | Only Maya |
| Shop's secret blue | b = 15 | Only the shop |
| Orange (yellow + red) | A = 8 | Everyone (it went in the open) |
| Green (yellow + blue) | B = 19 | Everyone |
| Brown (all three) | Secret key = 2 | Only the two of them |

The eavesdropper knows 23, 5, 8 and 19. To get the key, they need to find which a makes 5ᵃ mod 23 = 8. Look how the powers jump around on the clock:

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 5ᵏ mod 23 | 5 | 2 | 10 | 4 | 20 | **8** | 17 | 16 | 11 | 9 | 22 |

There's no simple pattern. You have to try one at a time. On a 23-hour clock that's a game. But if p is 2048 bits, there isn't enough time in the universe to try them all. This hard problem is called the **discrete logarithm problem**.

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Diffie-Hellman by itself doesn't say who's on the other end. Suppose an attacker on public Wi-Fi intercepts Maya's 8 and sends the shop their own number instead, and intercepts the shop's 19 and sends Maya their own number. What happens? How does TLS prevent this?

<details markdown="1"><summary>Show answer</summary>

The attacker builds two separate keys, one with each side, sits in the middle and reads everything: a man-in-the-middle attack ([Chapter 5](05-network.html)). In TLS, the server **signs** its Diffie-Hellman number with its private key and sends a **certificate** signed by a CA ([Chapter 7](07-https.html)). A number swapped in by the attacker won't match the signature. That's why key exchange and identity checks always go together.
</details>
</div>

## 8. Elliptic curves: smaller keys, same strength

**Elliptic Curve Cryptography (ECC)** replaces clock numbers with points on a special curve that can be "added." Going forward is still easy and going back still hard, but much smaller keys give the same security: by NIST's estimates, a 256-bit ECC key is roughly as strong as a 3072-bit RSA key. Smaller keys mean faster math and less battery, so today's TLS 1.3 and messaging apps usually do key exchange with elliptic-curve Diffie-Hellman, such as X25519.

## 9. What happens when quantum computers arrive

"I heard quantum computers will break all encryption," Ayaan said.

"Not all, but everything on this page, yes," Sami said.

- In 1994 Peter Shor showed an algorithm that, on a large and accurate enough quantum computer, would quickly factor big numbers and solve discrete logarithms. That would break RSA, Diffie-Hellman and ECC all at once.
- No such quantum computer exists yet, and nobody knows for sure when one will. The worry is already here, though, because someone can store today's encrypted data and open it later: **"harvest now, decrypt later."**
- AES and SHA-256 are much less affected. Using longer keys, such as AES-256, is enough.

The answer is **post-quantum cryptography**: new math that runs on ordinary computers but that no known method, quantum or not, can break efficiently. On August 13, 2024, NIST finalized the first three standards ([NIST's announcement](https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved)):

| Standard | Name | Job | Built on |
|---|---|---|---|
| FIPS 203 | ML-KEM | Key exchange (replacing Diffie-Hellman) | Lattices: math on many-dimensional grids |
| FIPS 204 | ML-DSA | Digital signatures | Lattices |
| FIPS 205 | SLH-DSA | Digital signatures | Hash functions only |

More are coming: in March 2025 NIST picked **HQC**, based on error-correcting codes, as a backup key-exchange method in case lattices ever show a weakness, and a signature standard based on an algorithm called Falcon is in the works.

The switch has started. Since Chrome 131 in late 2024, Chrome has used a hybrid of classic X25519 and ML-KEM for TLS key exchange, so if one breaks the other still guards the key, and many large sites support it. In October 2026 NIST published its final transition plan, NIST IR 8547: today's quantum-vulnerable public-key algorithms (RSA, elliptic-curve signatures and Diffie-Hellman of both kinds) are to be deprecated after 2030 and disallowed under NIST standards after 2035. The lesson for you and me: keep software updated. New locks arrive through updates.

<quiz>
Q: What is 29 mod 8?
- 3
+ 5
- 8
- 29
Why: 8 × 3 = 24, and 29 − 24 = 5. Mod means the remainder.

Q: In toy RSA with p = 5, q = 11 and e = 3, why is the private exponent d = 27?
+ Because 3 × 27 = 81, and 81 divided by φ = 40 leaves remainder 1
- Because 27 is close to half of 55
- Because 27 = 3 × 3 × 3, the cube of e
- Because any odd number can be d
Why: d is chosen so that e × d mod φ = 1. That is what makes unlocking return the original number.

Q: In Diffie-Hellman the eavesdropper sees p, g, A and B. Why can't they get the secret key?
- Because A and B are sent encrypted
- Because p and g change every second
+ Because finding the secret a from A (the discrete logarithm) is practically impossible with big numbers
Why: The secret key needs a or b. There's no known fast way to work backwards from a power on the clock, and with big numbers trying every option is impossible.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Topic summary</span>

- **Clock math** (mod): divide and keep only the remainder. Taking the mod partway keeps numbers small, and **square-and-multiply** handles huge powers on paper.
- **One-way street:** multiplying two primes is easy, splitting the product is hard. That's RSA's foundation.
- **Toy RSA:** p = 5, q = 11 → n = 55, φ = 40, e = 3, d = 27. Lock: 7³ mod 55 = 13. Unlock: 13²⁷ mod 55 = 7.
- **Signature:** raise the hash to the private exponent (9²⁷ mod 55 = 4), check with the public exponent (4³ mod 55 = 9).
- **Diffie-Hellman:** p = 23, g = 5, a = 6, b = 15 → A = 8, B = 19, shared secret 2. Security rests on the **discrete logarithm problem**. Signatures are needed to confirm identity.
- Never use RSA with toy numbers or without padding for real work. Real keys use e = 65537 and are 2048 bits or more, or smaller but equally strong **ECC** keys.
- A big **quantum computer** could break RSA, Diffie-Hellman and ECC. **Post-quantum** standards (FIPS 203, 204, 205; 2024) are already rolling out, and NIST plans to retire the old algorithms after 2030 and disallow them after 2035. Keep software updated.
</div>
