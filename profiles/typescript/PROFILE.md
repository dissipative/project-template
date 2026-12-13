# typescript profile

1. Bootstrap your app with Node 24 and npm. Install Dev tools and commit the npm lockfile.
   `npm install -D typescript eslint @eslint/js typescript-eslint prettier vitest @vitest/coverage-v8`
2. Configure tsconfig for your app. Add these npm scripts: `format:check` → `prettier --check src`, `lint` → `eslint src`, `typecheck` → `tsc --noEmit`, `test:coverage` → `vitest run --coverage`. If your source lives outside `src/`, change the script paths.
3. Add a real test, then run `make check`. The included ESLint config caps function complexity at 16; Vitest reports coverage without a minimum. CI installs from the real lockfile using `npm ci`.

Local tool output is the source of truth. Start with a useful baseline before adding a coverage floor.
