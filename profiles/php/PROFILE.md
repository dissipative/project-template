# php profile

1. Initialize your Composer project for PHP 8.3, map your namespace to `src/` via PSR-4, and run `composer require --dev phpunit/phpunit:^12 squizlabs/php_codesniffer:^3`. Commit both Composer files.
2. Use `src/` for code and `tests/` for tests; adjust the included XML files if your framework uses other paths. Enable Xdebug or PCOV locally for coverage (CI uses Xdebug).
3. Run `make check`. PHPCS checks PSR-12 and rejects function complexity above 16; PHPUnit prints coverage without a minimum.

Local tool output is the source of truth. Start with a useful baseline before adding a coverage floor.
