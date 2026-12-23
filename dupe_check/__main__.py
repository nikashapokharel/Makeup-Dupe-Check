import sys
from pathlib import Path

from dupe_check.distance import shade_distance
from dupe_check.stash import closest_shade
from dupe_check.verdict import verdict

def main():
    if len(sys.argv) != 2:     # no color typed
        print('Usage: python -m dupe_check "#C4627A"')
        return                 # stop here

    new_hex = sys.argv[1]
    stash = Path("my_stash.txt").read_text().split()

    nearest_match = closest_shade(new_hex, stash)
    shade_difference = shade_distance(new_hex, nearest_match)
    shade_verdict = verdict(shade_difference)
    print(f"Closest you own: {nearest_match} ({shade_verdict})")


main()