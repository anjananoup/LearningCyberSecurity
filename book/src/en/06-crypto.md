title: The Science of Secret Writing: Cryptography
subtitle: From Caesar's game to the encryption in your phone
short: Cryptography
---
Maya's laptop had a spreadsheet open: "tshirt_orders_final.xlsx". One hundred forty-eight rows (the number is the story's). Every row had a parent's name, email, phone number, home address, the shirt sizes, and how much they had paid or donated.

"Sami, the print shop wants this list by email so they can ship shirts straight to families. But you said someone could read stuff on the way..."

Sami put down her coffee. "Good memory. Email is a lot like a postcard. It hops from your laptop to Gmail's servers, to the print shop's mail server, to whoever opens it at the shop. Most hops are protected these days, but the file sits readable at both ends. One mistaken forward, and a hundred forty-eight families' addresses and phone numbers are out."

Mom looked up from her invoices at the kitchen table. "So put it on a flash drive and drive it over?"

"And if the flash drive falls out of her backpack at the mall?" Sami smiled. "The real fix is to write the file so that anyone who grabs it on the way can't read it, and only the right person can. That skill is called **cryptography**: the science of secret writing."

## Three words: plaintext, ciphertext, key

Sami grabbed a notepad from the counter.

<div class="box math" markdown="1">
<span class="t">Key idea</span>

- **Plaintext**: the original, readable information. For example "Jordan Lee, 614-555-0142, 12 Elm St".
- **Ciphertext**: the scrambled mess you get after locking it. Without the key it means nothing.
- **Encryption**: turning plaintext into ciphertext. The reverse is **decryption**.
- **Algorithm** or **cipher**: the rule for scrambling.
- **Key**: a secret number or word. Without it, knowing the rule still doesn't open the lock.
</div>

Mom frowned. "Shouldn't the rule be the secret? If people know the rule, anyone can undo it."

"Here's the fun part," Sami said. "Your front door lock: anybody can look up the brand and how it's built. A burglar still can't open it, because the key is on your keychain. Good cryptography works the same way: **everyone may know the rule, only the key is secret.** A Dutch linguist named Auguste Kerckhoffs wrote this down as a principle back in 1883, so it's called Kerckhoffs's principle. A system whose safety depends on 'nobody knows how it works' will fail the day somebody finds out."

## Your first lock: the Caesar cipher

"Let's start with a two-thousand-year-old lock," Sami said. "The story goes that Julius Caesar shifted each letter in his messages three places down the alphabet. A became D, B became E. That's the **Caesar cipher**."

