title: Numbers and Encoding
subtitle: Binary, hex, Unicode, Base64: how computers write everything as numbers
short: Numbers and Encoding
from: 4,6
---
<div class="box sum" markdown="1">
<span class="t">Who this page is for</span>

It helps to have read Chapter 4 (this page explains where the 255 in IP addresses comes from). Nothing else is needed, just addition and multiplication. You'll learn: binary and hexadecimal numbers, how letters become numbers (ASCII, Unicode), how a Bangla letter becomes exactly three bytes (UTF-8, worked out by hand), Base64 and URL encoding, and why **encoding is not the same as hiding**. Reading time: about 20 minutes.
</div>

Leo bursts into the robotics lab holding his phone out. "Maya, look at this! I got a text with a link, and the end of the link says `dXNlcj1sZW8=`. That's a secret code. Hackers encrypted something!"

At the same moment, Maya is frowning at her laptop. She has just exported the T-shirt orders to a CSV file and opened it in a spreadsheet. Leo's grandpa's name shows up as `JosÃ© Martinez`. And her Nanu, who typed the family name in Bangla when she ordered a shirt for Ayaan, now appears as `à¦°à¦¹à¦®à¦¾à¦¨`. "Is the file broken? Is this a virus?"

Sami, who stopped by to pick Maya up, looks at both screens and laughs. "Two ends of the same story. Neither one is a secret code, and neither one is a virus. Computers write everything as numbers, and there are several 'handwritings' for writing those numbers. Read a file with the wrong handwriting and Bangla turns into gibberish. Know the right handwriting, and anyone can read Leo's 'secret code' in two seconds."

## 1. It's all numbers in the end: binary

Inside a computer are billions of tiny switches. Each switch is either off or on. Off we call `0`, on we call `1`. The information in one switch is called a **bit**.

One switch has only two states. Two switches side by side have four: 00, 01, 10, 11. Three have eight. Every new switch doubles the possibilities. A group of 8 switches is called a **byte**, and one byte has 2⁸ = 256 different states: the numbers 0 to 255.

We count with ten fingers, so in our numbers each place is worth ten times the one before: ones, tens, hundreds. A computer counts with two fingers, so each place is worth twice the one before. That's **binary**. The eight places in a byte are worth:

| Place | 8th | 7th | 6th | 5th | 4th | 3rd | 2nd | 1st |
|---|---|---|---|---|---|---|---|---|
| Worth | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |

Add up the places that hold a `1`, and you have the number. For example, `11000000` means 128 + 64 = **192**. And all ones, `11111111`, is 128 + 64 + 32 + 16 + 8 + 4 + 2 + 1 = **255**. That answers Chapter 4's question: each part of an IPv4 address is one byte, so it can't go above 255. To a computer, `192.168.1.1` is really 32 switches:

```text
192      .168      .1        .1
11000000  10101000  00000001  00000001
```

Going the other way, from an ordinary number to binary, there's an easy method: start from the biggest place; if its worth fits into what's left of your number, put a `1` there and subtract it.

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Write 168 in binary. Then check it against the second part of `192.168.1.1` above.

<details markdown="1"><summary>Show answer</summary>

128 fits into 168: `1`, leaving 40. 64 doesn't fit: `0`. 32 fits: `1`, leaving 8. 16 doesn't fit: `0`. 8 fits: `1`, leaving 0. The last three places are `0`.

Answer: `10101000`. Check: 128 + 32 + 8 = 168.
</details>
</div>

## 2. Hex: binary's short form

Binary is wonderful for computers and painful for people. Your eyes glaze over reading `10101000`. So almost everywhere in security work you'll see **hexadecimal**, or **hex** for short: base-16 numbers.

You need sixteen digits, but we only have ten (0 to 9). The other six are borrowed from the alphabet: `A`=10, `B`=11, `C`=12, `D`=13, `E`=14, `F`=15.

