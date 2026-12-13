# go profile

1. Initialize your module with `go mod init <module-path>` using Go 1.24 or newer. Add production code and a test. Commit `go.mod` and `go.sum` when present.
2. Run `make check`. It checks formatting, vet, race-enabled tests, coverage and maximum function complexity (16). Coverage is reported, not gated. `make coverage` repeats the test/coverage step.

Local tool output is the source of truth. Start with a useful baseline before adding a coverage floor.