<figure>
<svg viewBox="0 0 600 170" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<text x="20" y="22" fill="#5b6b67">Plain letters (plaintext)</text>
<g font-family="monospace" font-size="14" fill="#1f2d2b" text-anchor="middle"><text x="30" y="50">A</text><text x="51" y="50">B</text><text x="72" y="50">C</text><text x="93" y="50">D</text><text x="114" y="50">E</text><text x="135" y="50">F</text><text x="156" y="50">G</text><text x="177" y="50">H</text><text x="198" y="50">I</text><text x="219" y="50">J</text><text x="240" y="50">K</text><text x="261" y="50">L</text><text x="282" y="50">M</text><text x="303" y="50">N</text><text x="324" y="50">O</text><text x="345" y="50">P</text><text x="366" y="50">Q</text><text x="387" y="50">R</text><text x="408" y="50">S</text><text x="429" y="50">T</text><text x="450" y="50">U</text><text x="471" y="50">V</text><text x="492" y="50">W</text><text x="513" y="50">X</text><text x="534" y="50">Y</text><text x="555" y="50">Z</text></g>
<g stroke="#c0561f" stroke-width="1.5"><line x1="114" y1="56" x2="114" y2="86"/><line x1="282" y1="56" x2="282" y2="86"/><line x1="429" y1="56" x2="429" y2="86"/><line x1="534" y1="56" x2="534" y2="86"/></g>
<g font-family="monospace" font-size="14" fill="#1d4e89" text-anchor="middle" font-weight="700"><text x="30" y="104">D</text><text x="51" y="104">E</text><text x="72" y="104">F</text><text x="93" y="104">G</text><text x="114" y="104">H</text><text x="135" y="104">I</text><text x="156" y="104">J</text><text x="177" y="104">K</text><text x="198" y="104">L</text><text x="219" y="104">M</text><text x="240" y="104">N</text><text x="261" y="104">O</text><text x="282" y="104">P</text><text x="303" y="104">Q</text><text x="324" y="104">R</text><text x="345" y="104">S</text><text x="366" y="104">T</text><text x="387" y="104">U</text><text x="408" y="104">V</text><text x="429" y="104">W</text><text x="450" y="104">X</text><text x="471" y="104">Y</text><text x="492" y="104">Z</text><text x="513" y="104" fill="#c0561f">A</text><text x="534" y="104" fill="#c0561f">B</text><text x="555" y="104" fill="#c0561f">C</text></g>
<text x="20" y="132" fill="#5b6b67">Secret letters (ciphertext), key = 3</text>
<text x="20" y="156" fill="#1f2d2b">E → H,  M → P,  T → W,  Y → B: past Z it wraps back to A, like a clock</text>
</svg>
<figcaption>The Caesar cipher: every letter moves three places forward. X, Y and Z wrap around to A, B and C.</figcaption>
</figure>

Maya wants to text the print shop manager: **MEET AT TEN**. The key is 3. Shift one letter at a time:

| Plain | M | E | E | T | | A | T | | T | E | N |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 places forward | P | H | H | W | | D | W | | W | H | Q |

Ciphertext: **PHHW DW WHQ**. If the manager knows the key, they shift each letter three places **back** and get MEET AT TEN again. Encryption and decryption use the same key (3), just in opposite directions.

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Here is a word locked with key 3: **URERW**. What's the original word? The team builds one every season.

<details markdown="1"><summary>Show answer</summary>

Shift each letter three places back: U → R, R → O, E → B, R → O, W → T. The answer is **ROBOT**.
</details>
</div>

### Why Caesar breaks in one afternoon

Ayaan looked up from his game. "That's easy. There are only 25 possible keys. Just try them all."

Sami gave him a high five. "Exactly! That's called **brute force**: trying every key by sheer effort. Say we intercept this message and don't know the key: **ALHT ZOPYA**."

| Key tried | Shifting back gives | Makes sense? |
|---|---|---|
| 1 | ZKGS YNOXZ | No |
| 3 | XIEQ WLMVX | No |
| 5 | VGCO UJKTV | No |
| 7 | **TEAM SHIRT** | Yes! |
| 12 | OZVH NCDMO | No |

Trying 25 keys by hand takes five minutes; a computer does it in a blink. The number of possible keys is the **key space**, and Caesar's is only 25.

There's a second weakness. In English, E is the most common letter, then T, A and O. In a Caesar cipher every E always becomes the same letter (H, with key 3). In a long ciphertext, the most common letter is probably E, and that gives away the key. This trick is called **frequency analysis**. Even if you swap every letter for a random other letter (which makes the key space huge), frequency analysis still breaks it, because the fingerprint of the language stays.

> Sami's analogy: the Caesar cipher is a lock with only 25 possible key shapes. A burglar brings 25 keys and walks in. A good lock has so many key shapes that every burglar on Earth trying for a billion years would never find the right one.

## Modern locks: symmetric encryption and AES

"So what do real locks look like today?" Mom asked.

The most widely used one is called **AES** (Advanced Encryption Standard). NIST, the US standards agency, published it as a standard in 2001, and it now runs almost everywhere: your phone's storage, Wi-Fi with WPA2 and WPA3, bank transactions, the HTTPS on websites.

AES doesn't shift letters. It cuts the data into 16-byte blocks and mixes each block with the key over many rounds of shuffling and substituting, until no trace of the original pattern is left.

