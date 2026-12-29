#!/usr/bin/env python3
"""Hash verifier: checks files against a SHA256SUMS file (lines '<hex>  <name>').
Usage: verify_hashes.py <SHA256SUMS> <dir>   -> exit 0 if all match, 1 otherwise."""
import hashlib, os, sys


def main():
    sums, d = sys.argv[1], sys.argv[2]
    bad = 0
    for line in open(sums):
        h, name = line.rstrip('\n').split('  ', 1)
        p = os.path.join(d, name)
        got = hashlib.sha256(open(p, 'rb').read()).hexdigest() if os.path.exists(p) else 'MISSING'
        if got != h:
            print('REJECT %s' % name)
            bad += 1
    print('verify_hashes: %s' % ('OK' if bad == 0 else 'REJECTED (%d)' % bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
