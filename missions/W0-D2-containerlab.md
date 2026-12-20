# 🎯 Week 0 · Day 2 · Install the real lab (Containerlab)

**Goal:** real routers (FRR, free) run on your PC. Same commands as Cisco, almost.

**Where:** everything today happens in the **Ubuntu** window.

---

## 1. Install Docker (runs the routers)

Copy, paste, press Enter. One block at a time.

```
curl -fsSL https://get.docker.com | sudo sh
```

```
sudo usermod -aG docker $USER
```

- [ ] Close Ubuntu. Open it again.

## 2. Install Containerlab (draws the network)

```
bash -c "$(curl -sL https://get.containerlab.dev)"
```

## 3. Get this kit inside Ubuntu

```
cp -r /mnt/c/jobs/network-automation-lab ~/lab && cd ~/lab
```

## 4. Check it

```
docker run --rm hello-world
containerlab version
```

✅ You see `Hello from Docker!` and a version number? **Done.**

---

## 🎬 Video: Jeremy's IT Lab **Day 2 (OSI model)** + **Day 3 (TCP/IP)**

## ⌨️ Practice (10 min)

```
python3 tools/subnet.py
```

Just play. Wrong answers are fine. It shows you the right one.

➡️ Next: `W0-D3-first-routers.md`
