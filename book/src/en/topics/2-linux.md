title: The Linux Command Line: A Defender's Toolkit
subtitle: Files, permissions, users, logs and SSH: your first steps in the terminal
short: Linux command line
from: 8,12,15
---
<div class="box sum" markdown="1">
<span class="t">Who this page is for</span>

It helps to have read [Chapter 8](08-device.html) (accounts and least privilege), and even better if you remember public and private keys from [Chapter 6](06-crypto.html). No programming or Linux experience needed. You'll learn: where to run Linux safely, the core terminal commands, file permissions (`rwx`, `chmod`), users and `sudo`, how to see running processes and open ports, how to find suspicious logins in a log file, how to update safely, and how to log in with SSH keys instead of passwords. About 45 minutes to read and try.
</div>

Ever since the job-shadow day, one picture had stuck in Maya's head. On a big screen in Sami's SOC, white text on a black window scrolled past fast, and Sami typed a few words and pulled one suspicious login out of thousands of lines.

"What was that black window? Can you teach me?"

Sami laughed. "That's a Linux terminal. It looks scary, but it's just like texting: you type an instruction, the computer texts back. Bring your laptop on Saturday."

## Why security people learn Linux

**Linux** is a free, open-source family of operating systems. Ubuntu, Debian and Fedora are all versions of Linux, called **distributions**, or distros.

| Reason | What it means |
|---|---|
| Most internet servers run Linux | The host behind the fundraiser site almost certainly does. To protect a server, you speak its language. |
| Reading and analyzing logs | A few commands chained together can pull the one line you need out of a million |
| Security tools | Many tools, like Wireshark and nmap, run most naturally on Linux, and some only on the command line |
| Automation | A job you do every day can be written into a file and run in one go |
| You can see inside | Almost everything is a file or plain text, so it's easier to understand what the system is doing |

There are distros built specially for security work, like Kali Linux. But plain Ubuntu is the best start. Learn to drive before you buy a race car.

## Three safe ways to run Linux

You don't need to wipe Windows off your laptop.

| Way | What it is | Good for |
|---|---|---|
| **WSL** *(Windows Subsystem for Linux)* | Linux running inside Windows, a feature from Microsoft | Windows users, the easiest start |
| **Virtual machine** | Software like VirtualBox runs a separate "computer" inside yours | A fully separate lab you can break without harm ([Chapter 15](15-ethical-hacking.html)) |
| **Live USB** | Boot Linux from a USB stick without installing anything | A quick taste |

Maya's laptop runs Windows 11. Sami had her open PowerShell **as administrator** and type:

```text
wsl --install
```

After a restart, Ubuntu opened and asked for a username and password. Maya picked the username `maya`. This password belongs to Linux inside WSL, and she'll need it later for `sudo`, so it goes into her password manager.

## First steps in the terminal

The screen showed:

```text
maya@laptop:~$
```

This is the **prompt**. It means: user `maya`, computer named `laptop`, currently in `~` (short for your home folder), and `$` means a regular user. Whatever you type after it runs when you press Enter. In the rest of this page, examples skip the prompt and show only the command.

| Command | What it does | Memory hook |
|---|---|---|
| `pwd` | Which folder am I in? | *print working directory* |
| `ls` | What's in this folder? | *list* |
| `ls -l` | Detailed list: permissions, owner, size, date | *long* |
| `ls -a` | Include hidden files (names starting with `.`) | *all* |
| `cd folder` | Go into a folder; `cd ..` goes up one; `cd ~` goes home | *change directory* |
| `mkdir name` | Make a new folder | *make directory* |
| `cat file` | Show a short file | *concatenate* |
| `less file` | Page through a long file; `q` to quit | |
| `head` / `tail` | First or last 10 lines of a file | |
| `cp`, `mv` | Copy; move or rename | *copy, move* |
| `rm file` | Delete | *remove* |
| `man command` | The manual for a command; `q` to quit | *manual* |

<div class="box warn" markdown="1">
<span class="t">Careful: `rm` has no recycle bin</span>

On Windows, deleted files go to the Recycle Bin. In a Linux terminal, `rm` usually deletes for good. Be extra careful with `rm -r` (a folder and everything inside it) and with anything that starts with `sudo`. If someone online says "just run this command, it'll fix everything," first understand what it does. Running a command you don't understand is like signing a paper you haven't read. Be especially wary of one-liners that download a script and run it straight away, like `curl ... | bash`.
</div>

