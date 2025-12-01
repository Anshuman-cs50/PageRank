import os
import random
import re
import sys

import copy

DAMPING = 0.85
SAMPLES = 10000


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python pagerank.py corpus")
    corpus = crawl(sys.argv[1])
    ranks = sample_pagerank(corpus, DAMPING, SAMPLES)
    print(f"PageRank Results from Sampling (n = {SAMPLES})")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")
    ranks = iterate_pagerank(corpus, DAMPING)
    print(f"PageRank Results from Iteration")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")


def crawl(directory):
    """
    Parse a directory of HTML pages and check for links to other pages.
    Return a dictionary where each key is a page, and values are
    a list of all other pages in the corpus that are linked to by the page.
    """
    pages = dict()

    # Extract all links from HTML files
    for filename in os.listdir(directory):
        if not filename.endswith(".html"):
            continue
        with open(os.path.join(directory, filename)) as f:
            contents = f.read()
            links = re.findall(r"<a\s+(?:[^>]*?)href=\"([^\"]*)\"", contents)
            pages[filename] = set(links) - {filename}

    # Only include links to other pages in the corpus
    for filename in pages:
        pages[filename] = set(
            link for link in pages[filename]
            if link in pages
        )

    return pages


def transition_model(corpus, page, damping_factor):
    """
    Return a probability distribution over which page to visit next,
    given a current page.

    With probability `damping_factor`, choose a link at random
    linked to by `page`. With probability `1 - damping_factor`, choose
    a link at random chosen from all pages in the corpus.
    """
    n_pages = len(corpus)
    probab_distribution = {}

    # if page has no links treat it as linked with all pages
    if not corpus[page]:
        for p in corpus:
            probab_distribution[p] = damping_factor / n_pages
        return probab_distribution


    linked_pages = corpus[page]
    n_links = len(linked_pages)

    for p in corpus:
        probab_distribution[p] = (1 - damping_factor) / n_pages

        if p in linked_pages:
            probab_distribution[p] += damping_factor / n_links
        
    return probab_distribution


def sample_pagerank(corpus, damping_factor, n):
    """
    Return PageRank values for each page by sampling `n` pages
    according to transition model, starting with a page at random.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    # choose the first page at random
    page = random.choice(list(corpus.keys()))
    trans_model = transition_model(corpus=corpus, page=page, damping_factor=damping_factor)

    # if we have only 1 sample, we return the transition model for it
    if n == 1:
        return trans_model
    
    # keep the page visit counter for each page in the corpus
    page_visit = {}
    for p in corpus:
        page_visit[p] = 0
    page_visit[page] += 1   # increment the page visit for the first choice

    pages = list(corpus.keys())

    # for the remaining samples, we make choices based on the transition model of the first choise
    for i in range(n-1):
        weights = trans_model.values()
        page = random.choices(pages, weights=weights)[0]
        page_visit[page] += 1
        trans_model = transition_model(corpus=corpus, page=page, damping_factor=damping_factor)
    
    return {page: visit / n for page, visit in page_visit.items()}


def iterate_pagerank(corpus, damping_factor):
    """
    Return PageRank values for each page by iteratively updating
    PageRank values until convergence.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    N = len(corpus)
    pagerank = {page: 1 / N for page in corpus}
    convergence_threshold = 0.001   # threshold for convergence

    # Iterate until PageRank values converge
    while True:
        new_pagerank = {}
        for page in corpus:
            # Start with the random surfer factor
            new_rank = (1 - damping_factor) / N

            # Loop through all pages to find those that link to the current page
            for possible_linker in corpus:
                links = corpus[possible_linker]
                
                # If a page has no outgoing links, treat it as linking to all pages
                if not links:
                    links = corpus.keys()
                
                if page in links:
                    new_rank += damping_factor * (pagerank[possible_linker] / len(links))
            
            new_pagerank[page] = new_rank

        # Check for convergence
        converged = all(abs(new_pagerank[page] - pagerank[page]) < convergence_threshold for page in pagerank)

        pagerank = new_pagerank

        if converged:
            break

    return pagerank

if __name__ == "__main__":
    main()
