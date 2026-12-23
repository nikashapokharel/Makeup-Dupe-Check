from dupe_check.distance import shade_distance

def closest_shade(new_hex, stash):
    """Return the hex code in stash(what I already own) that looks most like this new shade we are trying to buy."""
    best_shade = None
    best_score = float("inf") 

    for owned in stash:                # look at each one you own
        score = shade_distance(new_hex, owned)
        if score < best_score:         # closer than the best so far
            best_shade = owned
            best_score = score

    return best_shade
