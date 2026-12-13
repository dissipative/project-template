.PHONY: check lint test coverage
check: lint test
lint:
	vendor/bin/phpcs --standard=phpcs.xml src tests
test:
	XDEBUG_MODE=coverage vendor/bin/phpunit --coverage-text
coverage: test
