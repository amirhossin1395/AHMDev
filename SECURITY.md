# Security Policy

## Supported versions
Security fixes are currently intended for the latest development version on the main branch.

## Reporting a vulnerability
Do not publish exploit details in a public issue. Contact the repository maintainer privately through GitHub's security advisory feature, if enabled, or request a private reporting channel.

## Runtime safety notes
AHMDev 0.2 is an educational/development interpreter, not a hardened sandbox. Its step and call-depth limits reduce some accidental runaway programs but do not provide operating-system isolation, memory quotas, or protection against every denial-of-service input. Do not execute untrusted programs on sensitive machines. Run untrusted code inside a disposable OS-level container or virtual machine with restricted permissions and resources.
