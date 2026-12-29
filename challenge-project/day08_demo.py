import argparse
from pathlib import Path
from time import perf_counter

from studybuddy.chains import summarise
from studybuddy.loaders import load_all, load_web

DATA = Path(__file__).parent / "data"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", help="Small trusted HTTPS page, defaults to bundled HTML")
    parser.add_argument("--inspect", action="store_true", help="No model requests")
    args = parser.parse_args()
    docs = load_all(DATA)
    web = load_web(args.url or DATA / "recursion.html")
    pdf = [d for d in docs if "page" in d.metadata]
    texts = [d for d in docs if "page" not in d.metadata]
    for label, group in [("PDF", pdf), ("Text", texts), ("Web", web)]:
        print(label, len(group))
        for d in group:
            print(d.metadata)
    if not args.inspect:
        if len(web[0].page_content) > 8000:
            print("Using only the first 8000 characters of the web page.")
            web[0].page_content = web[0].page_content[:8000]
        for label, group, method in [("Web", web, "stuff"), ("PDF", pdf, "map-reduce"),
                                     ("PDF baseline", pdf, "stuff")]:
            start = perf_counter()
            result = summarise(group, method)
            print(label, method, round(perf_counter() - start, 3), "seconds", result, sep="\n")


if __name__ == "__main__":
    main()