Hex's real advantage: **four bits are exactly one hex digit.** Four bits have 16 states, and hex has 16 digits. So one byte is always exactly two hex digits.

| Binary | Hex | Decimal | | Binary | Hex | Decimal |
|---|---|---|---|---|---|---|
| `0000` | `0` | 0 | | `1000` | `8` | 8 |
| `0001` | `1` | 1 | | `1001` | `9` | 9 |
| `0010` | `2` | 2 | | `1010` | `A` | 10 |
| `0011` | `3` | 3 | | `1011` | `B` | 11 |
| `0100` | `4` | 4 | | `1100` | `C` | 12 |
| `0101` | `5` | 5 | | `1101` | `D` | 13 |
| `0110` | `6` | 6 | | `1110` | `E` | 14 |
| `0111` | `7` | 7 | | `1111` | `F` | 15 |

Split `10101000` down the middle: `1010` and `1000`, which are `A` and `8`. So 168 is `A8` in hex. And 255 = `1111 1111` = `FF`. To show a number is hex, people often write `0x` in front: `0xA8`.

Where you'll meet hex:

- **MAC addresses**: `3C:52:82:1A:9F:07`, six bytes, two hex digits each.
- **IPv6 addresses**: `2001:db8::20`.
- **Hashes**: the result of `SHA-256` is 64 hex digits ([Deep dive: hashing](t-3-hash.html)).
- **Colors**: this book's orange is `#c0561f`, meaning red `C0`, green `56`, blue `1F`.
- **Inside packets**: tools like Wireshark show every byte of a packet in hex ([Deep dive: capturing packets](t-5-wireshark.html)).

## 3. From letters to numbers: ASCII

Numbers, done. But how does a computer store the name "Maya"? There's only one way: everyone agrees on a list saying which letter gets which number. Then you store the numbers instead of the letters.

For English, an old list like this is called **ASCII** (American Standard Code for Information Interchange). It has 128 slots: uppercase and lowercase English letters, digits, punctuation and a few control signals.

| Character | Decimal | Hex | Binary |
|---|---|---|---|
| (space) | 32 | `20` | `00100000` |
| `0` | 48 | `30` | `00110000` |
| `A` | 65 | `41` | `01000001` |
| `M` | 77 | `4D` | `01001101` |
| `a` | 97 | `61` | `01100001` |

Notice that uppercase `A` (65) and lowercase `a` (97) are different numbers. That's why, in a password, `Maya` and `maya` are completely different to a computer.

But 128 slots leave no room for Bangla. Or Arabic, Chinese, Hindi, or even the `é` in José. So countries and companies made their own lists, and the result was chaos. In Bangladesh, for example, Bangla was typed for many years with font-based systems like Bijoy: what the computer actually stored were the numbers of English letters, and a special font drew them in Bangla shapes. Without that font, you saw a jumble of English letters where the Bangla should be.

## 4. Unicode: one big book for every letter in the world

The fix is called **Unicode**. The idea is simple: give every letter of every writing system in the world its own number, in one giant shared book. That number is called a **code point**, written as `U+` followed by a hex number.

The Bangla script has its own section of the book, `U+0980` to `U+09FF`. A few examples:

| Character | Code point | Unicode name |
|---|---|---|
| অ | `U+0985` | BENGALI LETTER A |
| ক | `U+0995` | BENGALI LETTER KA |
| া (the "aa" sign) | `U+09BE` | BENGALI VOWEL SIGN AA |
| ্ (hasanta) | `U+09CD` | BENGALI SIGN VIRAMA |
| ষ | `U+09B7` | BENGALI LETTER SSA |
| é | `U+00E9` | LATIN SMALL LETTER E WITH ACUTE |

Here's a fun detail: what looks like one letter on screen is often several code points in the book.

- **কা** (ka) = ক (`U+0995`) + া (`U+09BE`): two code points.
- **ক্ষ** (khio) = ক (`U+0995`) + ্ (`U+09CD`) + ষ (`U+09B7`): three code points. The font joins all three into a single conjunct letter.

