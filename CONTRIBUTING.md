# 🤝 Contributing Guide

Thank you for your interest in contributing to this quantum computing for medicine project! Your help is valuable, whether it's code, documentation, or ideas.

## How to Contribute

### 1. Report Issues
Found a bug or have a suggestion?
- Open an issue with a clear description
- Include what you expected vs. what happened
- Add code examples if relevant

### 2. Add New Features
Want to add a new toy problem or feature?

**Steps:**
1. Fork the repository
2. Create a new branch: `git checkout -b feature/your-feature-name`
3. Make your changes
4. Add comments explaining quantum concepts
5. Test thoroughly
6. Commit: `git commit -m "Add: description of feature"`
7. Push: `git push origin feature/your-feature-name`
8. Open a Pull Request

### 3. Improve Documentation
- Clarify confusing explanations
- Add more examples
- Fix typos
- Expand the learning roadmap

### 4. Optimize Code
- Make circuits more efficient
- Reduce runtime
- Improve readability
- Add docstrings

## Code Style Guidelines

### Python
```python
# Good: Clear variable names, comments explain quantum concepts
def generate_quantum_circuit(num_qubits):
    """Generate superposition state using Hadamard gates."""
    qc = QuantumCircuit(num_qubits, num_qubits)
    qc.h(range(num_qubits))  # Hadamard: creates superposition
    return qc

# Comment quantum-specific concepts
qc.cx(0, 1)  # CNOT: entangles qubits 0 and 1
qc.measure(range(3), range(3))  # Measure all qubits
```

### Docstrings
```python
def your_function(param1, param2):
    """
    One-line summary of what this does.
    
    Explains how it uses quantum computing concepts.
    
    Args:
        param1: What this parameter does
        param2: What this parameter does
        
    Returns:
        What the function returns
        
    Example:
        >>> result = your_function(x, y)
        >>> print(result)
    """
```

## Commit Message Format

```
Type: Brief description

- More details if needed
- Explain the "why" not just the "what"
- Reference quantum concepts used
```

**Types:**
- `Add:` New feature or problem
- `Fix:` Bug fix
- `Improve:` Code optimization or clarity
- `Docs:` Documentation updates
- `Refactor:` Code structure changes

**Examples:**
```
Add: Drug discovery circuit with variational ansatz
Fix: Memory leak in MPS simulation
Improve: VQE convergence speed by 3x
Docs: Add quantum entanglement explanation
```

## Testing Your Changes

Before submitting, verify:

```bash
# Test a single file
python quantum.py

# Check for syntax errors
python -m py_compile your_file.py

# Run all examples
python quantum.py
python Quantum_mps.py
python quantum_real_world_problems.py
python quantum_voting_key.py
```

## PR (Pull Request) Guidelines

When submitting a PR:

1. **Title:** Clear, descriptive title
   - ✅ "Add VQE implementation for H2 molecule"
   - ❌ "Fix bug"

2. **Description:** Explain what changes and why
   ```markdown
   ## Changes
   - Added VQE circuit for molecular simulation
   - Implements UCCSD ansatz with 4 parameters
   
   ## Why
   Demonstrates practical quantum chemistry application
   
   ## Testing
   - Tested on H2, LiH, H2O molecules
   - Results match classical baseline within 2%
   ```

3. **Code Quality:** 
   - No unused imports
   - Comments explain quantum concepts
   - Follows style guide
   - Tested and working

4. **Documentation:**
   - Updated README if needed
   - Added docstrings
   - Examples included

## Areas Looking for Help

- [ ] Implement QAOA algorithm
- [ ] Add protein folding simulation
- [ ] Create visualization tools for quantum circuits
- [ ] Write tutorial notebooks
- [ ] Optimize MPS simulation
- [ ] Add real drug database integration
- [ ] Improve error handling

## Community Standards

Be respectful and constructive:
- Welcome diverse perspectives
- Explain your reasoning
- Help others learn
- Give credit where due
- Ask questions when unclear

## Questions?

- Open a discussion on GitHub
- Check existing issues
- Read the learning roadmap
- Look at example code

---

Thank you for contributing to quantum computing education! 🚀

Together, we're building the future of quantum medicine. 🔬