And the key? AES keys are 128, 192 or 256 bits long. A 128-bit key means 2¹²⁸ possible keys. That number has 39 digits:

`340282366920938463463374607431768211456`

Suppose a monster computer could test a trillion keys every second (our assumption, just to make the math easy). Trying them all would take about 1.08 × 10¹⁹ years, roughly 780 million times the current age of the universe. Brute force has no hope here.

<div class="box math" markdown="1">
<span class="t">Key idea: symmetric encryption</span>

When **the same key locks and unlocks**, it's called **symmetric encryption**. Caesar is symmetric, and so is AES. It is very fast, so it's what gets used for big things: large files, whole hard drives, video calls.
</div>

### Locked is not the same as untouched: authenticated encryption

Ayaan had a sneaky idea. "What if I can't read the locked file, but I flip some bits in it anyway? Like, mess up the shirt sizes?"

"Great attacker thinking," Sami said. "With older ways of using a cipher, flipping bits in the ciphertext could change the plaintext in ways the receiver wouldn't notice. So modern systems use **authenticated encryption**. The best-known kind is **AES-GCM**. It does two jobs at once: it locks the data, and it attaches a short **authentication tag**, like a tamper-evident seal on a medicine bottle. If even one bit of the ciphertext changes, the tag check fails and the receiver throws the whole thing away instead of reading garbage."

One rule comes with AES-GCM: every message needs a fresh one-time number called a **nonce** ("number used once"). Reusing one with the same key can break the protection badly. Good, standard software handles this for you.

### The big headache: how do you send the key?

Maya brightened. "So I lock the file with AES and email it to the print shop!"

"Sure. And what does the shop open it with?"

"The key... oh. I'd have to send the key too. And if I put the key in the same email..."

"...then whoever reads the email opens the file. It's like locking your bike and taping the key to the lock." Sami laughed. "This is called the **key distribution problem**. For centuries people used trusted couriers or met in person. But online you talk to hundreds of websites you've never met. How do you share a secret key with them?"

For small jobs there's a practical answer: **send the key and the locked file by different routes.** File by email, password by a phone call. A thief then has to control two separate channels at once. But websites need a much bigger idea.

## A lock with two keys: asymmetric encryption

"Mom, you know the blue USPS mailbox at the corner?"

"Sure. A slot on top, a locked door at the bottom."

"Anyone can drop a letter through the slot. But once it's inside, nobody can pull it back out, not even the person who dropped it. Only the mail carrier has the key to the door. The most beautiful idea in cryptography works exactly like that mailbox."

<div class="box math" markdown="1">
<span class="t">Key idea: asymmetric or public-key encryption</span>

Here everyone has **a pair of keys**, linked by math:

- **Public key**: the mailbox slot. You can hand it to anyone or post it on a website. It can only **lock**.
- **Private key**: the mail carrier's key. It is never shared. Things locked with the public key **open only with this key**.

Because the locking key and the opening key are different, this is called **asymmetric encryption**. The best-known version is **RSA**, published in 1977 by Rivest, Shamir and Adleman and named from their initials.
</div>

So Maya's problem is solved. The print shop sends Maya its public key, out in the open. Maya locks the file with it. Anyone who grabs both the public key and the locked file on the way still can't open it. The opening key lives only on the shop's computer.

