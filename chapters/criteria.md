# Criteria quick reference

This original study aid groups common criteria by the kind of evidence they gather. In each case start with a model, derive requirements, and then identify inputs and an oracle. Consult the textbook's back matter for its complete criteria list.

| Model | What one test must demonstrate | What this can miss |
| --- | --- | --- |
| Input classes | Exercise a representative value from a chosen class or a feasible class combination. | A poor partition groups two distinct behaviors, such as zero and negative mass. |
| Flow graph | Visit a node, traverse an edge, or tour a required path. | A faulty result that follows the right route, or a data definition overwritten before use. |
| Definition-use graph | Reach the chosen use from the chosen definition without an intervening redefinition. | The wrong numeric value at the use. |
| Boolean decision | Produce both outcomes, exercise individual clauses, or pair cases to show independent effect. | Boundary mistakes inside a clause whose abstract truth values look complete. |
| Grammar | Produce a sentence that uses a production or other selected syntactic element. | Semantic constraints not represented by the grammar. |
| Mutated implementation or model | Distinguish the original and altered behavior with an observable outcome. | Faults unlike the mutation operators, and mutants equivalent under the stated semantics. |

## Choose a criterion before choosing inputs

For a parcel-label decision, partition grams into below range, accepted range, and above range. The two Boolean channel flags can be covered by cases in which changing one flag flips eligibility while the other stays false. Then test the boundary itself: having all three abstract clauses independently control the result does not guarantee a test at zero grams.

## Worked check

A suite hits every branch and reports a 100% pass rate. Can a mutated predicate survive? Yes. The suite may never visit the inputs that alter the result, or its oracle may not observe the effect. Add an assertion for the missing result or trace before designing more inputs.

[Try the Python lab](../examples/python/coverage_lab.py) · [Try the Rust lab](../examples/rust/src/main.rs)
