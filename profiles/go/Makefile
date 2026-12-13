.PHONY: check lint test coverage complexity
check: lint test complexity
lint:
	@bad="$$(gofmt -l .)"; test -z "$$bad" || (printf '%s\n' "$$bad"; exit 1)
	go vet ./...
test:
	go test -race -coverprofile=coverage.out ./...
	go tool cover -func=coverage.out
coverage: test
complexity:
	go run github.com/fzipp/gocyclo/cmd/gocyclo@v0.6.0 -over 16 .
