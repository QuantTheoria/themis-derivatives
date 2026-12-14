# First Git release checklist (0.1.0)

The ZIP is an independent Python source tree. A separate Git bundle may be supplied with the initial commit and an annotated local tag; it is not a remote publication. Clone the supplied bundle with `git clone -b main Themis_Python_v0.1.0_GIT.bundle themis-derivatives`, then enter the checkout. Check `git tag -n` and `git log -1` after cloning the bundle. The bundle sets origin to the local bundle file; change it to the new remote using `git remote set-url origin YOUR_REPOSITORY_URL` instead of `git remote add origin ...` below. If starting from the ZIP instead:

```powershell
git init -b main
git config user.name "YOUR NAME"
git config user.email "YOUR EMAIL"
git add --all
git diff --cached --stat
git diff --cached --name-only
git commit -m "feat: bootstrap Themis Python v0.1.0"
```

Before public release: confirm rights for independent implementation and the Apache-2.0 license; check name availability/trademarks (repository and PyPI names are proposed, not reserved); audit the staged tree for confidential material, credentials, and unauthorized assets. Never add old source, jars, real contracts or private reference data. Run `scripts/verify.ps1` or `scripts/verify.sh`. Create a private empty repository on GitHub first and copy its URL. Then:

```powershell
git remote add origin YOUR_REPOSITORY_URL
git push -u origin main
```

Wait for CI to finish and review the results. If not already present, create the annotated tag `git tag -a v0.1.0 -m "Themis Python 0.1.0"`. Once publication is approved, push `git push origin v0.1.0`. In GitHub Releases select the tag, mark it as a pre-release (development foundation), add changelog and tested wheel, and publish only after clearance. Public visibility is a separate owner decision. Do not automatically upload to PyPI; verify the distribution name and ownership first. No credentials should be stored in Git or commands.
