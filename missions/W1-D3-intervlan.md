# 🎯 Week 1 · Day 3 · Make VLANs talk (router on a stick)

**Goal:** VLAN 10 and VLAN 20 can ping each other, through a router.

```
          R1 (2911)
           │ Gi0/0  (trunk, 2 sub-interfaces)
          SW1 ═══ SW2
```

## Do

- [ ] Add router **2911**. Cable R1 Gi0/0 ↔ SW1 Gi0/2. Make SW1 Gi0/2 a **trunk**.
- [ ] On R1:

```
enable
configure terminal
interface gi0/0
 no shutdown
interface gi0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.254 255.255.255.0
interface gi0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.254 255.255.255.0
end
show ip interface brief
```

- [ ] On every PC: **Default Gateway** = `.254` of its network.

## ✅ Check

PC1 → `ping 192.168.20.2` ✅ (first ping may time out: that's ARP. Normal.)

🎬 **Day 18 (VLANs part 3)** · ❓ `python tools/quiz.py --week 1`
