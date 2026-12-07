"""Coverage of a benign parcel-label decision; no external dependencies."""
from itertools import product

Case = tuple[int, bool, bool]  # grams, staffed desk, reusable tote

def eligible(grams: int, staffed: bool, tote: bool) -> bool:
    return 0 < grams <= 5000 and (staffed or tote)

# Independent data-form oracle: these are the three accepted channel pairs.
CHANNELS = {(True, False), (False, True), (True, True)}

def oracle(grams: int, staffed: bool, tote: bool) -> bool:
    permitted_masses = range(1, 5001)
    return grams in permitted_masses and (staffed, tote) in CHANNELS

def restricted_pairs(cases: tuple[Case, ...]) -> set[int]:
    """Which abstract conditions independently change the result?"""
    def clauses(case: Case) -> tuple[bool, bool, bool]:
        grams, staffed, tote = case
        return 0 < grams <= 5000, staffed, tote
    return {idx for a, b in product(cases, repeat=2)
            if eligible(*a) != eligible(*b)
            and len(diff := [i for i, (x, y) in
                             enumerate(zip(clauses(a), clauses(b))) if x != y]) == 1
            for idx in diff}

def tightened(grams: int, staffed: bool, tote: bool) -> bool:
    return 0 < grams < 5000 and (staffed or tote)

def no_floor(grams: int, staffed: bool, tote: bool) -> bool:
    return grams <= 5000 and (staffed or tote)

def both_channels(grams: int, staffed: bool, tote: bool) -> bool:
    return 0 < grams <= 5000 and staffed and tote

def verify() -> None:
    grid = list(product(range(-2, 5004), (False, True), (False, True)))
    assert all(eligible(*case) == oracle(*case) for case in grid)

    # The inclusive ceiling, staffed-only, no-channel, and tote-only cases.
    focused = ((5000, True, False), (5001, True, False),
               (5000, False, False), (5000, False, True))
    assert restricted_pairs(focused) == {0, 1, 2}
    assert restricted_pairs(((1, True, False), (1, False, False))) == {1}

    # Declining the mass of an accepted parcel by z grams is safe if it
    # remains positive and neither channel changes.
    relations = 0
    for grams, staffed, tote in grid:
        if eligible(grams, staffed, tote) and grams > 1:
            assert eligible(grams - 1, staffed, tote)
            relations += 1

    def differences(suite):
        return [sum(program(*case) != oracle(*case) for case in suite)
                for program in (tightened, no_floor, both_channels)]

    assert differences(focused) == [2, 0, 2]  # all clause goals, one survivor
    assert differences(focused + ((0, True, False),)) == [2, 1, 2]
    assert differences(grid) == [3, 9, 10000]
    print(f"{len(grid)} oracle comparisons; {relations} metamorphic checks; "
          "3 independent clauses; 3 mutants killed after adding zero grams")

if __name__ == "__main__":
    verify()
