# Introduction to Software Testing: study companion

Original college-level notes for *Introduction to Software Testing*, second edition, by Paul Ammann and Jeff Offutt (Cambridge University Press, December 2016, ISBN 9781107172012). All 14 chapters follow the publisher’s order and cover its 130 numbered sections and subsections. Topic wording, examples, diagrams and study checks are independent; no book exercises or implementations are reproduced.

## Read and search

Run `python3 -m http.server 8000` from the repository root and open [the local reader](http://localhost:8000). Markdown, sanitization and syntax highlighting use pinned CDN libraries; the chapters also read directly on GitHub. This private guide does not assume a Pages deployment.

## Python and Rust lab: coverage is not detection

```sh
python3 examples/python/coverage_lab.py
cargo test --manifest-path examples/rust/Cargo.toml -- --nocapture
cargo run --manifest-path examples/rust/Cargo.toml
```

A parcel-label rule accepts masses from 1 through 5,000 grams when at least one of two handling channels is available. The paired lab checks 20,024 input tuples against a direct oracle and 14,997 nearby-mass relations. A small suite proves independent effect for all three abstract clauses but still misses the missing-lower-bound mutant. Adding a zero-gram case distinguishes all three illustrative mutants. The finite check does not prove correctness outside the modeled domain.

## Sources and use

- [Cambridge edition record](https://www.cambridge.org/highereducation/books/introduction-to-software-testing/95E57CCADEA697EC8594F03729F47311)
- [Cambridge print table of contents](https://assets.cambridge.org/97811071/72012/toc/9781107172012_toc.pdf)
- [Authors’ second-edition teaching resources](https://www.albany.edu/faculty/offutt/softwaretest/)

This is an unofficial companion. The repository license applies to the original notes, examples, and reader, not the textbook or its publisher’s materials.

## Chapter index

### Foundations

- [01 · Why Do We Test Software?](chapters/01.md)
- [02 · Model-Driven Test Design](chapters/02.md)
- [03 · Test Automation](chapters/03.md)
- [04 · Putting Testing First](chapters/04.md)
- [05 · Criteria-Based Test Design](chapters/05.md)

### Coverage Criteria

- [06 · Input Space Partitioning](chapters/06.md)
- [07 · Graph Coverage](chapters/07.md)
- [08 · Logic Coverage](chapters/08.md)
- [09 · Syntax-Based Testing](chapters/09.md)

### Testing in Practice

- [10 · Managing the Test Process](chapters/10.md)
- [11 · Writing Test Plans](chapters/11.md)
- [12 · Test Implementation](chapters/12.md)
- [13 · Regression Testing for Evolving Software](chapters/13.md)
- [14 · Writing Effective Test Oracles](chapters/14.md)

### Reference

- [Criteria quick reference](chapters/criteria.md)