<figure>
<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<rect x="10" y="10" width="580" height="130" rx="10" fill="#e8eef7"/>
<text x="24" y="32" fill="#1d4e89" font-weight="700">Symmetric: the same key at both ends</text>
<rect x="30" y="55" width="110" height="50" rx="8" fill="#fff" stroke="#1d4e89"/><text x="85" y="85" text-anchor="middle" fill="#1f2d2b">Maya</text>
<rect x="245" y="55" width="110" height="50" rx="8" fill="#fff6e8" stroke="#c0561f"/><text x="300" y="78" text-anchor="middle" fill="#1f2d2b">Locked file</text><text x="300" y="96" text-anchor="middle" fill="#5b6b67" font-size="12">AES</text>
<rect x="460" y="55" width="110" height="50" rx="8" fill="#fff" stroke="#1d4e89"/><text x="515" y="85" text-anchor="middle" fill="#1f2d2b">Print shop</text>
<g stroke="#1f2d2b" stroke-width="1.5" fill="none"><line x1="140" y1="80" x2="240" y2="80"/><path d="M234 75 L242 80 L234 85"/><line x1="355" y1="80" x2="455" y2="80"/><path d="M449 75 L457 80 L449 85"/></g>
<text x="85" y="125" text-anchor="middle" fill="#2e8b57">Key K</text><text x="515" y="125" text-anchor="middle" fill="#2e8b57">Same key K</text>
<text x="300" y="128" text-anchor="middle" fill="#c0561f" font-size="12">But how does K get there first?</text>
<rect x="10" y="155" width="580" height="135" rx="10" fill="#f3effa"/>
<text x="24" y="177" fill="#7b5cc4" font-weight="700">Asymmetric: lock with the public key, open with the private key</text>
<rect x="30" y="200" width="110" height="50" rx="8" fill="#fff" stroke="#7b5cc4"/><text x="85" y="230" text-anchor="middle" fill="#1f2d2b">Maya</text>
<rect x="245" y="200" width="110" height="50" rx="8" fill="#fff6e8" stroke="#c0561f"/><text x="300" y="223" text-anchor="middle" fill="#1f2d2b">Locked file</text><text x="300" y="241" text-anchor="middle" fill="#5b6b67" font-size="12">letter in the box</text>
<rect x="460" y="200" width="110" height="50" rx="8" fill="#fff" stroke="#7b5cc4"/><text x="515" y="230" text-anchor="middle" fill="#1f2d2b">Print shop</text>
<g stroke="#1f2d2b" stroke-width="1.5" fill="none"><line x1="140" y1="225" x2="240" y2="225"/><path d="M234 220 L242 225 L234 230"/><line x1="355" y1="225" x2="455" y2="225"/><path d="M449 220 L457 225 L449 230"/></g>
<text x="85" y="270" text-anchor="middle" fill="#7b5cc4" font-size="12">Shop's public key</text><text x="85" y="285" text-anchor="middle" fill="#5b6b67" font-size="12">(anyone may have it)</text>
<text x="515" y="270" text-anchor="middle" fill="#2e8b57" font-size="12">Shop's private key</text><text x="515" y="285" text-anchor="middle" fill="#5b6b67" font-size="12">(only the shop)</text>
</svg>
<figcaption>Top: a symmetric lock is fast, but both sides need the same key beforehand. Bottom: with an asymmetric lock, the opening key never travels.</figcaption>
</figure>

Mom thought for a moment. "Then why bother with AES? Use the mailbox for everything."

"Because the mailbox lock is slow. For the same amount of data, asymmetric encryption takes many times more computing than symmetric. So real systems combine them: asymmetric encryption safely delivers one small AES key, and then the big data travels under AES with that key. That's called **hybrid encryption**. In the next chapter you'll see it happen every time you open an HTTPS site."

If you want to see how the math works inside, with small numbers you can do by hand, read [Deep dive: the math of public keys](t-4-rsa.html).

## Making a key without sending it: the paint-mixing trick

"One more magic trick," Sami said. "Two people can agree on a secret key by shouting across a crowded street, and someone who hears every word still won't learn it."

Maya gave her a look.

Sami explained with paint. Mixing paints is easy, but separating a mix back into its colors is practically impossible.

1. Maya and the print shop openly agree on a common color: yellow. Everyone knows it.
2. Maya secretly picks red. The shop secretly picks blue. Neither tells anyone.
3. Maya mixes yellow + red into orange. The shop mixes yellow + blue into green. They swap these mixes in the open.
4. Maya adds her secret red to the shop's green. The shop adds its secret blue to Maya's orange.
5. Both now hold **yellow + red + blue**: the same brown!