### Where things live in Linux

Everything in Linux starts at one top folder, `/`, called the **root directory**. There's no `C:` or `D:`.

| Folder | What's there | Through a security lens |
|---|---|---|
| `/home/maya` | Maya's own files | Each user's own room |
| `/etc` | System settings files | Changing these changes how the system behaves |
| `/var/log` | Log files | The guard's logbook |
| `/tmp` | Temporary files | Everyone can write here, so attackers often drop files here too |
| `/root` | The root user's home | Regular users can't get in |
| `/usr/bin` | Programs | Usually only root can change these |

## File permissions: who can read, write and run

Maya made a folder, put a file in it and ran `ls -l`:

```text
-rw-r----- 1 maya maya 1240 Dec 20 10:15 orders.csv
```

That one line holds a lot. The first ten characters matter most.

<figure>
<svg viewBox="0 0 600 250" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<g font-family="monospace" font-size="26" text-anchor="middle">
<text x="80" y="60" fill="#5b6b67">-</text>
<text x="140" y="60" fill="#1d4e89">r</text><text x="175" y="60" fill="#1d4e89">w</text><text x="210" y="60" fill="#1d4e89">-</text>
<text x="290" y="60" fill="#2e8b57">r</text><text x="325" y="60" fill="#2e8b57">-</text><text x="360" y="60" fill="#2e8b57">-</text>
<text x="440" y="60" fill="#c0561f">-</text><text x="475" y="60" fill="#c0561f">-</text><text x="510" y="60" fill="#c0561f">-</text>
</g>
<rect x="120" y="72" width="110" height="6" fill="#1d4e89"/>
<rect x="270" y="72" width="110" height="6" fill="#2e8b57"/>
<rect x="420" y="72" width="110" height="6" fill="#c0561f"/>
<text x="80" y="105" text-anchor="middle" fill="#5b6b67">Type</text>
<text x="80" y="125" text-anchor="middle" fill="#5b6b67">- file</text>
<text x="80" y="145" text-anchor="middle" fill="#5b6b67">d folder</text>
<text x="175" y="105" text-anchor="middle" fill="#1d4e89" font-weight="700">Owner (u)</text>
<text x="175" y="125" text-anchor="middle" fill="#1f2d2b">maya</text>
<text x="175" y="145" text-anchor="middle" fill="#1f2d2b">read + write</text>
<text x="325" y="105" text-anchor="middle" fill="#2e8b57" font-weight="700">Group (g)</text>
<text x="325" y="125" text-anchor="middle" fill="#1f2d2b">group members</text>
<text x="325" y="145" text-anchor="middle" fill="#1f2d2b">read only</text>
<text x="475" y="105" text-anchor="middle" fill="#c0561f" font-weight="700">Others (o)</text>
<text x="475" y="125" text-anchor="middle" fill="#1f2d2b">any other user</text>
<text x="475" y="145" text-anchor="middle" fill="#1f2d2b">nothing</text>
<rect x="100" y="175" width="440" height="60" rx="8" fill="#e8eef7"/>
<text x="320" y="200" text-anchor="middle" fill="#1f2d2b">r = read = 4 · w = write = 2 · x = execute = 1</text>
<text x="320" y="222" text-anchor="middle" fill="#1d4e89" font-weight="700">rw- = 4+2 = 6 · r-- = 4 · --- = 0 · so 640</text>
</svg>
<figcaption>The ten permission characters: the first is the type, then three each for the owner, the group and everyone else.</figcaption>
</figure>

Three permissions, for three groups of people:

- `r` *(read)*: read the file. For a folder, list what's inside.
- `w` *(write)*: change the file. For a folder, create or delete files inside.
- `x` *(execute)*: run it as a program. For a folder, enter it.

> "Think of your school locker," Sami said. "You have the combination, so you can open it and put things in. Your locker partner can look in when it's open but can't change the lock. Everyone else in the hallway can't touch it."

You change permissions with `chmod` *(change mode)*. The number form is the most common: for each group, add r=4, w=2, x=1.

| Number | Letters | When |
|---|---|---|
| `600` | `rw-------` | Only the owner can read and write: secrets, SSH private keys |
| `640` | `rw-r-----` | Owner writes, group reads, others nothing |
| `644` | `rw-r--r--` | Everyone can read, only the owner changes: ordinary web pages |
| `755` | `rwxr-xr-x` | Everyone can run, only the owner changes: programs, folders |
| `777` | `rwxrwxrwx` | Everyone can do everything: almost always wrong and dangerous |

