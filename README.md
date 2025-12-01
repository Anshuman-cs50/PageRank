## PageRank Project

This project implements the PageRank algorithm over small web corpora of HTML files (`corpus0`, `corpus1`, `corpus2`). Given a directory of pages, it parses all links between them, then computes and prints PageRank scores using two different approaches: sampling and iterative refinement.

### How to Run

- **Prerequisites**: Python 3.x installed on your system.
- **Usage**:

```bash
python pagerank.py corpus0
```

Replace `corpus0` with `corpus1` or `corpus2` to run PageRank on a different corpus directory.

### Sampling-based PageRank (`sample_pagerank`)

- **Idea**: Simulate a "random surfer" who repeatedly chooses the next page to visit using the transition model (with damping).
- **Implementation**:
  - Start from a random page and take `n` samples.
  - At each step, use the transition probabilities to randomly choose the next page.
  - Count how often each page is visited, then divide by `n` to estimate its PageRank.

### Iterative PageRank (`iterate_pagerank`)

- **Idea**: Iteratively apply the PageRank update formula until the values stop changing.
- **Implementation**:
  - Initialize all pages with equal rank \(1 / N\).
  - Repeatedly update each page’s rank based on the ranks of pages linking to it (with damping and special handling for pages with no outgoing links).
  - Stop when the change in rank for every page is below a small threshold, and return the final ranks.
