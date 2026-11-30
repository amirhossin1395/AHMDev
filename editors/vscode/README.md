# AHMDev Language Support for Visual Studio Code

Persian and English language support for **AHMDev** source files (`.AHMDev`).

> The extension source and automated VSIX packaging are maintained here. Marketplace availability begins only after the publisher account and Trusted Publishing policy have been configured and the first publish workflow succeeds.

## Features

- Automatic language detection for `.AHMDev` files
- Syntax highlighting for Persian and English keywords
- Highlighting for strings, escape sequences, comments, numbers, constants, operators and punctuation
- Highlighting for function declarations, function calls and built-in functions
- Bracket matching, auto-closing and surrounding pairs
- Indentation rules for brace-delimited blocks
- Bilingual snippets for common program structures

## Install from source

1. Clone the repository:
   ```bash
   git clone https://github.com/amirhossin1395/AHMDev.git
   ```
2. Open the `editors/vscode` directory in Visual Studio Code.
3. Press `F5` to open an Extension Development Host.
4. Open or create a file ending in `.AHMDev`.

## Build a VSIX package

Requirements: Node.js 20+ and npm.

```bash
cd editors/vscode
npx --yes @vscode/vsce package
```

The generated `.vsix` file can be installed from the VS Code command palette:

1. Run **Extensions: Install from VSIX...**
2. Select the generated `ahmdev-language-1.0.2.vsix` file.

Alternatively:

```bash
code --install-extension ahmdev-language-1.0.2.vsix
```

## Snippets

| Prefix | Inserts |
|---|---|
| `ahm-main-en` | English hello-world program |
| `ahm-main-fa` | برنامهٔ سلام فارسی |
| `ahm-fn` | Function declaration |
| `ahm-if` | if/else block |
| `ahm-for` | for/in loop |
| `ahm-while` | while loop |
| `ahm-array` | Array literal |
| `ahm-dict` | Dictionary literal |

## Publish to Visual Studio Marketplace

The extension manifest currently uses publisher ID `ahmdev`. A Marketplace publisher with this exact ID must exist before publishing.

1. Sign in at [Visual Studio Marketplace publisher management](https://marketplace.visualstudio.com/manage).
2. Create the publisher with ID `ahmdev` if it is available. Publisher IDs are permanent, so check the spelling carefully.
3. Open the publisher's **Trusted Publishing** settings.
4. Create a policy with:
   - Repository owner: `amirhossin1395`
   - Repository: `AHMDev`
   - Workflow: `vscode-extension.yml`
   - Environment: leave empty
5. Run the **Package and publish VS Code extension** workflow manually with `publish_marketplace` enabled, or push a `vscode-v*` tag after the workflow is configured.

The workflow uses GitHub Actions OIDC and `vsce publish --oidc`; it does not store a long-lived Marketplace token in the repository. Marketplace publishing is not possible until the publisher and Trusted Publishing policy exist.

## Development checks

```bash
node -e "JSON.parse(require('fs').readFileSync('package.json', 'utf8'))"
node -e "JSON.parse(require('fs').readFileSync('language-configuration.json', 'utf8'))"
node -e "JSON.parse(require('fs').readFileSync('syntaxes/ahmdev.tmLanguage.json', 'utf8'))"
node -e "JSON.parse(require('fs').readFileSync('snippets/ahmdev.json', 'utf8'))"
npx --yes @vscode/vsce ls
```

## Links

- [AHMDev repository](https://github.com/amirhossin1395/AHMDev)
- [Persian language reference](../../1.00/docs/LANGUAGE_FA.md)
- [English language reference](../../1.00/docs/LANGUAGE_EN.md)
- [Issue tracker](https://github.com/amirhossin1395/AHMDev/issues)

## License

MIT. See [LICENSE](LICENSE).
