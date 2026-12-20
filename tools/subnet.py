"""Subnetting trainer. 10 minutes a day until it's automatic.

    python tools/subnet.py          calm mode (no clock)
    python tools/subnet.py --timed  exam mode (clock on)

Works on Windows and Ubuntu. No installs needed.
"""
import ipaddress
import random
import sys
import time

QUESTIONS = [
    ("network", "Network address of {ip}/{p}?"),
    ("broadcast", "Broadcast address of {ip}/{p}?"),
    ("hosts", "How many usable hosts in a /{p}?"),
    ("mask", "Subnet mask of /{p}?"),
    ("first", "First usable host of {ip}/{p}?"),
]


def make_question():
    p = random.choice([24, 25, 26, 27, 28, 29, 30, 23, 22, 20])
    ip = ipaddress.IPv4Address(random.choice([
        random.randint(0x0A000000, 0x0AFFFFFF),    # 10.x
        random.randint(0xAC100000, 0xAC1FFFFF),    # 172.16-31.x
        random.randint(0xC0A80000, 0xC0A8FFFF),    # 192.168.x
    ]))
    net = ipaddress.IPv4Network(f"{ip}/{p}", strict=False)
    kind, text = random.choice(QUESTIONS)
    answer = {
        "network": str(net.network_address),
        "broadcast": str(net.broadcast_address),
        "hosts": str(net.num_addresses - 2),
        "mask": str(net.netmask),
        "first": str(net.network_address + 1),
    }[kind]
    tip = (f"block size = {net.num_addresses} → {net.network_address} … {net.broadcast_address}"
           f"  (mask {net.netmask})")
    return text.format(ip=ip, p=p), answer, tip


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # emojis on Windows consoles
    timed = "--timed" in sys.argv
    print("🧮 Subnetting trainer. Type 'q' to stop.\n")
    right = total = 0
    start = time.time()
    while True:
        q, answer, tip = make_question()
        t0 = time.time()
        reply = input(f"❓ {q}  ").strip()
        if reply.lower() == "q":
            break
        total += 1
        secs = time.time() - t0
        if reply == answer:
            right += 1
            print(f"   ✅ yes!" + (f"  ({secs:.0f}s)" if timed else ""))
        else:
            print(f"   ❌ answer: {answer}\n   💡 {tip}")
        print()
    if total:
        mins = (time.time() - start) / 60
        print(f"\n🏁 {right}/{total} right in {mins:.0f} min. Write it in notes/diary.md")


if __name__ == "__main__":
    main()
