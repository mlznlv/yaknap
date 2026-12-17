# Contributing to Yaknap

Yaknap is in the design stage. Concrete use cases, architecture feedback and focused contributions are welcome.

## Changes

Describe the problem, expected result and evidence. Check existing issues and the [roadmap](docs/roadmap.md). Discuss consequential changes to architecture, public contracts or security before implementation.

Keep pull requests scoped, readable and in English. Follow the [architecture](docs/architecture.md) and [dependency policy](docs/dependencies.md). Provide observed verification at the relevant revision; add regression and contract tests when behavior changes. State limitations rather than claiming checks that were not run.

Contributors may choose their own development tools. AI-assisted contributions have the same correctness, licensing and security requirements. Do not publish private configuration, credentials or sensitive source material. Submitting work does not itself authorize use of an operator's resources.

Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md).

## Commits and branches

- Write commit subjects as [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/):
  `<type>[(<scope>)][!]: <description>`, in English and the imperative mood, without a trailing
  period, at most 72 characters. Use `feat`, `fix`, `docs`, `refactor`, `perf`, `test`, `build`,
  `ci`, `chore`, `style` or `revert`. Mark a breaking change with `!` and a `BREAKING CHANGE:`
  footer.
- Name a branch `<type>/<short-kebab-description>` with the same types, for example
  `fix/quota-reset-parsing`.
- Title a pull request like a commit subject: a squash merge turns the title into the commit.
- Leave out every trace of the AI tools used: no `Co-Authored-By` trailer, author or
  "Generated with" line that names a model or an assistant, in commits or pull requests.
- Delete a branch once its pull request is merged. Never rewrite history that is already on the
  default branch.
