""" from langchain_community.document_loaders import WebBaseLoader

static_loader = WebBaseLoader("https://quotes.toscrape.com/")
static_docs = static_loader.load()

print(len(static_docs))
print(static_docs[0].metadata) """





from bs4 import BeautifulSoup
from langchain_community.document_loaders import RecursiveUrlLoader

crawler_loader = RecursiveUrlLoader(
    url="https://docs.python.org/3/tutorial/index.html",
    max_depth=2,
    extractor=lambda html: BeautifulSoup(html, "html.parser").get_text(strip=True),
    prevent_outside=True
)
crawled_docs = crawler_loader.load()

print(len(crawled_docs))




from langchain_community.document_loaders import PlaywrightURLLoader

dynamic_loader = PlaywrightURLLoader(
    urls=["https://quotes.toscrape.com/js/"],
    remove_selectors=["header", "footer", "nav"]
)
dynamic_docs = dynamic_loader.load()

print(len(dynamic_docs))