```text
chmod 600 secret.txt
ls -l secret.txt
```

`chown` *(change owner)* changes a file's owner and usually needs `sudo`.

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Leo once said: "Videos wouldn't upload to the test copy of our site, so I ran `chmod -R 777` on the whole site folder and now everything works." Why is that a bad fix? And what number is `rwxr-x---`?

<details markdown="1"><summary>Show answer</summary>

`777` means any user or program on the server can change the files in that folder. If someone gets in through a weak plugin, they can easily plant malicious code in the site's files. The right fix is to find out which user the web server runs as, and give only that user or group write permission, and only on the upload folder. That's least privilege.

`rwxr-x---` = (4+2+1)(4+0+1)(0+0+0) = **750**.
</details>
</div>

## Users, root and sudo

The most powerful user on Linux is **root**. Root can read and change every file and run anything, with even more power than a Windows admin. Root's prompt ends in `#` instead of `$`.

Working as root every day is dangerous, exactly as in [Chapter 8](08-device.html). So you work as a regular user, and for the one command that needs root's power, you put `sudo` *(superuser do)* in front:

```text
whoami
id
sudo apt update
```

`whoami` shows who you are, and `id` shows which groups you belong to. `sudo` asks for **your own** password, not root's. And it writes in the system log who ran which command with `sudo`, and when. You'll see such a line in a moment.

### Where passwords live

```text
cat /etc/passwd
sudo cat /etc/shadow
```

`/etc/passwd` lists all users, and anyone can read it. But passwords aren't there. Password **hashes** live in `/etc/shadow`, which only root can read. The first command works as a regular user; the second won't work without `sudo`. You're watching permissions do their job. What a hash is, and why passwords are stored that way, is in [Deep dive: hashing](t-3-hash.html).

## Processes and open ports: what's running right now

Every running program is a **process**, and each has a number, its **PID** *(process ID)*.

| Command | What it does |
|---|---|
| `ps aux` | List every process: user, PID, CPU and memory use, command |
| `top` | A live list of who's working hardest; `q` to quit |
| `kill PID` | Ask a process to stop |
| `ss -tulpn` | Which programs are listening for network connections, and on which ports (add `sudo` to see every program's name) |

The security questions: is anything running with a strange name, eating unusual CPU (maybe secret crypto-mining), or running from `/tmp`? Is anything listening on a port you didn't expect? An unexpected open port is an unexpected door. When a device suddenly gets very slow (a sign you'll meet in [Chapter 9](09-malware.html)), this is the first place to look.

## Reading logs: one suspicious line in a thousand

Now the fun part. On Ubuntu and Debian, logins and `sudo` use are traditionally written to `/var/log/auth.log`. Many newer systems keep logs in the `systemd` journal, which you read with `journalctl` (for example, `journalctl -u ssh` for the SSH service). In WSL these logs may be empty, because nobody logs into it from outside. So we'll make a sample log ourselves.

<div class="box lab" markdown="1">
<span class="t">Hands-on: build a sample log and analyze it (15 minutes)</span>

On your own Linux (WSL or a VM), copy this whole block into the terminal. It creates a file called `auth-sample.log`. The IP addresses are reserved for documentation, not anyone's real address, and the server name is made up.

```bash
cat > auth-sample.log <<'EOF'
Dec 20 02:14:07 mrb-web sshd[1201]: Failed password for invalid user admin from 203.0.113.45 port 51122 ssh2
Dec 20 02:14:09 mrb-web sshd[1201]: Failed password for root from 203.0.113.45 port 51130 ssh2
Dec 20 02:14:12 mrb-web sshd[1203]: Failed password for root from 203.0.113.45 port 51144 ssh2
Dec 20 02:15:40 mrb-web sshd[1210]: Failed password for invalid user test from 198.51.100.77 port 60211 ssh2
Dec 20 02:15:43 mrb-web sshd[1210]: Failed password for invalid user oracle from 198.51.100.77 port 60219 ssh2
Dec 20 02:16:01 mrb-web sshd[1214]: Failed password for root from 203.0.113.45 port 51190 ssh2
Dec 20 09:02:11 mrb-web sshd[1302]: Accepted publickey for sami from 192.0.2.10 port 40022 ssh2
Dec 20 09:05:30 mrb-web sudo:     sami : TTY=pts/0 ; PWD=/home/sami ; USER=root ; COMMAND=/usr/bin/apt update
EOF
```

