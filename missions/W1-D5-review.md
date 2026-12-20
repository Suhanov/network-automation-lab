# 🎯 Week 1 · Day 5 · Break & fix + save to GitHub

**Goal:** prove to yourself you can find faults. No new theory today.

## 🔨 Fault hunt (open `W1-D3.pkt`)

Do each one, then fix it **without looking at your notes first**:

1. On SW1 put Fa0/1 in VLAN 20. → What breaks? Which command shows it? (`show vlan brief`)
2. Shut R1 Gi0/0 (`shutdown`). → Which pings fail? (`show ip interface brief`)
3. Remove the gateway on PC3. → What can PC3 still reach?

## 💾 Save your work (first commit!)

In Ubuntu:

```
cd ~/lab
mkdir -p configs/week1
cp /mnt/c/Users/$USER/Documents/*.pkt configs/week1/ 2>/dev/null
git add -A
git commit -m "Week 1: VLANs, trunks, inter-VLAN, STP"
```

## ⏱️ Weekend: first calm quiz

```
python3 tools/quiz.py --week 1
```

Write the score in `notes/diary.md`. Whatever it is. It's a **starting point**, not a grade.
