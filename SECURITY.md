# Security

Most of this repository is documents. The parts that run are the code samples in `examples/`, the maintenance scripts in `scripts/`, and the workflows in `.github/workflows/`.

## Reporting a vulnerability

If you find a security problem in any of those, report it privately through GitHub: open the repository's **Security** tab and choose **Report a vulnerability**. Do not open a public issue for it.

Say which file is affected, what an attacker could do, and how to reproduce it. The report is seen only by the maintainers until a fix is published.

## What is in scope

- A sample or script that can be made to run commands, read files, or write files it should not, given input such as a diff, a rules file, or a pull request description.
- A workflow that grants more permissions than it needs, or that runs untrusted code with access to secrets.
- A dependency of a sample with a known vulnerability.

## What is not

The samples are illustrations to copy and adapt, not a supported product. Once you have copied one into your own repository, it is your code to maintain. Problems in the documents themselves, such as a wrong claim or a broken link, are ordinary issues or pull requests; see [CONTRIBUTING.md](CONTRIBUTING.md).
