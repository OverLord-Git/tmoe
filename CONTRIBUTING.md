# Contributing to TMOE Modern

We welcome contributions to TMOE Modern! This document provides guidelines for contributing to the project.

## 🚀 Getting Started

### Development Environment

1. **Fork the repository**
   ```bash
   git clone https://github.com/your-username/tmoe-modern.git
   cd tmoe-modern
   ```

2. **Set up development environment**
   ```bash
   # Install in development mode
   pip install -e .
   
   # Install development dependencies
   pip install -r requirements.txt
   pip install pytest black flake8 mypy
   ```

3. **Test your setup**
   ```bash
   python -m pytest tmoe_modern/tests/
   ```

## 📋 Contribution Types

### 🐛 Bug Reports

When reporting bugs, please include:

- **Environment information**: OS, Python version, Termux version
- **Steps to reproduce**: Clear, step-by-step instructions
- **Expected behavior**: What should happen
- **Actual behavior**: What actually happens
- **Logs**: Relevant error messages or logs
- **Screenshots**: If applicable (especially for UI issues)

### ✨ Feature Requests

For feature requests, please provide:

- **Use case**: Why is this feature needed?
- **Proposed solution**: How should it work?
- **Alternatives**: Other ways to achieve the same goal
- **Implementation details**: If you have technical ideas

### 🔧 Code Contributions

#### Areas where we need help:

- **🐛 Bug fixes**: Check our [issue tracker](https://github.com/minimax/tmoe-modern/issues)
- **📱 Mobile UI improvements**: Better touch interface, gestures
- **🐧 Distribution support**: Support for more Linux distributions
- **🌐 Internationalization**: Translations and locale support
- **📚 Documentation**: Guides, examples, API documentation
- **🧪 Testing**: Unit tests, integration tests, performance tests
- **⚡ Performance**: Optimization for low-resource devices

## 🔄 Development Workflow

### 1. Create a Branch

```bash
# Create feature branch
git checkout -b feature/your-feature-name

# Or bug fix branch
git checkout -b fix/issue-number-description
```

### 2. Development Guidelines

#### Code Style

- **Python**: Follow PEP 8, use Black for formatting
- **Naming**: Use descriptive names, follow Python conventions
- **Comments**: Document complex logic, use docstrings
- **Type hints**: Use type hints for function parameters and returns

```python
def create_container(name: str, distro: str, version: Optional[str] = None) -> bool:
    """Create a new container.
    
    Args:
        name: Container name
        distro: Distribution name (ubuntu, debian, etc.)
        version: Distribution version (optional)
    
    Returns:
        True if successful, False otherwise
    """
    pass
```

#### Android/Termux Considerations

- **Memory efficiency**: Be mindful of limited RAM
- **Storage optimization**: Minimize disk usage
- **Battery usage**: Avoid unnecessary background operations
- **Touch interface**: Consider mobile-friendly UI elements
- **Permissions**: Handle Android permission limitations

#### Error Handling

```python
# Good error handling
try:
    result = some_operation()
except SpecificException as e:
    logger.error(f"Operation failed: {e}")
    return False
except Exception as e:
    logger.error(f"Unexpected error: {e}")
    return False
```

### 3. Testing

#### Running Tests

```bash
# Run all tests
python -m pytest

# Run specific test file
python -m pytest tmoe_modern/tests/test_basic.py

# Run with coverage
pytest --cov=tmoe_modern --cov-report=html
```

#### Writing Tests

- **Unit tests**: Test individual functions and classes
- **Integration tests**: Test component interactions
- **Android tests**: Test Android-specific functionality

```python
import unittest
from tmoe_modern.core.container_manager import ContainerManager

class TestContainerManager(unittest.TestCase):
    def setUp(self):
        self.manager = ContainerManager()
    
    def test_container_creation(self):
        # Test implementation
        pass
```

### 4. Documentation

#### Code Documentation

- **Docstrings**: Use Google-style docstrings
- **Type hints**: Include for all public APIs
- **Examples**: Provide usage examples in docstrings

#### User Documentation

- **README**: Keep README.md updated
- **API docs**: Document public APIs
- **Tutorials**: Step-by-step guides for common tasks

### 5. Commit Guidelines

#### Commit Messages

Use conventional commit format:

```
type(scope): description

[optional body]

[optional footer]
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples:**
```
feat(container): add Alpine Linux support

fix(android): resolve touch gesture detection issue

docs(readme): update installation instructions

test(config): add configuration validation tests
```

### 6. Pull Request Process

#### Before Submitting

1. **Test your changes**
   ```bash
   python -m pytest
   black tmoe_modern/
   flake8 tmoe_modern/
   mypy tmoe_modern/
   ```

2. **Update documentation** if needed

3. **Add tests** for new functionality

4. **Update CHANGELOG.md** if applicable

#### Pull Request Description

Include:

- **What**: What changes were made
- **Why**: Why these changes were necessary
- **How**: How the changes work
- **Testing**: How the changes were tested
- **Screenshots**: For UI changes

#### Review Process

- **Automated checks**: CI/CD pipeline must pass
- **Code review**: At least one maintainer review
- **Testing**: Manual testing on Android/Termux if applicable
- **Documentation review**: Check for clarity and completeness

## 🏗️ Architecture Guidelines

### Core Principles

1. **Modularity**: Keep components loosely coupled
2. **Testability**: Write testable code with dependency injection
3. **Performance**: Optimize for mobile/limited resources
4. **Compatibility**: Support multiple Android versions and architectures
5. **Maintainability**: Write clear, documented code

### Component Structure

```
tmoe_modern/
├── core/           # Core business logic
├── ui/             # User interface components
├── config/         # Configuration management
├── scripts/        # Installation and utility scripts
└── tests/          # Test suites
```

### Design Patterns

- **Dependency Injection**: Pass dependencies as parameters
- **Factory Pattern**: For creating containers and configurations
- **Observer Pattern**: For event handling and notifications
- **Command Pattern**: For CLI command implementation

## 🐛 Debugging

### Debug Mode

```bash
# Enable debug logging
tmoe config set logging.level DEBUG

# Run with verbose output
tmoe --verbose container create test-container
```

### Common Issues

#### Android/Termux Specific

- **Permission errors**: Check Termux storage setup
- **Memory issues**: Test on low-memory devices
- **Network problems**: Handle mobile network limitations
- **Touch interface**: Test gesture recognition

#### Development Environment

- **Import errors**: Check Python path and virtual environment
- **Test failures**: Verify test environment setup
- **Build issues**: Check dependencies and Python version

## 📱 Mobile Testing

### Test Devices

Test on various Android devices:

- **Low-end devices**: 2GB RAM, older Android versions
- **Mid-range devices**: 4GB RAM, current Android versions
- **High-end devices**: 8GB+ RAM, latest Android versions

### Test Scenarios

- **Installation**: Fresh Termux installation
- **Migration**: Upgrade from legacy TMOE
- **Performance**: Container creation and startup times
- **Memory usage**: Long-running operations
- **Touch interface**: Gesture recognition and navigation

## 🌐 Internationalization

### Adding Translations

1. **Create language files**
   ```
   tmoe_modern/locale/
   ├── en/LC_MESSAGES/
   ├── es/LC_MESSAGES/
   ├── zh/LC_MESSAGES/
   └── ...
   ```

2. **Mark translatable strings**
   ```python
   from tmoe_modern.i18n import _
   
   print(_("Container created successfully"))
   ```

3. **Update translation files**
   ```bash
   python setup.py extract_messages
   python setup.py update_catalog
   ```

## 📞 Getting Help

### Communication Channels

- **GitHub Issues**: Bug reports and feature requests
- **GitHub Discussions**: General questions and ideas
- **Email**: maintainers@tmoe-modern.org
- **Matrix**: #tmoe-modern:matrix.org

### Maintainers

- **Lead Maintainer**: MiniMax Agent (@minimax-agent)
- **Android Specialist**: TBD
- **Documentation Lead**: TBD

## 📄 License

By contributing to TMOE Modern, you agree that your contributions will be licensed under the Apache License 2.0.

## 🙏 Recognition

Contributors will be:

- **Listed in CONTRIBUTORS.md**
- **Mentioned in release notes**
- **Given appropriate credit in documentation**
- **Invited to join the maintainer team** (for significant contributions)

---

Thank you for contributing to TMOE Modern! Your help makes this project better for the entire Termux community. 🚀📱
