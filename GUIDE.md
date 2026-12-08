# How these adapters were made

The steps we followed for each adapter seat, and what went wrong along the way.

1. **Pick an intent** where a better answer can be told from a worse one by one checkable detail.
2. **Build pairs from public data.** Each pair is one prompt, one right answer and one wrong answer. The wrong answer changes one detail (a verdict, a city, a sort order, one token of code), so the adapter has to notice the detail and not the style. Sources for each adapter are on its page.
3. **Split the pairs before training:** about 3,000 to train, 250 to watch training and 300 set aside. The set-aside pairs are never trained on.
4. **Run Telegraph's data check** from the training kit. It flags repeated wrong answers, length shortcuts, a wording-only guess and overlap between training and set-aside pairs. Three adapters (content moderation, fact check and code generation) failed one of its checks. We trained and registered them anyway, and their pages say which check failed.
5. **Train a small LoRA add-on** on the node's foundation model: rank 16, alpha 32, up to 3 passes, early stopping, learning rate 0.0001, up to 512 tokens.
6. **Test on the set-aside pairs, with and without the add-on.** The base model alone is the baseline. The network also needs a lead over the base model on its own hidden sample before it names a champion.
7. **Publish the file** at a fixed address, take its keccak256, and register that address and hash with the network.
8. **Read the network's own result** from its public board and write it down next to ours.

## What went wrong, and what we changed

- An early CODE_REVIEW adapter scored 60.71% on the network's 28 hidden pairs, under the 70% floor, after doing well on our own test. Our test was too easy. We rebuilt the pairs so the two answers differ by one detail, and tested on shapes the adapter had not seen.
- When the network changed its foundation model, every adapter built for the old one stopped counting and had to be retrained.
- Our own set-aside pairs can read higher than the network's sample. For code generation it was 90% against 68%.

## Limits

- The runnable link in each seat's record points to a temporary tunnel on our own machine. It is not production hosting.
- The network's samples are small (22 to 30 pairs), so a 2 or 3 pair lead is not strong evidence on its own.
