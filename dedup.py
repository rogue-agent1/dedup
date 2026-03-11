#!/usr/bin/env python3
"""dedup - Deduplicate sorted/unsorted input. Zero deps."""
import sys
def main():
    seen=set();count=dupes=0
    for line in sys.stdin:
        count+=1;l=line.rstrip()
        if l in seen:dupes+=1;continue
        seen.add(l);print(l)
    sys.stderr.write(f'{count} lines, {dupes} duplicates removed, {len(seen)} unique\n')
if __name__=='__main__':main()
