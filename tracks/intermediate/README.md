# 🔍 Scavenger Hunt — Intermediate Track

Ready to level up your Git skills? In this challenge, you'll hunt for **three hidden keys** scattered across the repository. Your mission is to find them and combine them to unlock a secret message!

## 🎯 The Challenge

There are **three keys** hidden in different places:

- **KEY1** — Hidden in the commit history. Use `git log` to explore past commits and find the key mentioned in a commit message.
- **KEY2** — Hidden in a secret branch. Use `git branch -a` to see all branches, then `git checkout` to the right one and find the key in a file.
- **KEY3** — Hidden in code comments. Check `code.py` in this directory for a comment containing the key.

## 🔑 Your Mission

1. Find all three keys
2. Combine them in the format: `KEY1-KEY2-KEY3`
3. Find an NJIT WICS officer at the workshop
4. Submit your answer to claim your prize! 🎁

## 📋 Hints

- Use `git log --oneline` to see commit history more clearly
- Use `git checkout secret-branch` (hint: that might not be the exact name!)
- Comments in code often start with `#` in Python

## 💡 Git Commands You'll Need

```bash
# See all commits
git log --oneline

# See all branches (including remote ones)
git branch -a

# Switch to a different branch
git checkout branch-name

# See what changed in a specific commit
git show commit-hash
```

## ✅ How to Win

Submit your combined key to an officer before the workshop ends!

---

**Good luck, detective!** 🕵️
