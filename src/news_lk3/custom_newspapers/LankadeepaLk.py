import re

from news_lk3.core import AbstractNewsPaper

ARTICLE_URL_PATTERN = re.compile(
    r"^https://www\.lankadeepa\.lk/[a-z_]+/.+/\d+-\d+$"
)


class LankadeepaLk(AbstractNewsPaper):
    @classmethod
    def get_original_lang(cls):
        return "si"

    @classmethod
    def get_index_urls(cls):
        return [
            "https://www.lankadeepa.lk/latest_news/1",
            "https://www.lankadeepa.lk/feature/2",
            "https://www.lankadeepa.lk/politics/13",
            "https://www.lankadeepa.lk/editorial/117",
        ]

    @classmethod
    def parse_article_urls(cls, soup):
        article_urls = []
        seen = set()
        for a in soup.find_all("a", href=ARTICLE_URL_PATTERN):
            article_url = a.get("href")
            if article_url and article_url not in seen:
                seen.add(article_url)
                article_urls.append(article_url)
        return article_urls

    @classmethod
    def parse_title(cls, soup):
        title_el = soup.find("h1", {"class": "article-title"}) or soup.find(
            "h3", {"class": "f1-l-3 cl2 p-b-0 respon2"}
        )
        assert title_el, "[parse_title] no title element"
        return title_el.text.strip()

    @classmethod
    def parse_body_lines(cls, soup):
        div_body = soup.find("div", {"class": "article-body"}) or soup.find(
            "div", {"class": "header inner-content p-b-20"}
        )
        assert div_body, "[parse_body_lines] no article body"
        return [
            line.strip()
            for line in div_body.text.strip().split("\n")
            if line.strip()
        ]
