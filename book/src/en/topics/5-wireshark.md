title: Looking Inside Packets: Wireshark
subtitle: Capture your own computer's packets and see DNS, the TCP handshake and HTTPS with your own eyes
short: Looking inside packets
from: 4,5,12
---
<div class="box sum" markdown="1">
<span class="t">Who this page is for</span>

You should read [Chapter 4](04-internet.html) first (packets, IP, ports, TCP, DNS, HTTP). [Chapter 5](05-network.html) helps too, and [Deep dive: numbers and encoding](t-1-encoding.html) will help you read hex. You'll learn: installing Wireshark and making your first capture, the difference between capture filters and display filters, reading a DNS question, watching TCP's three-way handshake, and what you can and can't see in HTTP versus HTTPS packets. You need a computer of your own. Reading and trying it out takes about 40 minutes.
</div>

The Saturday after Chapter 4, Sami showed up with her laptop. "Last week I told you a lot about envelopes, addresses and ports. Today you'll see the envelopes for real."

Jess looked surprised. "You can see packets? I thought they just zip through the wire like electricity."

"There's a tool that keeps a copy of every packet leaving and entering your computer and opens it up for you. It's called **Wireshark**. Almost everyone who works with networks has it. At my job, when an alert comes in, sometimes the only way to know what really happened is to open the packets."

Mom looked up from her invoices. "A tool for opening other people's mail? That doesn't sound good."

"Good catch," Sami said. "That's why we start with the rules."

<div class="box warn" markdown="1">
<span class="t">Law and ethics: your own packets only</span>

- Run Wireshark **only on your own computer and your own network**, or with written permission from whoever owns the network. At school or work, ask the person in charge first.
- Capturing other people's traffic, or sitting on a coffee shop's Wi-Fi trying to see what others nearby are doing, can be a crime under US federal and state wiretapping and computer crime laws. "I was just learning" is not an excuse.
- Your own capture files can contain your cookies, personal details, even an unencrypted password. Don't post them online or share them.
</div>

## 1. Installing Wireshark

