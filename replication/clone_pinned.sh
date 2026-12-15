id=$1; repo=$2; sha=$3
d=repos/$id; rm -rf $d; mkdir -p $d; cd $d
git init -q . && git remote add origin https://github.com/$repo.git
GIT_LFS_SKIP_SMUDGE=1 git -c core.hooksPath=/dev/null fetch -q --depth 1 --filter=blob:limit=2m origin $sha 2>&1 | tail -1
GIT_LFS_SKIP_SMUDGE=1 git -c core.hooksPath=/dev/null -c advice.detachedHead=false checkout -q FETCH_HEAD 2>&1 | tail -1
echo "$id $(git rev-parse HEAD 2>/dev/null) $(find . -type f -not -path './.git/*' | wc -l)"
