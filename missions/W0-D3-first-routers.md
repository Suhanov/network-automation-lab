# 🎯 Week 0 · Day 3 · Your first 4 routers

**Goal:** start 4 routers, talk to them, stop them. You will do this every day.

---

## The picture

```
      r1 ────────── r2
      │              │
      │   area 0     │
      │              │
      r4 ────────── r3
```

## 1. Start the lab

```
cd ~/lab/labs/week2-ospf
sudo containerlab deploy
```

Wait ~30 s. You see a table with r1, r2, r3, r4 → `running`. ✅

## 2. Log in to r1

```
docker exec -it clab-ospf-r1 vtysh
```

You are now on a router. Try (like Cisco!):

```
show ip interface brief
show running-config
exit
```

## 3. Run the checker

```
python3 ~/lab/tools/check.py ospf
```

❌ Red is **normal** today: OSPF is not configured yet. That is your mission next week.

## 4. Stop the lab (always, at the end)

```
sudo containerlab destroy
```

---

## 🎬 Video: Jeremy's IT Lab **Day 4 (Intro to the CLI)**

## 🧠 Cards (5 min)

Import `cards/ccna-week1.csv` into **Anki** (free app, also on your phone). 10 cards a day, while waiting for the train.

➡️ Next week: `W1` missions (switching in Packet Tracer), then `W2` (OSPF in this lab).
