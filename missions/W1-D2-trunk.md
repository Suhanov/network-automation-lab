# 🎯 Week 1 · Day 2 · Trunks

**Goal:** two switches share both VLANs over ONE cable.

```
 PC1 (10)  PC3 (20)            PC2 (10)  PC4 (20)
    └── SW1 ──── Gi0/1 ═══ trunk ═══ Gi0/1 ──── SW2 ──┘
```

## Do

- [ ] Save yesterday's file as `W1-D2.pkt`. Add **SW2**. Move PC2 + PC4 to SW2.
- [ ] Create VLAN 10 and 20 on SW2 too (same commands as yesterday).
- [ ] Link SW1 Gi0/1 ↔ SW2 Gi0/1. On **both** switches:

```
interface gi0/1
 switchport mode trunk
end
show interfaces trunk
```

## ✅ Check

- PC1 → PC2 works (VLAN 10 crosses the trunk)
- PC1 → PC4 fails (different VLAN)

## 🔨 Break it (the best way to learn)

Remove the trunk on SW2: `no switchport mode trunk`. Ping again. ❌. Put it back. ✅. You just did troubleshooting.

🎬 **Day 17 (VLANs part 2)** · 🧠 Anki 10 cards
