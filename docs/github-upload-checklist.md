# GitHub Upload Checklist

## Current local status
- [x] Phase 1 scaffold created
- [x] Basic backend smoke tests passing
- [x] Git repository initialized locally
- [x] CI workflow file present
- [x] Issue templates present
- [ ] GitHub remote repository created
- [ ] Local branch pushed to remote
- [ ] Labels/milestones created on GitHub

## Recommended next commands
```bash
cd /home/joelt/hermesclaw-os
git add .
git commit -m "chore: initialize HermesClaw OS phase 1 scaffold"
```

## If GitHub CLI is authenticated
```bash
gh repo create hermesclaw-os --private --source . --push
```

## If using the GitHub website
1. Create a new empty repository named `hermesclaw-os`
2. Then run:
```bash
cd /home/joelt/hermesclaw-os
git remote add origin <YOUR_GITHUB_REPO_URL>
git branch -M main
git push -u origin main
```

## Suggested initial labels
- p0
- p1
- p2
- frontend
- backend
- docs
- infra
- ai
- security
- runtime

## Suggested first milestone
- Phase 1 Foundation
