# 🎯 Week 1 · Day 1 · VLANs (Packet Tracer)

**Goal:** 4 PCs on 1 switch, split in 2 groups that can't talk to each other.

## The picture

```
 PC1 (VLAN 10)   PC2 (VLAN 10)   PC3 (VLAN 20)   PC4 (VLAN 20)
     Fa0/1           Fa0/2           Fa0/3           Fa0/4
        └───────────────┴──── SW1 ────┴───────────────┘
```

## Build (drag and drop)

- [ ] 1 switch **2960**, 4 **PCs**, cables: the ⚡ "automatic" cable
- [ ] PC IPs (Desktop → IP Configuration): PC1 `192.168.10.1` · PC2 `192.168.10.2` · PC3 `192.168.20.1` · PC4 `192.168.20.2` · mask `255.255.255.0`

## Type (click SW1 → CLI)

```
enable
configure terminal
vlan 10
 name SALES
vlan 20
 name IT
interface range fa0/1-2
 switchport mode access
 switchport access vlan 10
interface range fa0/3-4
 switchport mode access
 switchport access vlan 20
end
show vlan brief
```

## ✅ Check

- PC1 → `ping 192.168.10.2` works
- PC1 → `ping 192.168.20.1` fails (different VLAN = different network. **Good!**)

🎬 Jeremy's IT Lab **Day 16 (VLANs part 1)** · 🧮 `python tools/subnet.py` 10 min