The eavesdropper saw yellow, orange and green. To make the brown, they'd need the red or the blue, which nobody ever sent.

<figure>
<svg viewBox="0 0 600 330" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<text x="120" y="22" text-anchor="middle" fill="#1f2d2b" font-weight="700">Maya</text>
<text x="300" y="22" text-anchor="middle" fill="#5b6b67" font-weight="700">Open street (everyone sees)</text>
<text x="480" y="22" text-anchor="middle" fill="#1f2d2b" font-weight="700">Print shop</text>
<circle cx="300" cy="60" r="20" fill="#f2c94c" stroke="#1f2d2b"/><text x="330" y="65" fill="#1f2d2b">Common color</text>
<circle cx="60" cy="120" r="18" fill="#d64541" stroke="#1f2d2b"/><text x="85" y="113" fill="#1f2d2b" font-size="12">Secret red</text><text x="85" y="129" fill="#5b6b67" font-size="12">nobody knows</text>
<circle cx="540" cy="120" r="18" fill="#2f6fbf" stroke="#1f2d2b"/><text x="515" y="113" fill="#1f2d2b" font-size="12" text-anchor="end">Secret blue</text><text x="515" y="129" fill="#5b6b67" font-size="12" text-anchor="end">nobody knows</text>
<circle cx="120" cy="185" r="20" fill="#e8873a" stroke="#1f2d2b"/><text x="120" y="222" text-anchor="middle" fill="#5b6b67" font-size="12">yellow + red</text>
<circle cx="480" cy="185" r="20" fill="#5aa469" stroke="#1f2d2b"/><text x="480" y="222" text-anchor="middle" fill="#5b6b67" font-size="12">yellow + blue</text>
<g stroke="#1f2d2b" stroke-width="1.5" fill="none"><path d="M142 178 C250 150 350 150 458 178"/><path d="M450 172 L459 178 L449 183"/><path d="M458 195 C350 222 250 222 142 195"/><path d="M151 189 L141 195 L150 201"/></g>
<text x="300" y="145" text-anchor="middle" fill="#1f2d2b" font-size="12">orange goes</text><text x="300" y="232" text-anchor="middle" fill="#1f2d2b" font-size="12">green comes</text>
<circle cx="120" cy="275" r="22" fill="#7a5230" stroke="#1f2d2b"/><text x="120" y="315" text-anchor="middle" fill="#1f2d2b" font-size="12">green + her red</text>
<circle cx="480" cy="275" r="22" fill="#7a5230" stroke="#1f2d2b"/><text x="480" y="315" text-anchor="middle" fill="#1f2d2b" font-size="12">orange + its blue</text>
<text x="300" y="280" text-anchor="middle" fill="#2e8b57" font-weight="700">Both hold the same brown</text>
<text x="300" y="298" text-anchor="middle" fill="#5b6b67" font-size="12">This is the secret key, never sent</text>
</svg>
<figcaption>The paint-mixing picture of Diffie-Hellman key exchange. Only mixes travel in the open; the secret colors never leave home.</figcaption>
</figure>

This is called **Diffie-Hellman key exchange**, published in 1976 by Whitfield Diffie and Martin Hellman. In the real thing, paint is replaced by huge numbers and "clock math," where going forward is easy and going back is practically impossible. The full calculation with small numbers is in [Deep dive: the math of public keys](t-4-rsa.html).

## Hashes: a fingerprint for data

Now something that looks like encryption but is a completely different tool.

"Mom, can anyone draw your face just by looking at your fingerprint?"

"No."

"But when you show up, they can match the print and know it's you. A **hash** is that kind of fingerprint for data." Sami ran a command on Maya's laptop:

