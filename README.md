# Blind grading bundles

30 papers, each with two to seven automated reviews under shuffled letters. Each paper is graded by its own fresh grader session. This branch holds only what the graders need, and it is where their grades are returned.

## Layout

- `manifest.tsv`: one row per bundle, with the folder name, the paper (arXiv id and version), the PDF link and the number of reviews.
- `bundles/<NN>_<arxiv_id>/`: one folder per paper:
  - `prompt.md`: the grader's instructions, the whole first message to the grader;
  - `bundle.json`: the reviews;
  - `check_grade.py`: the output checker.
- `STATUS.tsv`: the orchestrator's record of each grading (written during the work).

The paper PDFs are not committed. Download each one from the `pdf_url` in `manifest.tsv` as `paper.pdf` into that bundle's folder in your own checkout. `.gitignore` keeps them out of commits.

## Instructions for the orchestrating session

You organize the grading. You do not grade.

### Rules

1. Work only on this branch (`astra-grading`). Do not open, read or fetch any other branch of this repository, or this repository's history before this branch. They hold material that would break the blinding. Do not search the web for these reviews.
2. Do not change `prompt.md`, `bundle.json` or `check_grade.py`. Do not try to work out which run wrote which review, and do not tell a grader anything about the reviews beyond what is in its bundle.
3. Commit no PDF, image or other paper file. Commit only `grade.json`, `grader.json`, `check.txt` and `STATUS.tsv` files, plus `FAILED.txt` where a grading fails.
4. Push only to `astra-grading`. Open no pull request, and post nothing anywhere else.

### Grader sessions

- **Model:** Astra 6.3, the same model and the same settings for all 30 papers. Record the settings in each `grader.json`.
- **One fresh session per paper,** with no memory of other papers and no access to this repository or to any other bundle.
- **Give each grader exactly three files and one message.** The files are `paper.pdf`, `bundle.json` and `check_grade.py` from that paper's folder. The message is the whole text of `prompt.md`, unchanged.
- **Tools:** if the grader can run Python, let it run the checker itself. Let it use the web only as `prompt.md` allows.
- **Concurrency:** run as many at once as your setup supports, up to 10. Order does not matter.

### For each bundle

1. **Download the paper.** Fetch `pdf_url` into `bundles/<NN>_<arxiv_id>/paper.pdf`. Check that the file starts with `%PDF-` and opens. If arXiv refuses or rate-limits, wait and retry slowly.
2. **Start the grader** as described under "Grader sessions".
3. **Save its output** as `bundles/<NN>_<arxiv_id>/grade.json`: the single JSON object it returns, with nothing added or removed. If the reply wraps the JSON in text or a code fence, take out the JSON object only and record that you did so.
4. **Check it:** run `python3 -I check_grade.py bundles/<NN>_<arxiv_id>`.
   - If the check fails, send the checker's output back to the same grader session and ask for a corrected `grade.json`. Allow up to 3 rounds.
   - Save the last checker output as `check.txt`.
   - If the grade still fails after 3 rounds, keep the last `grade.json`, add `FAILED.txt` saying why, and move on.
5. **Write `grader.json`** in the same folder:

   ```json
   {"model": "Astra 6.3", "model_id": "<exact id if shown>", "settings": "<effort, temperature, tools enabled, as shown>",
    "session": "<session or conversation id>", "started": "<UTC time>", "finished": "<UTC time>",
    "check_rounds": 0, "check_passed": true, "json_extracted_from_text": false,
    "pdf_bytes": 0, "notes": "<anything unusual: refusals, truncation, figure not readable, web use>"}
   ```

6. **Update `STATUS.tsv`:** columns `bundle`, `status` (`done`, `failed` or `running`), `check_rounds`, `session` and `note`.
7. **Commit and push** after each paper or small batch. Commit only that paper's `grade.json`, `grader.json`, `check.txt` (and `FAILED.txt`), plus `STATUS.tsv`. Use the message `grade <NN>_<arxiv_id>`. Before each push, fetch `astra-grading` and merge it, and never force-push.

### When all 30 are done

Push a final `STATUS.tsv` and report in one short message:
- how many bundles passed the check;
- how many needed correction rounds;
- any that failed, and why;
- anything that may have weakened the blinding, for example a grader that said it recognized a review.

Do not compute scores or summarize which review was better; that is done separately, with the label key, which is not on this branch.
