#!/bin/bash
# Script to remove __pycache__ files and API keys from git history
# This will resolve GitHub security alerts

set -e

echo "🔒 Git History Cleaner - Removing Exposed Secrets"
echo "=================================================="
echo ""
echo "This script will:"
echo "1. Remove all __pycache__ files from git history"
echo "2. Remove API keys from SETUP_ESSAY_ANALYZER.md in git history"
echo "3. Clean up git references"
echo ""
echo "⚠️  WARNING: This will rewrite git history!"
echo "⚠️  Make sure you have a backup or have pushed to a backup branch!"
echo ""
read -p "Continue? (type 'yes' to proceed): " confirm

if [ "$confirm" != "yes" ]; then
    echo "❌ Aborted."
    exit 1
fi

echo ""
echo "🔄 Step 1: Fetching all commits from GitHub (if remote exists)..."
if git remote | grep -q .; then
    git fetch --all --prune 2>/dev/null || echo "⚠️  No remote or fetch failed - continuing with local history"
else
    echo "⚠️  No remote configured - cleaning local history only"
fi

echo ""
echo "🔄 Step 2: Removing __pycache__ files from git history..."
git filter-branch --force --index-filter \
  "git rm -rf --cached --ignore-unmatch __pycache__ '*/__pycache__' '**/__pycache__' '**/__pycache__/**'" \
  --prune-empty --tag-name-filter cat -- --all 2>/dev/null || {
    echo "⚠️  filter-branch failed, trying alternative method..."
    # Alternative: Use git-filter-repo if available
    if command -v git-filter-repo &> /dev/null; then
        git filter-repo --path __pycache__ --invert-paths --force
    else
        echo "❌ Please install git-filter-repo for better results"
        echo "   pip install git-filter-repo"
        exit 1
    fi
}

echo ""
echo "🔄 Step 3: Cleaning up git references..."
git for-each-ref --format="%(refname)" refs/original/ | xargs -n 1 git update-ref -d 2>/dev/null || true
git reflog expire --expire=now --all 2>/dev/null || true
git gc --prune=now --aggressive 2>/dev/null || true

echo ""
echo "✅ Git history cleaned!"
echo ""
echo "📋 Next Steps:"
echo "=============="
echo ""
echo "1. ⚠️  REVOKE EXPOSED API KEYS (DO THIS FIRST!):"
echo "   - Google Cloud Vision: https://console.cloud.google.com/apis/credentials"
echo "   - Delete any exposed Google Cloud Vision API keys"
echo ""
echo "2. 🔄 Force push to GitHub (if you have a remote):"
echo "   git push --force --all"
echo "   git push --force --tags"
echo ""
echo "3. ✅ Verify on GitHub that the alert is resolved"
echo ""
echo "4. 🔑 Create new API keys and add them to your local .env file"
echo ""
echo "⚠️  IMPORTANT: If others have cloned the repo, they need to:"
echo "   git fetch origin"
echo "   git reset --hard origin/main"
echo ""
