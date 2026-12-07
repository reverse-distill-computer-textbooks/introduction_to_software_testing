//! Compare coverage, a finite oracle, and mutation checks on parcel acceptance.
type Case = (i32, bool, bool);

fn eligible((grams, desk, tote): Case) -> bool {
    grams > 0 && grams <= 5000 && (desk || tote)
}

fn oracle((grams, desk, tote): Case) -> bool {
    let allowed = [(true, true), (true, false), (false, true)];
    (1..=5000).contains(&grams) && allowed.contains(&(desk, tote))
}

fn clause_mask(cases: &[Case]) -> u8 {
    let abstract_case = |(g, d, t): Case| [(1..=5000).contains(&g), d, t];
    let mut found = 0;
    for &left in cases {
        for &right in cases {
            if eligible(left) == eligible(right) {
                continue;
            }
            let a = abstract_case(left);
            let b = abstract_case(right);
            let changes = (0..3).fold(0u8, |bits, i| {
                bits | (u8::from(a[i] != b[i]) << i)
            });
            if changes.count_ones() == 1 {
                found |= changes;
            }
        }
    }
    found
}

fn differences(cases: &[Case]) -> [usize; 3] {
    let mut counts = [0; 3];
    for &(g, d, t) in cases {
        let outputs = [
            g > 0 && g < 5000 && (d || t),
            g <= 5000 && (d || t),
            (1..=5000).contains(&g) && d && t,
        ];
        let expected = oracle((g, d, t));
        for (count, result) in counts.iter_mut().zip(outputs) {
            *count += usize::from(result != expected);
        }
    }
    counts
}

fn verify() {
    let grid: Vec<_> = (-2..=5003)
        .flat_map(|g| [(g, false, false), (g, false, true), (g, true, false), (g, true, true)])
        .collect();
    let mut relations = 0;
    for &(g, d, t) in &grid {
        assert_eq!(eligible((g, d, t)), oracle((g, d, t)));
        if eligible((g, d, t)) && g > 1 {
            assert!(eligible((g - 1, d, t)));
            relations += 1;
        }
    }
    let mut cases = vec![(5000, true, false), (5001, true, false),
                         (5000, false, false), (5000, false, true)];
    assert_eq!(clause_mask(&cases), 0b111);
    assert_eq!(clause_mask(&[(1, true, false), (1, false, false)]), 0b010);
    assert_eq!(differences(&cases), [2, 0, 2]);
    cases.push((0, true, false));
    assert_eq!(differences(&cases), [2, 1, 2]);
    assert_eq!(differences(&grid), [3, 9, 10000]);
    assert_eq!((grid.len(), relations), (20_024, 14_997));
    println!("{} oracle comparisons; {relations} metamorphic checks; 3 independent clauses; 3 mutants killed after adding zero grams", grid.len());
}

fn main() {
    verify();
}

#[test]
fn checks() {
    verify();
}