Wireshark is free and open source. Download it only from its own site, [wireshark.org](https://www.wireshark.org). Grabbing a "free Wireshark" from some other site invites the dangers from [Chapter 8](08-device.html) and [Chapter 9](09-malware.html).

- **Windows:** during installation it asks to install a small component called **Npcap**. That's what copies packets from your network card, so install it.
- **Linux** (Ubuntu-style): `sudo apt install wireshark`. It may ask whether regular users can capture packets. On your own computer, answering "yes" and adding yourself to the `wireshark` group means you don't have to run it as admin every time. More on Linux in [Deep dive: the Linux command line](t-2-linux.html).
- **Mac:** the Mac version from the site, which also asks to install a small helper that allows packet capture.

Good news: on today's home and school networks, switches and Wi-Fi encryption mean you'll normally see **only your own computer's packets**, not the person's next to you. That's plenty for learning, and it's what you should be seeing.

## 2. Your first capture

When Wireshark opens, it lists your network connections: Wi-Fi, Ethernet and a few others. The one with a small wavy line moving next to it is where traffic is flowing right now, usually Wi-Fi. Double-click it and the capture starts.

Instantly the screen fills with rows. Jess jumped. "I'm not even doing anything! Where are all these packets coming from?"

"Your computer isn't just sitting there. It's checking for updates, syncing the clock, refreshing open browser tabs, telling other devices on the network 'I'm here.' All of it shows up." The red square button at the top stops the capture.

The window has three parts:

| Part | What it shows |
|---|---|
| **Top: packet list** | One packet per row: number (No.), time, sender (Source), receiver (Destination), protocol, length and a one-line summary (Info) |
| **Middle: details** | The selected packet's envelopes, one inside another: Frame, Ethernet or Wi-Fi, IP, TCP or UDP, then DNS or HTTP. The layers from Chapter 4, in order |
| **Bottom: bytes** | Every byte of the packet in hex, with printable characters alongside |

Click a line in the middle part and its bytes light up in the bottom part. It's the best way to see that a packet's "envelope" is really just a few bytes.

## 3. Two kinds of filters

To find what matters among thousands of packets, you need filters. Wireshark has two kinds, and they speak different languages. Beginners mix them up all the time.

| | Capture filter | Display filter |
|---|---|---|
| When it works | Set before the capture starts | Any time, during or after |
| What it does | Anything that doesn't match is **never captured** | Everything is kept; it only **shows** what matches |
| Cost of a mistake | Missed packets are gone for good | Clear the filter and everything is back |
| Language | The older pcap/BPF language | Wireshark's own language |
| Examples | `host 192.168.1.10`, `port 53`, `not port 443` | `dns`, `ip.addr == 192.168.1.10`, `tcp.port == 80` |

While learning, usually capture everything with no capture filter, then search with display filters. The display filter box sits right above the packet list. As you type, it turns **green** if the syntax is right and **red** if it's wrong.

Some useful display filters:

| Filter | What it shows |
|---|---|
| `dns` | Only DNS questions and answers |
| `http.request` | Only HTTP requests |
| `tls` | HTTPS's locked packets |
| `quic` | HTTP/3 traffic, which runs over UDP |
| `ip.addr == 192.168.1.10` | Everything to or from this address |
| `tcp.port == 443` | All TCP packets on this port |
| `tcp.flags.syn == 1 && tcp.flags.ack == 0` | Only the first packet of each new TCP connection |
| `dns && !(ip.addr == 192.168.1.1)` | DNS questions going somewhere other than the router |

`&&` means "and," `||` means "or," `!` means "not." You can also write `and`, `or`, `not` in plain English.

## 4. Experiment 1: catch a DNS question

Let's catch Chapter 4's address-book question.

1. Start a capture on Wi-Fi in Wireshark.
2. Open a terminal (Command Prompt on Windows) and type `nslookup example.com`. (`example.com` is a real domain reserved for examples, so this works anywhere.)
3. Stop the capture and type `dns` in the display filter.

You'll see a few lines roughly like this (your addresses and numbers will differ):

```text
No.  Source         Destination    Protocol  Info
41   192.168.1.10   192.168.1.1    DNS       Standard query 0x1a2b A example.com
42   192.168.1.1    192.168.1.10   DNS       Standard query response 0x1a2b A example.com A 203.0.113.10
43   192.168.1.10   192.168.1.1    DNS       Standard query 0x1a2c AAAA example.com
44   192.168.1.1    192.168.1.10   DNS       Standard query response 0x1a2c AAAA example.com AAAA 2001:db8::10
```

Let's read it piece by piece:

- **Source and Destination:** the question went from your computer (`192.168.1.10`) to the router (`192.168.1.1`), and the answer came back the other way. Here the router acts as the resolver, or passes the question on to your internet provider.
- **`A` and `AAAA`:** `A` means "give me the IPv4 address," `AAAA` means "give me the IPv6 address." `nslookup` asks for both.
- **`0x1a2b`:** a number for the question, called the **transaction ID**. The answer carries the same number, so the computer knows which answer belongs to which question. Written in hex, did you notice?

Now click line 41 and open the middle part. You'll see the envelopes: `Internet Protocol Version 4`, inside it `User Datagram Protocol` (`Dst Port: 53`), inside that `Domain Name System (query)`, and under `Queries`, `example.com`.

<div class="box think" markdown="1">
<span class="t">Think it through</span>

From the capture above, answer three things: (a) Is DNS using TCP or UDP here? (b) On which port? (c) If someone could see this packet on your Wi-Fi's path, what would they learn?

<details markdown="1"><summary>Show answer</summary>

(a) UDP; the details part says `User Datagram Protocol`. Chapter 4 said ordinary DNS questions go over UDP, and here's the proof. (b) Port `53`. (c) They'd learn you want to go to `example.com`. Ordinary DNS is an open postcard. That's why many modern browsers and phones can encrypt DNS questions too (for example DNS over HTTPS). When the browser uses it, its lookups no longer show up as `dns` lines in Wireshark. (`nslookup` itself still uses ordinary DNS.)
</details>
</div>

## 5. Experiment 2: TCP's three-way handshake

In Chapter 4 you learned that TCP introduces itself in three steps before talking. Now watch it happen.

1. With capture running, open a site in your browser, such as `https://example.com`.
2. Stop the capture and use this filter: `tcp.flags.syn == 1 && tcp.flags.ack == 0`. It shows the first packet of each new connection.
3. Right-click any one, choose **Conversation Filter**, then **TCP**. Now you see only that one connection.

The first three lines will look like this:

```text
Source         Destination    Info
192.168.1.10   203.0.113.10   51544 → 443 [SYN] Seq=0 Win=64240 Len=0 MSS=1460
203.0.113.10   192.168.1.10   443 → 51544 [SYN, ACK] Seq=0 Ack=1 Win=65535 Len=0
192.168.1.10   203.0.113.10   51544 → 443 [ACK] Seq=1 Ack=1 Win=64240 Len=0
```

<figure>
<svg viewBox="0 0 600 270" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="w5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#1d4e89"/></marker><marker id="w6" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#c0561f"/></marker></defs>
<rect x="60" y="15" width="140" height="40" rx="8" fill="#fff6e8" stroke="#c0561f" stroke-width="1.5"/>
<text x="130" y="40" text-anchor="middle" fill="#1f2d2b">Your computer</text>
<rect x="400" y="15" width="140" height="40" rx="8" fill="#e8eef7" stroke="#1d4e89" stroke-width="1.5"/>
<text x="470" y="40" text-anchor="middle" fill="#1f2d2b">Web server</text>
<g stroke="#5b6b67" stroke-width="1.5"><line x1="130" y1="55" x2="130" y2="255"/><line x1="470" y1="55" x2="470" y2="255"/></g>
<line x1="130" y1="80" x2="468" y2="120" stroke="#c0561f" stroke-width="2" marker-end="url(#w6)"/>
<line x1="470" y1="140" x2="132" y2="180" stroke="#1d4e89" stroke-width="2" marker-end="url(#w5)"/>
<line x1="130" y1="200" x2="468" y2="240" stroke="#c0561f" stroke-width="2" marker-end="url(#w6)"/>
<g font-size="12" text-anchor="middle"><text x="300" y="88" fill="#c0561f" font-weight="700">1. SYN, Seq=0</text><text x="300" y="104" fill="#5b6b67">"I'd like to talk"</text><text x="300" y="148" fill="#1d4e89" font-weight="700">2. SYN-ACK, Seq=0, Ack=1</text><text x="300" y="164" fill="#5b6b67">"I hear you, do you hear me?"</text><text x="300" y="208" fill="#c0561f" font-weight="700">3. ACK, Seq=1, Ack=1</text><text x="300" y="224" fill="#5b6b67">"Yes, go ahead"</text></g>
<g font-size="11" fill="#5b6b67"><text x="20" y="262">port 51544</text><text x="520" y="262">port 443</text></g>
</svg>
<figcaption>The three-way handshake, with Wireshark's relative sequence numbers. After the third packet, real data starts flowing.</figcaption>
</figure>

A few things worth noticing:

- **`Seq` and `Ack`:** `Seq` (sequence) means "my envelope numbers start counting here." `Ack` (acknowledgment) means "I've received up to this number of yours, send the next one." The SYN itself uses up one number, so the reply says `Ack=1`.
- **The real numbers aren't zero.** For readability, Wireshark shows `Seq=0`, called a relative number. In the details you'll find `Sequence Number (raw)`, the real one: a huge random number. It's random on purpose, for security: if the numbers were predictable, an outsider could slip in fake packets.
- **Watch the ending too.** At the end of a connection you'll see `[FIN, ACK]`, meaning "I'm done talking." And `[RST]` means a sudden "cancel this connection," for example when someone knocks on a closed port.

You saw an abuse of this handshake in Chapter 5: sending thousands of SYNs without ever finishing the handshake, so the server's waiting list fills up. When an analyst sees a flood of SYNs in Wireshark with no ACKs coming back, eyebrows go up.

## 6. Experiment 3: HTTP versus HTTPS

This is today's main experiment: the difference between an open postcard and a locked box.

### a. HTTP: a tiny server on your own computer

We won't open anyone else's site's packets. Instead, let's run a tiny website on your own computer. If you have Python installed, make an empty folder, create a file called `test.html` in it, and write `Maple Ridge Robotics: test page` inside. Then open a terminal in that folder and run (on Mac and Linux, type `python3` instead of `python`):

```bash
python -m http.server 8000 --bind 127.0.0.1
```

`--bind 127.0.0.1` means the server can only be opened from your own computer, not by anyone else on the network. `127.0.0.1` is the special address every computer uses to point at itself, called **loopback**.

Now start a Wireshark capture on the loopback connection. On Windows it's usually called "Adapter for loopback traffic capture" (keep this option on when installing Npcap); on Linux it's `lo`. In your browser, open:

```text
http://127.0.0.1:8000/test.html?name=Jess&size=M&phone=555-0142
```

The name, size and phone part at the end pretends someone filled in an order form. Stop the capture and filter with `http`. Right-click the `GET /test.html?...` line and choose **Follow**, then **TCP Stream**. A window shows the whole conversation:

```http
GET /test.html?name=Jess&size=M&phone=555-0142 HTTP/1.1
Host: 127.0.0.1:8000
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) ...

HTTP/1.0 200 OK
Server: SimpleHTTP/0.6 Python/3.12.1
Content-type: text/html
...
```

Name, phone number, which page, which browser, all perfectly readable. (If your test page has non-English text, choose UTF-8 under "Show data as" at the bottom of the window. With ASCII, letters outside the English alphabet show as dots, because each one takes several bytes that aren't in the ASCII table.)

Jess stared at the screen. "When you said an HTTP order was an open postcard, this is what you meant."

### b. HTTPS: the locked box

Now start a new capture on Wi-Fi and open `https://example.com` in your browser. Stop and filter with `tls`.

This time the picture is different. First you'll see a few introduction packets: `Client Hello`, `Server Hello`. Then rows and rows of `Application Data`. Click any `Application Data` line and look at the bytes at the bottom: random-looking hex, no readable words. Following the stream just shows gibberish too. Which page was requested, what came back, cookies, form data: all locked.

One thing stays visible, though. Open the `Client Hello` packet and look for `Extension: server_name`, or filter with `tls.handshake.extensions_server_name`. It says `example.com`. The browser has to tell the server which site it wants before the lock goes on, because one server can host many sites. This is called **SNI** *(Server Name Indication)*. And the DNS question before it showed the name too. (A newer feature, **ECH** *(Encrypted Client Hello)*, hides this name as well. Chrome and Firefox support it, but it only works when the website's server supports it too, so you'll still see SNI on many sites.)

One small surprise: on some sites the `tls` filter may show nothing. Many newer sites use **HTTP/3**, which runs over UDP using a protocol called **QUIC** instead of TCP. Then filter with `quic`. The locking works the same way.

| What someone watching the packets learns | HTTP | HTTPS |
|---|---|---|
| Your IP address and the server's | Yes | Yes |
| Which site (domain name) | Yes | Usually yes (from DNS and SNI) |
| Which page on the site (`/checkout`) | Yes | No |
| Form data, passwords, cookies | Yes | No |
| The page's text and images | Yes | No |
| Can they change the data? | Yes, without being caught | No; if changed, the browser notices |

<div class="box math" markdown="1">
<span class="t">Key idea</span>

HTTPS doesn't hide everything. **Who** you're talking to (the addresses and usually the site name) is visible. But **what** you're saying is locked, and if someone changes it on the way, it's detected. How that lock works is the subject of [Chapter 6](06-crypto.html) and [Chapter 7](07-https.html).
</div>

When you're done, press `Ctrl+C` in the terminal to stop the Python server.

## 7. Wireshark in a SOC

Mom asked, "So at work you stare at these blue and green lines all night?"

Sami laughed. "Not all night. A bank's network has so many packets every second that nobody could look at them all. First other tools raise an alert ([Chapter 12](12-soc.html)). Then I pull out the packets from the time of the suspicious event and open them in Wireshark. The questions are always the same: who talked to whom, on which port, how much data went, and what was inside."

A few Wireshark menus are especially useful for that:

- **Statistics → Conversations:** how many packets and bytes went between each pair of addresses. If a huge amount of data suddenly went to an unknown address, this is where it jumps out.
- **Statistics → Protocol Hierarchy:** what share of the capture each protocol makes up. A strange protocol on an office computer raises questions.
- **Analyze → Expert Information:** Wireshark's own list of warnings, like retransmissions and resets, a quick way to spot trouble.
- **File → Save As:** keeps a capture in a `.pcapng` file to open later. In an investigation this is evidence, so it must be handled carefully ([Deep dive: digital forensics](t-10-forensics.html)).

Wireshark also comes with **tshark**, a command-line version that does the same filtering without the window, handy for big files or scripts.

For practice, the Wireshark wiki and many training platforms offer sample capture files made for learning. You can open them and explore all kinds of protocols without going near anyone else's network.

<quiz>
Q: After a capture, you want to see only DNS packets but keep all the others in the file. What do you use?
- The capture filter `port 53`
+ The display filter `dns`
- Start a new capture
- Search the bytes at the bottom
Why: A display filter only changes what's shown; every packet stays captured. A capture filter is set before starting, and anything it skips can't be recovered.

Q: What is the correct order of TCP's three-way handshake?
- ACK, SYN, SYN-ACK
- SYN, ACK, FIN
- SYN-ACK, SYN, ACK
+ SYN, SYN-ACK, ACK
Why: The client sends SYN, the server replies with SYN-ACK, and the client confirms with ACK. Then real data starts flowing.

Q: If someone watches your HTTPS packets on your Wi-Fi's path, what can they usually learn?
- The password you typed into a form
+ Which server you're talking to, and usually the site's name
- Which page on the site you opened
- The page's full text
Why: HTTPS locks the content. But IP addresses stay visible, and the site's name can usually be seen from the DNS question and SNI.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Topic summary</span>

- **Wireshark** captures and opens your own computer's packets. Download it only from wireshark.org, run it **only on your own devices or with permission**, and don't share capture files.
- The window has three parts: the packet list, layer-by-layer details and the bytes in hex.
- A **capture filter** (`port 53`) is set beforehand and skips what doesn't match. A **display filter** (`dns`, `tcp.port == 443`) works any time and only changes what's shown.
- DNS questions usually go over UDP port `53`, unencrypted: anyone on the path can see which site you want.
- TCP's handshake is **SYN → SYN-ACK → ACK**. Wireshark shows relative numbers; the real ones are random.
- With **HTTP**, Follow TCP Stream shows everything. With **HTTPS**, the content is locked, but addresses and usually the site name (SNI) stay visible; HTTP/3 shows up as `quic`.
- In a SOC, Wireshark is an investigation tool: Conversations, Protocol Hierarchy and Expert Information help spot what's unusual.
</div>