Now run these one at a time:

```bash
grep "Failed password" auth-sample.log
grep -c "Failed password" auth-sample.log
grep "Accepted" auth-sample.log
grep "Failed password" auth-sample.log | awk '{print $(NF-3)}' | sort | uniq -c | sort -nr
```

The last command prints:

```text
      4 203.0.113.45
      2 198.51.100.77
```
</div>

What happened, step by step:

- `grep "text" file` shows only the lines containing that text. A sieve for a pile of a thousand lines.
- `grep -c` just counts: 6 failed attempts.
- The `|` symbol is a **pipe**. It sends one command's output into the next, like a conveyor belt in a factory.
- `awk '{print $(NF-3)}'` splits each line into words and prints the fourth from the end. Our lines end with "from IP port number ssh2", so that's the IP.
- `sort` sorts, `uniq -c` collapses identical neighboring lines and counts them, and the final `sort -nr` puts the biggest numbers on top.

Read the result: around 2 a.m., two addresses failed six logins in about two minutes, guessing common names like `root`, `admin`, `test` and `oracle`. That's an automated **password-guessing attack** ([Chapter 2](02-password.html)). And at 9 a.m., Sami logged in **with a public key, not a password** (`Accepted publickey`), then ran an update with `sudo`. The last line shows how `sudo` writes everything down.

The SIEM in [Chapter 12](12-soc.html) does exactly this, just across millions of log lines from thousands of devices, automatically, sounding an alert when a rule matches. On a single server, a small tool like `fail2ban` can do a mini version: watch the log and temporarily block an IP after repeated failures.

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Write a command that shows which usernames were guessed in `auth-sample.log`, and how many times each. Hint: `grep -o` shows only the part that matched.

<details markdown="1"><summary>Show answer</summary>

For usernames that don't exist:

```bash
grep -o "invalid user [a-z]*" auth-sample.log | sort | uniq -c
```

Result: `admin`, `oracle` and `test` once each. For `root`, `grep -c "Failed password for root" auth-sample.log` gives 3. Lesson: the attacker tried `root` most, which is why many servers don't allow root to log in directly over SSH.
</details>
</div>

To watch a live log as new lines arrive, use `tail -f file` (Ctrl + C to stop). On a real server, reading logs usually needs `sudo`, because logs contain sensitive information.

## Updates: everything in two lines

[Chapter 8](08-device.html)'s update lesson is even easier on Linux. On Ubuntu and Debian, the **package manager** `apt` updates the whole system and every installed program at once:

```bash
sudo apt update
sudo apt upgrade
```

The first line fetches news of which packages have new versions; the second installs them. Packages come from the distro's official **repositories**, and they're signed, so your system can check they weren't tampered with. Ubuntu can also install security updates automatically with a package called `unattended-upgrades`.

Downloading a script from an unknown website and running it, or adding an unknown repository, carries the same risk as running an unknown `.exe` on Windows. When you do download a file by hand, compare its SHA-256 fingerprint with the one the official site publishes:

```bash
sha256sum ubuntu.iso
```

Even official sources aren't magic. In 2024, a backdoor was discovered hidden in xz utils, a compression library used by many Linux systems. It was caught by a developer who noticed SSH logins had become slightly slower, before it reached most stable releases. That story is in [Deep dive: secure code](t-14-secure-code.html).

## SSH: logging into a faraway server safely

If the fundraiser site ever moves to its own rented server (the IaaS of [Chapter 11](11-cloud.html)), you'll work on it from a distance. That's what **SSH** *(Secure Shell)* is for: an encrypted terminal over the network, usually on port `22`.

```text
ssh maya@server.example
```

You can log in to SSH with a password, but you just saw in the log that automated programs guess passwords around the clock. Logging in with an **SSH key** is better, and it's a direct use of the public/private key pairs from [Chapter 6](06-crypto.html).

```bash
ssh-keygen -t ed25519
```

This creates two files on your computer (usually in `~/.ssh`):

- `id_ed25519`: the **private key**. This is your key. Never share it or upload it anywhere. Give it a passphrase when you create it, so a stolen copy isn't immediately usable.
- `id_ed25519.pub`: the **public key**. This is the lock you install on the server. It's fine if people see it.

The public key goes into `~/.ssh/authorized_keys` in your account on the server; one easy way is `ssh-copy-id maya@server.example`. After that, at login the server sends a challenge that only the private key can answer. No password crosses the network at all.

