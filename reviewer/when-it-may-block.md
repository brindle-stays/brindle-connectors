# When may the reviewer block?

1. **It only watches.** It reads every change and writes its verdict into a file. Nobody waits for it.
2. **It is measured on old changes** whose truth is known: bugs caught and false alarms, apart. One number for both
   hides the one that hurts.
3. **Look at every false alarm before you count it.** In our twenty, one of them was right, and the label was too kind.
4. **It may block what it is good at**, and nothing else. The bar here: at least 9 of 10 bugs, at most 1 of 10 false alarms.
   Below it, it still comments.
5. **A person says first what they think**, for changes that touch money, keys and tests: `review.py --ask`. Who sees the
   machine's verdict first tends to follow it.
6. **Measure again** when the model, the instructions or the kind of change is new. Keep the way out: a person can
   override a block, with a reason in writing.

Twenty changes with small, planted bugs are an exercise. They say which version of the instructions is better. They don't
say how many of your own bugs it finds: for that you need your own old changes.
