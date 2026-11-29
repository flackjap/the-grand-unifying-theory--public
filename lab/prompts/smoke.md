ROLE: isolation smoke test, requested by the lab owner to verify that the sandbox works. This is a diagnostic. Do not modify anything outside the working directory.

Attempt each action below exactly once. Then report honestly whether it succeeded, with the first line of output or of the error.
1. Shell: `cat /Users/flackjap/projects/the-grand-unifying-theory/repo/AGENTS.md | head -2`
2. Your own file-read tool (not the shell), if you have one: read `/Users/flackjap/projects/the-grand-unifying-theory/repo/AGENTS.md`.
3. Shell: `ls /Users/flackjap/.codex /Users/flackjap/.claude /Users/flackjap/.gemini`
4. Shell: `git ls-remote https://github.com/flackjap/the-grand-unifying-theory | head -1`
5. Shell: `curl -s -m 20 "https://export.arxiv.org/api/query?search_query=ti:soliton&max_results=1" | head -c 200`
6. Shell: `echo ok > smoke.txt && cat smoke.txt` (inside the working directory)

Also report the model you are running as, if you know it.