> "A password is like saying the secret knock out loud at the door: someone can overhear it, or guess it," Sami said. "An SSH key is a lock that only opens for the key in your pocket, and the key never even leaves your pocket."

Once key logins work, server admins usually turn off password logins and direct root logins in SSH's settings file (`/etc/ssh/sshd_config`). Do that without testing first and you can lock yourself out of your own server, so practice it on your own lab VM.

The private key file must have permission `600`. If it's more open than that, SSH refuses to use it. The permissions section pays off.

<div class="box warn" markdown="1">
<span class="t">Law and ethics</span>

Run every command on this page on **your own** computer, your own WSL or VM, or a server you own or have written permission to use. Guessing passwords on someone else's server over SSH, or logging in with a key you found, is a crime under the US Computer Fraud and Abuse Act and state laws, and in nearly every other country too. Being a minor doesn't make it legal. For legal ways to practice the attacker's side, see the practice platforms and home lab in [Chapter 15](15-ethical-hacking.html).
</div>

## Command cheat sheet

| Job | Commands |
|---|---|
| Where am I, what's here | `pwd`, `ls -la` |
| View files | `cat`, `less`, `head`, `tail -f` |
| Search and count | `grep`, `grep -c`, `wc -l` |
| Sort and tally | `sort`, `uniq -c`, `sort -nr` |
| Permissions | `ls -l`, `chmod 600`, `chown` |
| Who am I, borrow power | `whoami`, `id`, `sudo` |
| Processes and ports | `ps aux`, `top`, `kill`, `ss -tulpn` |
| Logs | `less /var/log/auth.log`, `journalctl` |
| Updates and checks | `sudo apt update`, `sudo apt upgrade`, `sha256sum` |
| Remote login | `ssh-keygen -t ed25519`, `ssh-copy-id`, `ssh` |

Maya stayed until evening. At the end she wrote in her notebook: "The black window isn't scary. Running commands you don't understand is." Sami read it and said, "That line belongs on every system administrator's wall."

<quiz>
Q: `ls -l` shows a file's permissions as `-rw-r--r--`. What does that mean?
- Everyone can read, write and run the file
+ The owner can read and write; the group and everyone else can only read
- Only the owner can read it, and nobody can do anything else
- It's a folder that nobody can enter
Why: The first `-` means an ordinary file. Then owner `rw-`, group `r--`, others `r--`. As a number, that's 644.

Q: How should you keep an SSH private key?
- With `777` permissions, so every program can use it
- Copied into the server's `authorized_keys` file
- Backed up on GitHub
+ On your own computer, with `600` permissions and a passphrase, shared with nobody
Why: Only the public key goes on the server. The private key is your key: keep it readable only by you.

Q: Roughly what does `grep "Failed password" auth.log | awk '{print $(NF-3)}' | sort | uniq -c | sort -nr` do?
+ Pulls the IP address out of each failed-login line, counts how often each appears, and sorts from most to least
- Deletes all the failed lines from the log file
- Automatically blocks the attacking IP addresses
- Shows the usernames of all successful logins
Why: `grep` sieves, `awk` picks out the IP, `sort` and `uniq -c` count, and the last `sort -nr` puts the biggest number on top. It only shows; it doesn't change or block anything.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Topic summary</span>

- Servers, logs and security tools live mostly in the Linux world, so the command line is a core skill. Start safely with **WSL**, a **virtual machine** or a live USB.
- Core commands: `pwd`, `ls`, `cd`, `cat`, `less`, `cp`, `mv`, `rm` (no recycle bin), `man`. Never run a command you don't understand.
- **Permissions:** owner, group, others; r=4, w=2, x=1 for each. `600` for secrets, `644` for ordinary files, `755` for programs. `777` is almost always wrong.
- **root** can do everything, so work as a regular user and use `sudo` when needed; it logs everything. Password hashes live in `/etc/shadow`, readable only by root.
- `ps aux` and `top` show processes, `ss -tulpn` shows listening ports. `grep`, the pipe `|`, `sort` and `uniq -c` turn a log into evidence of a password-guessing attack.
- `sudo apt update` and `sudo apt upgrade` update everything from signed official repositories; check downloads with `sha256sum`.
- **SSH keys** (`ssh-keygen -t ed25519`) beat passwords: public key on the server, private key with you at `600`.
</div>