```bash
printf '%s' 'Order 25 dollars' | sha256sum
44f89bc83d6925931cbcb02e474ce13defd2a6ea8977551499f7476cc6250e9a  -

printf '%s' 'Order 26 dollars' | sha256sum
01b3c70a54d0ec3cde466ca2b7dafe0c55f847770ddece5e97a38c213288a06f  -
```

`SHA-256` is a hash algorithm. Whatever you feed it, one word or a whole movie, it always gives back a 256-bit fingerprint, which is 64 characters in hexadecimal. (What's hex? See [Deep dive: numbers and encoding](t-1-encoding.html).)

Maya's eyes went wide. "I changed one digit, 5 to 6, and the whole fingerprint changed?"

"Exactly. Of the 256 bits in those two fingerprints, 133 are different, about half, as if completely random. That's the **avalanche effect**: one pebble rolls and the whole hillside slides."

<div class="box math" markdown="1">
<span class="t">Key idea: four properties of a good hash</span>

1. **Same input, same fingerprint, every time**, on any computer.
2. **One-way**: there's no way to turn the fingerprint back into the data. You can only guess and compare.
3. **Avalanche**: change one character and the fingerprint changes completely.
4. **Collision-resistant**: finding two different inputs with the same fingerprint is practically impossible.
</div>

### A hash is not encryption

People mix these up all the time, so here they are side by side.

| | Encryption | Hash |
|---|---|---|
| Needs a key? | Yes | No |
| Can be reversed? | Yes, with the key | No, never |
| Output size | About as big as the input | Always the same size (256 bits for SHA-256) |
| Job | Keep secrets (confidentiality) | Spot changes, compare (integrity) |
| Fundraiser example | Locking the order list for the print shop | Checking a downloaded file wasn't altered |

Where are hashes used? Three big places:

- **Checking downloads:** many software sites publish the SHA-256 fingerprint of their installer. You compute the fingerprint of your download and compare. If they match, nobody changed the file on the way.
- **Storing passwords:** a good website doesn't store your password, it stores a fingerprint of it. At login it fingerprints what you type and compares. Plain SHA-256 isn't enough for this, though: you need salt and a deliberately slow hash. The whole story is in [Deep dive: hashing and password storage](t-3-hash.html).
- **Digital signatures:** coming right up.

<div class="box lab" markdown="1">
<span class="t">Hands-on</span>

Get the hash of any file on your own computer:

- **Windows** (PowerShell): `Get-FileHash .\photo.jpg -Algorithm SHA256`
- **Windows** (Command Prompt): `certutil -hashfile photo.jpg SHA256`
- **Mac**: `shasum -a 256 photo.jpg` · **Linux**: `sha256sum photo.jpg`

Make a copy of the file and run it again: same fingerprint. Add a single period to a text file and run it again: a totally different fingerprint.
</div>

## Digital signatures: stronger than ink

The next day the print shop manager called. "Maya, we got an email from your team: 'The address for order 145 changed. Ship that box to this new address instead.' That was you, right?"

It wasn't. Someone had used the team's name to try to steal a box of shirts.

"This is why we have **digital signatures**," Sami said. "Play the mailbox game backwards and you get a signature."

- Maya computes the hash of her message, then processes that hash with **her own private key**. The result is the signature. Only Maya has her private key, so nobody else can make it.
- The shop checks the signature with **Maya's public key** and compares it with its own hash of the message. If it matches, two things are certain: the message came from Maya's private key, and not a single character changed on the way.

Remember the three pillars from [Chapter 1](01-what-is-security.html)? Confidentiality, integrity, availability. Here's which crypto tool does which job:

| Tool | What it guarantees | Fundraiser example |
|---|---|---|
| Encryption (AES, RSA) | **Confidentiality**: nobody else can read it | The order list for the print shop |
| Authenticated encryption (AES-GCM) | **Confidentiality + integrity**: secret, and tampering is detected | The locked list can't be quietly altered |
| Hash (SHA-256) | **Integrity**: any change is noticed | Checking a downloaded installer |
| Digital signature | **Integrity + authenticity + non-repudiation**: who sent it, it's unchanged, and the sender can't later deny it | Is the "address changed" email real? |
| Key exchange (Diffie-Hellman) | A shared secret key without ever meeting | A browser's first contact with a website |

That last property in the signature row has a name: **non-repudiation**. "Repudiate" means "deny." Because only the private key's owner could have made the signature, the sender can't later say "I never sent that," as long as they kept their private key safe. That's why signatures are used for software updates, contracts and legal documents.

Mom nodded. "So anybody can fake my signature on a check. To fake this one, they'd have to steal my private key."

"Exactly. Your private key is the master key to the whole house. If it's stolen, all the math in the world doesn't help."

<div class="box think" markdown="1">
<span class="t">Think it through</span>

The team and the print shop probably won't set up signed email this week. What simple rule could they adopt today against "the address changed" emails? (Think back to [Chapter 3](03-phishing.html).)

<details markdown="1"><summary>Show answer</summary>

Any request to change a shipping address or payment details gets confirmed by calling a number you already know, never a number inside the email. That isn't cryptography, but it does the same job: it answers "Did Maya really send this?" through a separate, trusted channel.
</details>
</div>

## The fundraiser's new rules

Enough theory. Sami sat down with Maya and set up rules for sending the order list.

**1. Lock the file.** On Windows, the free 7-Zip program can make a `.7z` or `.zip` archive. Choose **AES-256** and a long passphrase ([Chapter 2](02-password.html)); in `.7z`, ticking "Encrypt file names" hides the names too. A secure upload portal from the print shop, or a folder shared only with their account, works as well.

<div class="box warn" markdown="1">
<span class="t">Careful</span>

The old zip password method (often called ZipCrypto) is weak and can be broken with known techniques. If a program offers both, always choose **AES-256**.

And never invent your own "secret rule" and assume it's safe, like writing everything backwards or converting it to Base64. Base64 is **encoding**, not encryption: anyone can reverse it without a key. Use well-tested, standard methods.
</div>

**2. Password by a different route.** The file goes by email; the passphrase goes to the manager by phone call. Never in the same email or the same chat.

**3. Send less.** To ship shirts, the print shop needs names, sizes and shipping addresses. They don't need parents' phone numbers or how much each family donated. Delete those columns. Data you never send can never leak.

**4. Delete when done.** Once the shirts ship, ask the shop to delete the list.

**5. Lock the laptop too.** If the laptop is stolen, encryption on the way doesn't help. Turn on full-disk encryption (BitLocker or Device Encryption on Windows, FileVault on a Mac). This is **encryption at rest**.

### End-to-end encryption: who can read your chats?

Jess had been listening the whole time from the couch. "The team does everything in a group chat. Shirt sizes, addresses, everything. Is that safe?"

"Good question. There are two kinds of encryption here, and the difference matters."

- **Encryption in transit**: locked from your phone to the company's server, unlocked at the server, then locked again on the way to the receiver. The road is safe, but the company's server can read it if it wants. Ordinary email works roughly like this.
- **End-to-end encryption (E2EE)**: locked on your phone, unlocked only on the receiver's phone. The server just carries a locked box and doesn't know what's inside. The keys are made on the two phones, using a trick like Diffie-Hellman's paint mixing.

WhatsApp and Signal use end-to-end encryption for personal chats by default. Facebook Messenger used to require turning it on, and in December 2023 Meta announced it was making it the default for personal chats and calls, rolling it out gradually. Plain SMS text messages are not end-to-end encrypted. If you're not sure about an app, check its official help pages, and treat "probably" as "no."

<div class="box warn" markdown="1">
<span class="t">What E2EE can't do</span>

- If **your phone itself** is stolen or infected with malware, the messages can be read right there, already unlocked. Encryption guards the road, not the house. (Chapters 8 and 9.)
- If the receiver takes a screenshot or forwards it, no math can stop that.
- Who you talked to and when (the **metadata**) isn't always hidden.
- Most important: if you send to an impostor, encryption will carefully deliver your message to the impostor. Checking who you're talking to is still your job.
</div>

### A note from the future: quantum computers

Ayaan had one more question. "Couldn't a quantum computer break all of this?"

"Some of it, someday," Sami said. A large enough quantum computer, which doesn't exist yet, could break today's public-key math (RSA, Diffie-Hellman and their elliptic-curve cousins). AES with long keys and SHA-256 hold up much better. Since attackers could record traffic now and decrypt it later, NIST finalized its first three **post-quantum** standards in August 2024: **FIPS 203** (ML-KEM, key exchange), **FIPS 204** (ML-DSA, signatures) and **FIPS 205** (SLH-DSA, signatures) ([NIST's announcement](https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved)). Browsers already use them. Your part: keep software updated, because new locks arrive through updates. More in the [deep dive](t-4-rsa.html).

<quiz>
Q: According to Kerckhoffs's principle, what must stay secret in a good encryption system?
- The algorithm or rule
+ Only the key
- The ciphertext
- Which program did the encrypting
Why: Even if everyone knows the rule, nobody can open the lock without the key. A system that depends on hiding the rule fails as soon as the rule leaks.

Q: What does HELLO become with a Caesar cipher and key 3?
- EBIIL
- IFMMP
+ KHOOR
- HELLO-3
Why: Each letter moves three places forward: H to K, E to H, L to O, O to R. So KHOOR.

Q: Maya encrypted a file with AES and emailed it. What's the best way to send the passphrase?
- At the end of the same email
- In the file name
- In a second email to the same address
+ By phone call, a different channel
Why: When the key and the locked file travel different routes, a thief has to control both at once. Sending them the same way is like taping the key to the lock.

Q: What does the authentication tag in AES-GCM add?
- It makes the encryption key longer
+ It lets the receiver detect if even one bit of the ciphertext was changed
- It hides who sent the message
- It lets you decrypt without the key
Why: Authenticated encryption keeps data secret and also seals it. If the tag doesn't check out, the receiver rejects the message instead of using tampered data.

Q: Which key does the print shop use to verify a digital signature on Maya's message?
- Maya's private key
- The print shop's private key
+ Maya's public key
- No key, just the hash
Why: A signature is made with the sender's private key, which only she has, and checked with the sender's public key, which anyone can have.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Chapter summary</span>

- A key turns **plaintext** into **ciphertext**. Everyone may know the rule; **only the key is secret** (Kerckhoffs's principle).
- The **Caesar cipher** shifts letters. With only 25 keys, it falls to **brute force** and **frequency analysis**.
- **Symmetric** encryption (AES): one key locks and unlocks, fast. **Authenticated encryption** (AES-GCM) also detects tampering. The problem: getting the key there first.
- **Asymmetric** encryption (RSA): public key locks, private key opens, like a mailbox. It's slow, so real systems use **hybrid** encryption.
- **Diffie-Hellman**: two sides build the same secret key over an open channel, like mixing paint.
- **Hash** (SHA-256): a fixed-size, one-way fingerprint; change one character and it all changes. **A hash is not encryption.**
- **Digital signature**: sign with the private key, verify with the public key. It shows who sent it, that nothing changed, and gives **non-repudiation**.
- Fundraiser rules: lock files with AES-256, send the password another way, send only what's needed, encrypt the laptop. **E2EE** guards the road, not the phone. Post-quantum standards (FIPS 203, 204, 205) are already rolling out through updates.
</div>

<p class="cliff">That evening Ms. Carter forwarded Maya a text from a parent: "Saw the half-price early-bird hoodie on your new team site and paid by Venmo. It even had the little lock icon, so I knew it was safe!" Maya opened the link. The team's logo, the team's photos, the robot from last season's banner. But the address was mapleridgebots-shop.example, a site Maya had never built. And next to the address sat a small, confident padlock.</p>
