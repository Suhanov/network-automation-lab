"""Lab checker: tells you in green/red if your lab works.

Usage (in Ubuntu, with the lab running):
    python3 tools/check.py ospf
"""
import json
import subprocess
import sys

GREEN, RED, YEL, END = "\033[92m", "\033[91m", "\033[93m", "\033[0m"
ROUTERS = ["r1", "r2", "r3", "r4"]
LOOPBACKS = {"r1": "1.1.1.1", "r2": "2.2.2.2", "r3": "3.3.3.3", "r4": "4.4.4.4"}


def vtysh(router: str, cmd: str) -> str:
    res = subprocess.run(["docker", "exec", f"clab-ospf-{router}", "vtysh", "-c", cmd],
                         capture_output=True, text=True, timeout=30)
    return res.stdout


def ok(msg: str) -> None:
    print(f"  {GREEN}✅ {msg}{END}")


def bad(msg: str, hint: str) -> None:
    print(f"  {RED}❌ {msg}{END}\n     {YEL}💡 {hint}{END}")


def check_ospf() -> int:
    score = 0
    total = 0
    print("\n🔎 1. Is every router running? ")
    for r in ROUTERS:
        total += 1
        try:
            if "hostname" in vtysh(r, "show running-config"):
                ok(f"{r} is up")
                score += 1
            else:
                bad(f"{r} does not answer", "Start the lab: sudo containerlab deploy")
        except (OSError, subprocess.TimeoutExpired):
            bad(f"{r} does not answer", "Is Docker running? Is the lab deployed?")

    print("\n🔎 2. Does every router have 2 OSPF neighbours in state Full?")
    for r in ROUTERS:
        total += 1
        try:
            data = json.loads(vtysh(r, "show ip ospf neighbor json") or "{}")
        except ValueError:
            data = {}
        neigh = data.get("neighbors", {})
        full = sum(1 for lst in neigh.values() for n in lst
                   if "Full" in str(n.get("converged", n.get("nbrState", ""))))
        if full >= 2:
            ok(f"{r}: {full} neighbours Full")
            score += 1
        else:
            bad(f"{r}: {full} neighbours Full (need 2)",
                "On the router: configure terminal → router ospf → network <link> area 0. "
                "Check with: show ip ospf interface")

    print("\n🔎 3. Can r1 reach every loopback?")
    for r, ip in LOOPBACKS.items():
        if r == "r1":
            continue
        total += 1
        res = subprocess.run(["docker", "exec", "clab-ospf-r1", "ping", "-c", "2", "-W", "1", ip],
                             capture_output=True, text=True)
        if res.returncode == 0:
            ok(f"r1 → {ip} ({r}) answers")
            score += 1
        else:
            bad(f"r1 → {ip} ({r}) no answer",
                f"Is the loopback of {r} in OSPF? On r1: show ip route {ip}")

    print(f"\n🏁 Score: {score}/{total}")
    if score == total:
        print(f"{GREEN}🎉 Mission complete! Save it: git add -A && git commit -m 'OSPF works'{END}\n")
    return 0 if score == total else 1


if __name__ == "__main__":
    labs = {"ospf": check_ospf}
    if len(sys.argv) != 2 or sys.argv[1] not in labs:
        print("Usage: python3 tools/check.py ospf")
        sys.exit(2)
    sys.exit(labs[sys.argv[1]]())
