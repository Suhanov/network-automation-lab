# 🎯 Week 1 · Day 4 · STP (why loops don't kill the network)

**Goal:** add a 2nd cable between SW1 and SW2. Watch STP block one.

## Do

- [ ] Add a second cable SW1 Gi0/2 ↔ SW2 Gi0/2 (make both trunks).
- [ ] Wait 30 s. One link light turns **orange** = blocked. That's STP saving you.
- [ ] On both switches:

```
show spanning-tree vlan 10
```

Find: **Root ID** · which port is **BLK** (blocking).

## 🎮 Make SW2 the root

```
configure terminal
spanning-tree vlan 10 priority 4096
end
show spanning-tree vlan 10
```

## ✅ Check

SW2 now says `This bridge is the root`. Lowest priority wins.

🎬 **Day 20 (STP part 1)** · 🧠 Anki
