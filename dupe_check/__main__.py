import sys
from pathlib import Path

from dupe_check.distance import shade_distance
from dupe_check.stash import closest_shade
from dupe_check.verdict import verdict

def main():
    new_hex = sys.argv[1]   # the color typed
    stash = Path("my_stash.txt").read_text().split()

    # 1. find the closest shade
    nearest_match = closest_shade(new_hex, stash)
    # 2. get the distance between it and new_hex
    shade_difference = shade_distance(new_hex, nearest_match)
    # 3. get the verdict for that distance
    shade_verdict = verdict(shade_difference)
    # 4. print: Closest you own: #B42C1A (similar)
    print(f"Closest you own: {nearest_match} ({shade_verdict})")


main()