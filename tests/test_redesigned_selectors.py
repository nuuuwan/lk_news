import unittest

from bs4 import BeautifulSoup

from news_lk3.custom_newspapers.BBCComSinhala import BBCComSinhala
from news_lk3.custom_newspapers.LankadeepaLk import LankadeepaLk


class TestRedesignedSelectors(unittest.TestCase):
    def test_bbc_com_sinhala_parse_article_urls(self):
        html = """
        <main>
          <a href="https://www.bbc.com/sinhala/articles/cw8ddjqz29y3o">Story 1</a>
          <a href="https://www.bbc.com/sinhala/articles/cw8ddjqz29y3o">Story 1 dup</a>
          <a href="https://www.bbc.com/sinhala/topics/cg7267dz901t">Topic</a>
        </main>
        """
        urls = BBCComSinhala.parse_article_urls(BeautifulSoup(html, "html.parser"))
        self.assertEqual(urls, ["https://www.bbc.com/sinhala/articles/cw8ddjqz29y3o"])

    def test_lankadeepa_parse_urls_title_and_body(self):
        index_html = """
        <article class="cat-lead-story">
          <a href="https://www.lankadeepa.lk/latest_news/sample-story/1-702514">Lead</a>
          <a href="https://www.lankadeepa.lk/latest_news/1">Section</a>
        </article>
        """
        urls = LankadeepaLk.parse_article_urls(BeautifulSoup(index_html, "html.parser"))
        self.assertEqual(
            urls, ["https://www.lankadeepa.lk/latest_news/sample-story/1-702514"]
        )

        article_html = """
        <article>
          <h1 class="article-title sinhala-head mb-3">Sample Headline</h1>
          <div class="article-body sinhala-body">
            <p>First paragraph.</p>
            <p>Second paragraph.</p>
          </div>
        </article>
        """
        soup = BeautifulSoup(article_html, "html.parser")
        self.assertEqual(LankadeepaLk.parse_title(soup), "Sample Headline")
        self.assertEqual(
            LankadeepaLk.parse_body_lines(soup),
            ["First paragraph.", "Second paragraph."],
        )