So the family name "রহমান" (Rahman) looks like four letters on screen, but in the book it's five code points: র, হ, ম, া, ন.

## 5. UTF-8: packing code points into bytes

Now we have numbers in the book. But which bytes does the number `U+0995` become in a file or a packet? The rule for that is called an **encoding**. The most common encoding on today's internet is **UTF-8**.

UTF-8's clever trick is: small numbers get fewer bytes, big numbers get more:

| Code point range | Bytes | Byte template (the x's get the number's bits) |
|---|---|---|
| `U+0000` to `U+007F` | 1 | `0xxxxxxx` |
| `U+0080` to `U+07FF` | 2 | `110xxxxx 10xxxxxx` |
| `U+0800` to `U+FFFF` | 3 | `1110xxxx 10xxxxxx 10xxxxxx` |
| `U+10000` to `U+10FFFF` | 4 | `11110xxx 10xxxxxx 10xxxxxx 10xxxxxx` |

Look at the first row: the 128 ASCII characters are exactly one byte in UTF-8, same as before. So all old English text is already valid UTF-8 without any change. That clever choice is a big reason UTF-8 took over.

The other rows cover everyone else. `é` (`U+00E9`) is in the second row: two bytes, `C3 A9`. Every Bangla letter is in the third row: three bytes. And emoji live in the fourth row: the robot face, `U+1F916`, is four bytes, `F0 9F A4 96`.

### Worked by hand: how ক becomes three bytes

The code point of ক is `U+0995`. That falls between `U+0800` and `U+FFFF`, so it's **three bytes**. Step by step:

**Step 1.** Hex to binary, four bits per hex digit:

```text
0      9      9      5
0000   1001   1001   0101
```

**Step 2.** The three-byte template has 4 + 6 + 6 = 16 x's. Split our 16 bits to fit:

```text
0000 | 100110 | 010101
```

**Step 3.** Drop them into the template:

```text
1110 xxxx    10 xxxxxx    10 xxxxxx
1110 0000    10 100110    10 010101
= 11100000   = 10100110   = 10010101
```

**Step 4.** Turn each byte back into hex:

```text
11100000 = 1110 0000 = E0
10100110 = 1010 0110 = A6
10010101 = 1001 0101 = 95
```

<figure>
<svg viewBox="0 0 600 220" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="u1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#5b6b67"/></marker></defs>
<text x="300" y="22" text-anchor="middle" fill="#5b6b67">How ক (U+0995) becomes three bytes in UTF-8</text>
<g fill="#1f2d2b" font-weight="700"><text x="15" y="70">U+0995 in bits</text><text x="15" y="130">UTF-8 template</text><text x="15" y="190">Result</text></g>
<rect x="190" y="48" width="120" height="34" rx="6" fill="#e8eef7" stroke="#1d4e89" stroke-width="1.5"/>
<rect x="320" y="48" width="120" height="34" rx="6" fill="#fff6e8" stroke="#c0561f" stroke-width="1.5"/>
<rect x="450" y="48" width="120" height="34" rx="6" fill="#f3effa" stroke="#7b5cc4" stroke-width="1.5"/>
<g fill="#fff" stroke="#5b6b67" stroke-width="1.5"><rect x="190" y="108" width="120" height="34" rx="6"/><rect x="320" y="108" width="120" height="34" rx="6"/><rect x="450" y="108" width="120" height="34" rx="6"/></g>
<g fill="#eef6f0" stroke="#2e8b57" stroke-width="1.5"><rect x="190" y="168" width="120" height="34" rx="6"/><rect x="320" y="168" width="120" height="34" rx="6"/><rect x="450" y="168" width="120" height="34" rx="6"/></g>
<g text-anchor="middle" fill="#1f2d2b"><text x="250" y="70">0000</text><text x="380" y="70">100110</text><text x="510" y="70">010101</text><text x="250" y="130">1110 xxxx</text><text x="380" y="130">10 xxxxxx</text><text x="510" y="130">10 xxxxxx</text><text x="250" y="190">11100000 = E0</text><text x="380" y="190">10100110 = A6</text><text x="510" y="190">10010101 = 95</text></g>
<g stroke="#5b6b67" stroke-width="1.5" marker-end="url(#u1)"><line x1="250" y1="83" x2="250" y2="106"/><line x1="380" y1="83" x2="380" y2="106"/><line x1="510" y1="83" x2="510" y2="106"/><line x1="250" y1="143" x2="250" y2="166"/><line x1="380" y1="143" x2="380" y2="166"/><line x1="510" y1="143" x2="510" y2="166"/></g>
</svg>
<figcaption>The 16 bits of ক's code point are split into groups of 4, 6 and 6, dropped into the x's of the three-byte template, and read back as hex: E0 A6 95.</figcaption>
</figure>

