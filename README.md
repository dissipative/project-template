# Project Template

A generator for new repositories. It copies a shared base and one language profile into a new directory. The generator needs Python 3.9 or newer and uses only the standard library.

## Quick start

```sh
git clone https://github.com/dissipative/project-template.git
python3 project-template/setup.py my-app --profile go --dry-run
python3 project-template/setup.py my-app --profile go
```

- `--profile` is `go`, `python`, `typescript`, `php`, or `none`.
- `--name "My App"` sets the project name in the generated README. The default is the directory name.
- `--dry-run` prints the file list and writes nothing.

The destination is relative to your current directory. Its parent directory must exist. The destination must be new or empty, and it must not be a symlink. The generator does not edit existing repositories. It makes no network calls, installs no dependencies and does not run Git.

`--dry-run` does not check the destination. A real run can fail on a destination that the dry run accepts.

## What a new project gets

From `base/`, for every profile:

- `README.md` with the project name.
- `AGENTS.md` with instructions for coding agents.
- `tasks/` with a task workflow, described in `tasks/README.md`:
  - `TEMPLATE.md` for a specification: goal, scope, plan, criteria that pass or fail without a person.
  - `REPORT-TEMPLATE.md` for a separate report that another agent can review.
  - `todo/`, `in-progress/` and `done/` folders. The folder gives the status of a task.
- `.editorconfig` and `.gitignore`.

From the selected profile:

- `Makefile` with `make check`: format, lint, tests with coverage, and a function complexity limit.
- `.github/workflows/quality.yml`, which runs the same `make check`.
- `PROFILE.md` with setup steps, and linter configuration where the tool needs a file.

The `none` profile gives only the base, with no Makefile and no CI.

## Next steps in a new project

1. Read `PROFILE.md` and set up the toolchain.
2. Add the application code and its first real test.
3. Run `make check`.
4. Choose a license for the new project.

Do not turn on branch protection before the first real checks pass in CI.

## Add a language

1. Add a directory under `profiles/`.
2. Add `PROFILE.md` with the setup steps. The generator lists only profiles that have this file.
3. Add the profile files. A profile file must not have the same path as a file in `base/`.
4. Put profile lines for `.gitignore` in `.gitignore-profile`. The generator adds them to the end of `.gitignore`.

Keep language-specific configuration in the profile, not in `base/`.

## Test the generator

```sh
python3 -m unittest discover -s tests -v
```

CI runs the same command on Python 3.9 and the latest Python 3.

## Contribute

1. Open an issue before a large change.
2. Keep each change small, with a test in `tests/` for new generator behavior.
3. Run the generator tests before you open a pull request.

## License

[MIT](LICENSE). The license covers this repository. A generated project gets no license file. Choose one for each new project.
