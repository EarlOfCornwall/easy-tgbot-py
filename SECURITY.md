# Security Policy

## Reporting a Vulnerability

We take the security of easy-tgbot seriously. If you believe you've found a security vulnerability in easy-tgbot, please follow these steps to report it responsibly.

## Supported Versions

We currently support the following versions with security updates:

| Version | Status | |
|---------|--------|-----|
| 0.1.x   | ✅     | Current |
| < 0.1.0 | ❌     | Unsupported |

## Reporting Vulnerabilities

### How to Report

To report a security vulnerability, please follow these steps:

1. **Do not disclose the vulnerability publicly** until it has been addressed
2. **Email security@earl-of-cornwall.github.io** with the following information:
   - A detailed description of the vulnerability
   - Steps to reproduce the issue
   - Potential impact of the vulnerability
   - Any mitigating factors or workarounds
   - Your affiliation (if any)
   - Your PGP key fingerprint (optional, for encrypted communication)

### What to Include in Your Report

Please include as much of the following information as possible:

- **Description**: Clear and concise description of the vulnerability
- **Affected versions**: Which versions of easy-tgbot are affected
- **Reproduction steps**: Step-by-step instructions to reproduce the issue
- **Expected behavior**: What should happen under normal circumstances
- **Actual behavior**: What happens with the vulnerability
- **Impact**: What are the potential consequences of this vulnerability
- **Proof of concept**: Code or commands that demonstrate the vulnerability
- **Suggested fix**: If you have ideas for addressing the issue

### Response Time

We strive to:

- **Acknowledge receipt**: Within 24 hours
- **Provide an initial assessment**: Within 3 business days
- **Resolve the issue**: Within 14 business days (depending on complexity)
- **Coordinate disclosure**: As appropriate with the reporter

## Security Scope

The following components are within the scope of our security policy:

- easy-tgbot core functionality
- Template generation system
- CLI and TUI interfaces
- Package dependencies (direct and transitive)
- Documentation and examples

The following are generally out of scope:

- Third-party integrations (unless they're part of easy-tgbot)
- User-generated content in templates
- Bot-specific security (handled by aiogram)
- Operating system or infrastructure issues

## Security Best Practices

### For Users

1. **Keep easy-tgbot updated**: Always use the latest version
2. **Verify templates**: Review generated code before deployment
3. **Use secure dependencies**: Keep your bot dependencies updated
4. **Environment variables**: Store sensitive information in `.env` files
5. **Network security**: Use proper firewall rules and network segmentation

### For Developers

1. **Input validation**: Validate all user inputs
2. **Secure coding**: Follow Python security best practices
3. **Dependency scanning**: Regularly scan for vulnerable dependencies
4. **Testing**: Include security tests in your test suite
5. **Documentation**: Document security considerations in your code

### For Template Authors

1. **Safe template rendering**: Ensure Jinja2 templates are safe
2. **Path validation**: Prevent directory traversal attacks
3. **Dependency management**: Use pinned versions for security
4. **Secret management**: Don't include secrets in templates
5. **Documentation**: Document security requirements

## Common Security Issues

### Template Injection

- **Risk**: Malicious template content
- **Mitigation**: Validate template content and use safe rendering

### Path Traversal

- **Risk**: Access to sensitive files outside project directory
- **Mitigation**: Validate and sanitize all file paths

### Command Injection

- **Risk**: Execution of arbitrary commands
- **Mitigation**: Use safe APIs and validate all inputs

### Dependency Vulnerabilities

- **Risk**: Security issues in third-party packages
- **Mitigation**: Regular dependency scanning and updates

### Information Disclosure

- **Risk**: Exposure of sensitive information
- **Mitigation**: Proper error handling and input validation

## Security Tools

We use the following tools to maintain security:

- **Bandit**: Python security linter
- **Safety**: Dependency vulnerability scanner
- **Trivy**: Container vulnerability scanner
- **GitHub Dependabot**: Automated dependency updates

## Disclosure Policy

### Private Disclosure

We prefer private disclosure of security vulnerabilities. This allows us to:

- Fix the issue before public disclosure
- Coordinate the release of security updates
- Minimize potential impact on users

### Public Disclosure

After a fix has been released and users have had time to update, we will:

- Credit the researcher in our security advisory
- Publish a detailed write-up of the vulnerability
- Provide migration guides if needed

### Timeline

- **Initial report**: Day 0
- **Fix development**: Days 1-7
- **Testing and validation**: Days 7-10
- **Release preparation**: Days 10-12
- **Public disclosure**: Day 14

## Security Contacts

- **Primary contact**: security@earl-of-cornwall.github.io
- **PGP key**: Available upon request
- **Response time**: 24-48 hours

## Additional Resources

- [Python Security Best Practices](https://docs.python.org/3/tutorial/security.html)
- [aiogram Security Guidelines](https://docs.aiogram.dev/en/latest/security/)
- [OWASP Python Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Python_Security_Cheat_Sheet.html)
- [GitHub Security](https://security.github.com/)

## Thank You

We appreciate your efforts to make easy-tgbot more secure. Your responsible disclosure helps us maintain the security and reliability of our project.