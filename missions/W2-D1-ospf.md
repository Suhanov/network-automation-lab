# 🎯 Week 2 · Day 1 · OSPF on real routers

**Goal:** the 4 routers learn every network by themselves. The checker goes all green.

```
      r1 ── 10.0.12.0/30 ── r2
      │                      │
 10.0.14.0/30          10.0.23.0/30
      │                      │
      r4 ── 10.0.34.0/30 ── r3
   loopbacks: 1.1.1.1  2.2.2.2  3.3.3.3  4.4.4.4
```

## Do

```
cd ~/lab/labs/week2-ospf && sudo containerlab deploy
docker exec -it clab-ospf-r1 vtysh
```

On **r1** (then do the same idea on r2, r3, r4 with their own networks):

```
configure terminal
router ospf
 ospf router-id 1.1.1.1
 network 1.1.1.1/32 area 0
 network 10.0.12.0/30 area 0
 network 10.0.14.0/30 area 0
end
show ip ospf neighbor
```

Stuck? The answers are in `labs/week2-ospf/solution/`. Look **after** you tried for 15 minutes.

## ✅ Check

```
python3 ~/lab/tools/check.py ospf
```

All green → `git commit -am "OSPF lab works"` 🎉 → `sudo containerlab destroy`

🎬 **Day 26 (OSPF part 1)** · ❓ `python3 tools/quiz.py --week 2`