<div class="box math" markdown="1">
<span class="t">Key idea</span>

**ক = `U+0995` = three bytes in UTF-8: `E0 A6 95`**

The whole Bangla block (`U+0980` to `U+09FF`) falls in the three-byte range. So every Bangla code point is three bytes in UTF-8, while every English letter is one byte. "রহমান" is five code points, so 15 bytes; "Rahman" is only 6 bytes.
</div>

### The mystery of Maya's gibberish

Now Maya's CSV makes sense. In the file, "José" and "রহমান" were stored correctly in UTF-8. But the program that opened it assumed the file was in an old one-byte encoding (such as Windows-1252), where every byte is a separate Western European character. So `é`'s two bytes `C3 A9` were read as two characters, `Ã` and `©`. And ক's three bytes `E0 A6 95` would be read as three characters: `à`, `¦` and `•`.

```text
é      →  C3 A9     →  Ã©
José   →  5 bytes   →  JosÃ©
ক      →  E0 A6 95  →  à¦•
রহমান  →  15 bytes  →  à¦°à¦¹à¦®à¦¾à¦¨
```

Not a single byte was damaged; they were just read with the wrong list. This kind of gibberish even has a name: **mojibake**, from Japanese. The fix: instead of double-clicking the CSV, use the spreadsheet's "Import" or "Get Data" option and choose UTF-8 as the encoding. Importing a CSV into Google Sheets usually avoids the problem.

<div class="box warn" markdown="1">
<span class="t">Careful: looks the same, but isn't</span>

Unicode has many characters that look identical but have different numbers. For example, the English `a` is `U+0061`, while the Cyrillic (Russian alphabet) `а` is `U+0430`. Your eyes can't tell them apart.

Scammers use this to make fake domains: `mаpleridgebots.example`, where the `а` is Cyrillic. It looks exactly like the real address, but it's a completely different site. Inside the computer, a name like this is written in a form starting with `xn--` (here, `xn--mpleridgebots-w1k.example`), and many browsers show that real form in the address bar when a name mixes scripts suspiciously. If you suddenly see `xn--` in the address bar, stop. And remember Chapter 3's rule: go to familiar sites by typing them yourself or from a bookmark, not by clicking links.
</div>

## 6. Base64: dressing bytes up as text

Now for Leo's "secret code."

Some systems can only carry plain text, like old email rules or a web address. But the bytes of a photo, a PDF or any binary file can be anything at all, and many of them can't be printed. The solution: write the bytes using only 64 harmless characters: `A-Z`, `a-z`, `0-9`, `+` and `/`. That's **Base64**.

The rule: take three bytes (24 bits) and cut them into four pieces of six bits. Six bits give a number from 0 to 63, and each number maps to a character from the list (0 = `A`, 25 = `Z`, 26 = `a`, 51 = `z`, 52 = `0`, 61 = `9`, 62 = `+`, 63 = `/`).

Let's try the word "Man":

