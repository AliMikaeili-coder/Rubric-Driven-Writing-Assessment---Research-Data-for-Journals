#!/bin/bash
# Comprehensive script to fix GitHub security alerts
# Removes __pycache__ files and API keys from git history

set -e

echo "🔒 GitHub Security Alert Fixer"
echo "================================"
echo ""
echo "This will:"
echo "1. Fetch all commits from GitHub"
echo "2. Remove all __pycache__ files from git history"
echo "3. Remove all .pyc files from git history"
echo "4. Clean up git references"
echo "5. Force push to GitHub"
echo ""
echo "⚠️  WARNING: This will rewrite git history!"
echo "⚠️  Make sure you have a backup!"
echo ""
read -p "Continue? (type 'yes' to proceed): " confirm

if [ "$confirm" != "yes" ]; then
    echo "❌ Aborted."
    exit 1
fi

# Check if we have a remote
if ! git remote | grep -q .; then
    echo ""
    echo "❌ No git remote configured!"
    echo "Please add your GitHub remote first:"
    echo "   git remote add origin <your-github-repo-url>"
    exit 1
fi

REMOTE=$(git remote | head -1)
echo ""
echo "📡 Remote: $REMOTE"
echo ""

# Step 1: Fetch all commits
echo "🔄 Step 1: Fetching all commits from GitHub..."
git fetch --all --prune || {
    echo "❌ Failed to fetch from remote"
    exit 1
}

# Step 2: Remove __pycache__ and .pyc files from all branches
echo ""
echo "🔄 Step 2: Removing __pycache__ and .pyc files from git history..."

# Try git-filter-repo first (better tool)
if command -v git-filter-repo &> /dev/null; then
    echo "   Using git-filter-repo (recommended)..."
    git filter-repo --path __pycache__ --invert-paths --force
    git filter-repo --path-glob '*.pyc' --invert-paths --force
    git filter-repo --path-glob '__pycache__/**' --invert-paths --force
else
    echo "   Using git filter-branch (git-filter-repo not installed)..."
    echo "   (Consider installing git-filter-repo: pip install git-filter-repo)"
    
    # Remove __pycache__ directories
    git filter-branch --force --index-filter \
      "git rm -rf --cached --ignore-unmatch __pycache__ '*/__pycache__' '**/__pycache__' '**/__pycache__/**'" \
      --prune-empty --tag-name-filter cat -- --all
    
    # Remove .pyc files
    git filter-branch --force --index-filter \
      "git rm -rf --cached --ignore-unmatch '*.pyc' '**/*.pyc'" \
      --prune-empty --tag-name-filter cat -- --all
fi

# Step 3: Clean up git references
echo ""
echo "🔄 Step 3: Cleaning up git references..."
git for-each-ref --format="%(refname)" refs/original/ 2>/dev/null | xargs -n 1 git update-ref -d 2>/dev/null || true
git reflog expire --expire=now --all 2>/dev/null || true
git gc --prune=now --aggressive 2>/dev/null || true

echo ""
echo "✅ Git history cleaned!"
echo ""

# Step 4: Ask about force push
echo "🔄 Step 4: Force push to GitHub?"
read -p "Force push to $REMOTE? (type 'yes' to proceed): " push_confirm

if [ "$push_confirm" = "yes" ]; then
    echo ""
    echo "🔄 Force pushing to GitHub..."
    git push --force --all || {
        echo "❌ Force push failed!"
        echo "You may need to:"
        echo "   git push --force origin main"
        exit 1
    }
    git push --force --tags 2>/dev/null || true
    echo ""
    echo "✅ Force push completed!"
else
    echo ""
    echo "⚠️  Skipped force push."
    echo "You can push manually later with:"
    echo "   git push --force --all"
fi

echo ""
echo "📋 Final Steps:"
echo "=============="
echo ""
echo "1. ⚠️  REVOKE EXPOSED API KEYS (DO THIS NOW!):"
echo "   - Google Cloud Vision: https://console.cloud.google.com/apis/credentials"
echo "   - Find and delete the exposed key"
echo ""
echo "2. ✅ Check GitHub Security tab - alert should be resolved"
echo ""
echo "3. 🔑 Create new API keys and add to local .env file"
echo ""
echo "⚠️  IMPORTANT: If others have cloned the repo, they need to:"
echo "   git fetch origin"
echo "   git reset --hard origin/main"
echo ""

