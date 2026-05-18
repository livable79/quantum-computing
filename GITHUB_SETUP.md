# 🚀 GitHub Setup Instructions

Follow these steps to push your quantum medicine project to GitHub.

## Step 1: Create a GitHub Account (if you don't have one)

1. Go to https://github.com/
2. Click "Sign up"
3. Follow the registration process
4. Verify your email

## Step 2: Create a New Repository on GitHub

1. Log in to GitHub
2. Click the **+** icon in top-right → "New repository"
3. Fill in:
   - **Repository name:** `quantum-medicine` (or your preferred name)
   - **Description:** "Learning quantum computing for pharmaceutical applications"
   - **Public/Private:** Public (recommended for portfolio)
   - **Add README:** NO (we have one)
   - **Add .gitignore:** NO (we have one)
   - **License:** MIT
4. Click **Create repository**

## Step 3: Set Up Git on Your Computer

If you don't have Git installed:

### Windows
```powershell
# Download from https://git-scm.com/download/win
# Run the installer and follow prompts
```

### Mac
```bash
brew install git
```

### Linux
```bash
sudo apt-get install git
```

## Step 4: Configure Git (First Time Only)

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

## Step 5: Navigate to Your Project Folder

```powershell
# Windows
cd C:\Users\barqu\Desktop\Quantum

# Or use Git Bash and Mac/Linux
cd ~/Desktop/Quantum
```

## Step 6: Initialize Git Repository

```bash
# Initialize git
git init

# Add all files
git add .

# Verify files are staged
git status
```

You should see all your .py files, .md files, and .txt files listed in green.

## Step 7: Create First Commit

```bash
git commit -m "Initial commit: Quantum computing for medicine portfolio with learning roadmap"
```

## Step 8: Connect to GitHub

Replace `YOUR_USERNAME` with your GitHub username:

```bash
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/quantum-medicine.git
git push -u origin main
```

**Example:**
```bash
git remote add origin https://github.com/alice-quantum/quantum-medicine.git
git push -u origin main
```

## Step 9: Verify on GitHub

1. Go to https://github.com/YOUR_USERNAME/quantum-medicine
2. You should see all your files!

---

## Future Updates (Making Changes)

After you make changes locally:

```bash
# See what changed
git status

# Add your changes
git add .

# Commit with message
git commit -m "Add: VQE implementation for molecular simulation"

# Push to GitHub
git push
```

## Common Commands

```bash
# Check git status
git status

# See your commit history
git log

# View what changed in a file
git diff filename.py

# Undo changes to a file
git checkout filename.py

# View all remote connections
git remote -v
```

## Troubleshooting

### "fatal: not a git repository"
```bash
# You're in wrong directory or didn't run git init
cd /path/to/your/project
git init
```

### "fatal: The current branch main has no upstream branch"
```bash
# Run this to connect to GitHub
git push -u origin main
```

### "Permission denied (publickey)"
You need to set up SSH keys:
1. Generate key: `ssh-keygen -t ed25519 -C "your.email@example.com"`
2. Add to GitHub: Settings → SSH Keys → New SSH key
3. Paste your public key

Or use HTTPS instead of SSH (easier for beginners).

### Want to use HTTPS instead?
```bash
git remote set-url origin https://github.com/YOUR_USERNAME/quantum-medicine.git
```

---

## After You Push

### Update Your README

Add to your GitHub repo description:
- **Topic tags:** quantum, quantum-computing, medicine, learning
- **Website:** Link to your portfolio

### Share It!

```
🚀 Just pushed my quantum computing portfolio!
Learning quantum for pharmaceutical applications.
Check it out: github.com/YOUR_USERNAME/quantum-medicine

#QuantumComputing #MedicineTech #Python #Learning
```

Tweet it on Twitter/LinkedIn to get noticed! 📣

---

## Next Steps

1. ✅ Push to GitHub
2. 📚 Start Phase 1 of the learning roadmap
3. 📝 Add updates as you learn (commit regularly)
4. 🔗 Share your GitHub link in job applications/portfolios
5. 🤝 Consider contributing to Qiskit or other quantum projects

---

## Need Help?

- GitHub Docs: https://docs.github.com/
- Git Tutorial: https://git-scm.com/book/en/v2
- Qiskit Community: https://qisk.it/join-slack

Good luck! 🚀
