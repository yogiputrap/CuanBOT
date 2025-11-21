# 🤝 Contributing to CuanBot

Terima kasih atas minat Anda untuk berkontribusi pada CuanBot! 🎉

## 📋 Code of Conduct

Kami berkomitmen untuk menyediakan lingkungan yang ramah dan inklusif. Harap bersikap sopan dan menghormati semua kontributor.

## 🚀 Cara Berkontribusi

### 1. Fork Repository

```bash
# Fork via GitHub UI, lalu clone
git clone https://github.com/YOUR_USERNAME/CuanBOT.git
cd CuanBOT
```

### 2. Create Branch

```bash
git checkout -b feature/nama-fitur
# atau
git checkout -b fix/nama-bug
```

### 3. Make Changes

```bash
# Edit files
nano app/app.py

# Test changes
python test_scenarios.py
streamlit run app/app.py
```

### 4. Commit Changes

```bash
git add .
git commit -m "feat: tambah fitur X"
# atau
git commit -m "fix: perbaiki bug Y"
```

**Commit Message Format:**
- `feat:` - Fitur baru
- `fix:` - Bug fix
- `docs:` - Dokumentasi
- `style:` - Format/style (tidak mengubah logic)
- `refactor:` - Refactoring code
- `test:` - Tambah/update tests
- `chore:` - Maintenance tasks

### 5. Push & Create PR

```bash
git push origin feature/nama-fitur
```

Buat Pull Request di GitHub dengan deskripsi yang jelas.

---

## 🎯 Areas to Contribute

### 🐛 Bug Fixes
- Check [Issues](https://github.com/your-repo/issues) dengan label `bug`
- Reproduksi bug
- Buat fix dengan test case

### ✨ New Features
- Check [Issues](https://github.com/your-repo/issues) dengan label `enhancement`
- Diskusikan desain di issue/discussion terlebih dahulu
- Implement dengan dokumentasi

### 📚 Documentation
- Typo fixes
- Tambah contoh penggunaan
- Terjemahan ke bahasa lain
- Tutorial video/artikel

### 🧪 Tests
- Tambah unit tests
- Integration tests
- End-to-end tests

### 🎨 UI/UX Improvements
- Streamlit UI enhancements
- Mobile responsiveness
- Accessibility improvements

---

## 📝 Development Guidelines

### Code Style

**Python:**
```python
# Good
def process_transaction(amount: float, category: str) -> dict:
    """Process transaction and return result."""
    result = {
        "amount": amount,
        "category": category
    }
    return result

# Bad
def processTransaction(amt,cat):
    res={"amount":amt,"category":cat}
    return res
```

**Follow:**
- PEP 8 style guide
- Type hints untuk function signatures
- Docstrings untuk public functions/classes
- Meaningful variable names

### File Organization

```
app/
  ├── __init__.py        # Package init
  ├── app.py             # Main Streamlit app
  ├── schemas.py         # Pydantic models
  ├── llm_client.py      # LLM integration
  ├── services/          # Business logic
  ├── storage/           # Data persistence
  └── channels/          # Multi-channel adapters
```

### Testing

```bash
# Run test scenarios
python test_scenarios.py

# Manual testing
streamlit run app/app.py
```

**Test Checklist:**
- [ ] Fungsi baru memiliki test case
- [ ] Edge cases ditangani
- [ ] Error handling tested
- [ ] Manual testing di UI

### Documentation

```python
def classify_transaction(transaction: TransactionData) -> str:
    """
    Classify transaction into predefined categories.
    
    Args:
        transaction: TransactionData object with description and tags
        
    Returns:
        str: Category name (e.g., "operasional", "gaji")
        
    Example:
        >>> transaction = TransactionData(description="Beli plastik")
        >>> classify_transaction(transaction)
        'operasional'
    """
    # Implementation
```

---

## 🔍 Pull Request Checklist

Sebelum submit PR, pastikan:

- [ ] Code follows style guidelines
- [ ] Tests added/updated and passing
- [ ] Documentation updated (if needed)
- [ ] Commit messages follow format
- [ ] No merge conflicts
- [ ] PR description explains changes clearly
- [ ] Related issue linked (if applicable)

---

## 🐛 Bug Report Template

```markdown
**Describe the bug**
A clear description of what the bug is.

**To Reproduce**
Steps to reproduce:
1. Go to '...'
2. Click on '...'
3. See error

**Expected behavior**
What you expected to happen.

**Screenshots**
If applicable, add screenshots.

**Environment:**
- OS: [e.g., Ubuntu 22.04]
- Python version: [e.g., 3.11]
- CuanBot version: [e.g., 0.1]

**Additional context**
Any other context about the problem.
```

---

## 💡 Feature Request Template

```markdown
**Is your feature request related to a problem?**
A clear description of the problem.

**Describe the solution you'd like**
What you want to happen.

**Describe alternatives you've considered**
Other solutions you've thought about.

**Additional context**
Mockups, examples, etc.
```

---

## 🎓 First Time Contributors

Welcome! Here are some good first issues:

1. **Documentation**: Fix typos, improve README
2. **UI Tweaks**: Improve Streamlit UI
3. **Test Coverage**: Add missing tests
4. **Small Bugs**: Check issues labeled `good-first-issue`

**Resources:**
- [First Contributions Guide](https://github.com/firstcontributions/first-contributions)
- [How to Write Good Commit Messages](https://chris.beams.io/posts/git-commit/)
- [Python PEP 8 Style Guide](https://pep8.org/)

---

## 🏆 Recognition

Contributors akan dicantumkan di:
- README.md Contributors section
- Release notes
- Project website (coming soon)

---

## 📞 Questions?

- Open a [Discussion](https://github.com/your-repo/discussions)
- Join our community (coming soon)
- Email: contribute@cuanbot.com (TBD)

---

## 📜 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for making CuanBot better! 🚀**
