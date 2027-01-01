# Nestrova HTML Form Count Check

A lightweight static CI check for HTML form-count regressions. Compare two UTF-8 HTML files before merging a change.

## Quick start

```yaml
- uses: davshin000-creator/nestrova-html-form-count-check@v0.1.0
  with:
    baseline: baseline.html
    candidate: candidate.html
```

The example assumes the released v0.1.0 tag is available. Check out your repository first. Both paths must be inside the workspace; files are limited to 2 MB each. The checker uses Python 3 and the standard library, with no third-party Python dependencies or network calls. Tested on GitHub-hosted Linux.

## Results

- Exit 0: compared counts match.
- Exit 1: compared counts differ.
- Exit 2: invalid input.

## Scope

This is a limited, static count check, not a functional form test. It does not establish visual equivalence, field identity, accessibility, JavaScript behavior, successful submissions, or backend reliability. Use it alongside functional tests. The QA workflow uses synthetic HTML fixtures only.

Maintained by Nestrova. Report reproducible issues through this repository. Do not attach private HTML or credentials.
