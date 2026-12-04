# Git cheatsheet

## Setup
```
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

## Everyday
```
git status                 # what changed
git add .                  # stage everything
git commit -m "message"    # save a snapshot
git push                   # send to GitHub
git pull                   # get latest changes
```

## Branches
```
git switch -c new-branch   # create and switch
git switch main            # go back
git merge new-branch       # merge into current branch
git branch -d new-branch   # delete after merging
```

## Undo
```
git restore file.txt       # discard unstaged changes to a file
git restore --staged file  # unstage a file
git commit --amend         # fix the last commit message
git revert <commit>        # undo a commit safely with a new commit
```

## Look around
```
git log --oneline --graph  # compact history
git diff                   # unstaged changes
git diff --staged          # staged changes
```