```text
Letters:   M          a          n
ASCII:     77         97         110
Binary:    01001101   01100001   01101110

Six bits each:  010011   010110   000101   101110
Numbers:        19       22       5        46
Characters:     T        W        F        u
```

"Man" becomes `TWFu`. Three bytes always become four characters, so Base64 makes data about one-third bigger. When the number of bytes isn't divisible by three, `=` is added at the end as padding: "Hi" becomes `SGk=`. If you see one or two `=` at the end of a string, it's very likely Base64.

Bangla can be Base64 too, because Base64 doesn't care about letters, only bytes. ক's UTF-8 bytes are `E0 A6 95`, exactly three, so in Base64 they become four characters: `4KaV`.

Decode the end of Leo's link, `dXNlcj1sZW8=`, and you get `user=leo`. Not a secret code at all: the website simply Base64-encoded that bit of information to carry it neatly in the address. (Who sent the link, and to which site it leads, is a separate question. An unknown link is still an unknown link; Chapter 3 applies.)

### Encoding is not encryption

Jess, who has been reading over Maya's shoulder, asks, "So what if someone stores a password in Base64?"

"That's the same as leaving it in the open," Sami says. Base64 has no key. The rule is public, and anyone can reverse it. For example, an old-style login method called HTTP Basic authentication has the browser send `admin:admin` Base64-encoded, as `YWRtaW46YWRtaW4=`. Without HTTPS, anyone in the middle can turn that back into `admin:admin` in one second.

<div class="box math" markdown="1">
<span class="t">Key idea</span>

**Three things, three purposes**

| | Purpose | Needs a key? | Reversible? | Examples |
|---|---|---|---|---|
| **Encoding** | Write data in another form so a system can carry it | No | Yes, by anyone | UTF-8, Base64, URL encoding |
| **Encryption** | Keep data secret | Yes | Only by whoever has the key | AES ([Chapter 6](06-crypto.html)) |
| **Hashing** | Take a fingerprint of data | No | No, it's a one-way street | SHA-256 ([Deep dive: hashing](t-3-hash.html)) |

An easy way to remember: encoding is translation, encryption is a lock, hashing is a fingerprint.
</div>

In security work, Base64 often shows up for the opposite reason: attackers hide harmful commands in Base64 so they don't stand out to a casual glance or a simple search tool. So when analysts in a SOC, like Sami, see a suspicious long Base64 string, the first thing they do is decode it and read it. Disguised, but not secret.

## 7. URL encoding

Some characters have special meanings in web addresses too. `?` means "the question starts here," `&` means "another piece of information," `=` separates a name from its value, and `/` means a folder. Spaces aren't allowed at all. So what happens when someone types "team tee" into the shop's search box?

The fix is to write the problem character's byte as `%` followed by two hex digits. This is called **URL encoding**, or **percent-encoding**:

| Character | Byte (hex) | In a URL |
|---|---|---|
| space | `20` | `%20` (sometimes `+` in forms) |
| `&` | `26` | `%26` |
| `=` | `3D` | `%3D` |
| ক | `E0 A6 95` | `%E0%A6%95` |

For a Bangla letter, you first find its UTF-8 bytes, then put `%` in front of each byte. So when Maya tests the shop's search by typing "রোবট" (robot) in Bangla, what actually travels in the address is:

```text
?s=%E0%A6%B0%E0%A7%8B%E0%A6%AC%E0%A6%9F
```

Four code points, twelve bytes, each byte written as three characters with its `%`. The browser's address bar usually shows "রোবট" nicely, but copy the address and paste it somewhere else, and this real form comes out.

Two security notes. First, scammers often pile on extra percent-encoding to hide where a link really goes, so it's hard to tell at a glance. Second, when building a website, input must be checked **after** decoding; otherwise `%3C` (which means `<`) or characters encoded twice can slip past the checks. You'll see why that's dangerous in [Chapter 10](10-web.html) and [Deep dive: XSS](t-7-xss.html).

<div class="box lab" markdown="1">
<span class="t">Hands-on</span>

