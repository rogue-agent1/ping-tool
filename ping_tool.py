#!/usr/bin/env python3
"""Connectivity checker — TCP connect ping (no raw ICMP needed)."""
import sys, socket, time
def tcp_ping(host, port=443, count=4, timeout=2):
    results = []
    for _ in range(count):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM); s.settimeout(timeout)
        start = time.time()
        try: s.connect((host, port)); ms = (time.time()-start)*1000; results.append(ms)
        except: results.append(None)
        finally: s.close()
        time.sleep(0.5)
    return results
def cli():
    if len(sys.argv) < 2: print("Usage: ping_tool <host> [port] [count]"); sys.exit(1)
    host = sys.argv[1]; port = int(sys.argv[2]) if len(sys.argv)>2 else 443
    count = int(sys.argv[3]) if len(sys.argv)>3 else 4
    print(f"  TCP ping {host}:{port}")
    results = tcp_ping(host, port, count)
    for i, r in enumerate(results):
        print(f"  {i+1}: {'%.1fms' % r if r else 'timeout'}")
    ok = [r for r in results if r]
    if ok: print(f"  min/avg/max = {min(ok):.1f}/{sum(ok)/len(ok):.1f}/{max(ok):.1f} ms  ({len(ok)}/{count} ok)")
if __name__ == "__main__": cli()
