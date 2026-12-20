# 🎯 Week 0 · Day 1 · Set up your tools

**Goal:** at the end, 3 tools are installed. Nothing else.

**Time:** about 1 hour (installs run while you do something else)

---

## 1. Packet Tracer (Cisco's practice simulator)

- [ ] Go to **netacad.com** → create a free account (you do this, not Claude)
- [ ] Search "Packet Tracer" → download for Windows → install
- [ ] Open it. Log in. You see an empty white space? ✅

## 2. WSL (Linux inside Windows: we need it for the real lab)

- [ ] Click Start → type **PowerShell** → right-click → **Run as administrator**
- [ ] Type:

```
wsl --install -d Ubuntu
```

- [ ] Restart the PC when it asks
- [ ] Ubuntu opens by itself → choose a username and a password (write them down somewhere safe)

## 3. Check it

Open Ubuntu (Start → Ubuntu) and type:

```
uname -a
```

✅ You see a line with `Linux` and `microsoft`? **Done.**

---

## 🎬 Video for today (relax, just watch)

Jeremy's IT Lab: **"Free CCNA | Network Devices | Day 1"** on YouTube.

## ✏️ Diary

Write one line in `notes/diary.md`, for example: `1 Jan: installed PT + WSL. Watched Day 1.`

➡️ Tomorrow: `W0-D2-containerlab.md`