These are completely safe; they just do math on your own computer. If Python is installed, type `python` (or `python3`) in a terminal and try:

```python
>>> hex(ord("ক"))                 # code point
'0x995'
>>> "ক".encode("utf-8")           # UTF-8 bytes
b'\xe0\xa6\x95'
>>> "é".encode("utf-8")
b'\xc3\xa9'
>>> len("রহমান"), len("রহমান".encode("utf-8"))
(5, 15)
>>> import base64
>>> base64.b64encode(b"Man")
b'TWFu'
>>> base64.b64decode("dXNlcj1sZW8=")
b'user=leo'
>>> from urllib.parse import quote
>>> quote("ক")
'%E0%A6%95'
```

`len("রহমান")` says five because it counts code points; counting bytes gives fifteen. On Linux, Mac or Windows WSL, you can do some of this without Python:

```bash
echo -n 'Man' | base64          # TWFu
echo 'TWFu' | base64 -d         # Man
echo -n 'ক' | xxd               # shows e0a6 95
```

Without `-n`, `echo` adds a newline character at the end, and the result changes. Try it and see what's different.
</div>

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Someone messages Maya: "Here's the new password for the team account, encrypted for safety: `Um9ib3RzQDIwMjY=`". Is it really encrypted? How can she tell?

<details markdown="1"><summary>Show answer</summary>

The `=` at the end and the mix of only letters and digits suggest Base64. Decode it and you get `Robots@2026`. It opened without any key, so it isn't encryption, just encoding. Anyone who sends Base64 and calls it "encrypted for safety" either doesn't understand the difference or is misleading you. And sending passwords by text message is a bad habit in the first place; a shared password manager is the right tool (Chapter 2).
</details>
</div>

<quiz>
Q: The Bangla letter ক has the code point `U+0995`. Which bytes does it become in UTF-8?
- `09 95`
- `C9 95`
+ `E0 A6 95`
- `4K aV`
Why: `U+0995` falls in the three-byte range. Dropping its bits into the `1110xxxx 10xxxxxx 10xxxxxx` template gives `11100000 10100110 10010101`, which is `E0 A6 95`.

Q: A website stores a password in Base64. How safe is that?
+ Not safe at all: Base64 has no key, so anyone can reverse it and read the real password
- Very safe, because Base64 is military-grade encryption
- Fairly safe, if there are two = signs at the end
- Safe, because Base64 is a hash
Why: Base64 is encoding, not encryption or hashing. The rule is public, so anyone can decode it. Passwords should be stored with a slow password hash.

Q: How is the largest number one byte can hold written in hex?
- `99`
- `100`
- `F`
+ `FF`
Why: One byte is eight bits; with all of them set to 1, that's 255. Four bits make one hex digit, so `1111 1111` = `FF`.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Topic summary</span>

- Everything in a computer is **bits** (0 or 1). Eight bits make a **byte**, holding 0 to 255. That's why each part of an IPv4 address only goes up to 255.
- **Hex** is base 16: four bits per digit, two digits per byte (`FF` = 255). MAC addresses, IPv6, hashes and packet dumps all use hex.
- **ASCII** is the list of 128 English characters (`A` = 65). **Unicode** is the book of every character in the world; Bangla is `U+0980` to `U+09FF`. One letter on screen is often several code points (কা = ক + া).
- **UTF-8** writes code points in 1 to 4 bytes. `é` is two bytes (`C3 A9`); every Bangla code point is three: **ক = `E0 A6 95`**. Read with the wrong encoding, text turns into gibberish (mojibake).
- Different characters that look the same can make fake domains. If you see `xn--` in the address bar, be careful.
- **Base64** writes bytes with 64 harmless characters, three bytes to four characters, with `=` padding. **URL encoding** writes problem characters as `%` plus hex.
- **Encoding is not hiding.** Encoding is translation, encryption is a lock, hashing is a fingerprint.
</div>
