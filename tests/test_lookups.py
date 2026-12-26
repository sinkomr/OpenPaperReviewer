"""Tests for the scripts that contact the registries. No network: verify.fetch is replaced.

Run with: python3 -m unittest discover -s tests
"""
import importlib.util
import io
import json
import os
import tempfile
import unittest
import urllib.error
import urllib.parse
from pathlib import Path
from unittest import mock

SCRIPTS = Path(__file__).resolve().parents[1] / "plugin" / "skills" / "open-paper-reviewer" / "scripts"


def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def http_error(url, code, headers=None):
    return urllib.error.HTTPError(url, code, "", headers or {}, io.BytesIO())


class Registries:
    """Stands in for fetch(): answers from small tables and records every URL asked for."""

    def __init__(self, dois=(), arxiv=(), openalex=None, files=None, fail=None):
        self.dois, self.arxiv, self.openalex, self.files = set(dois), dict(arxiv), openalex or [], files or {}
        self.fail = list(fail or [])  # exceptions to raise first, one per request
        self.urls = []

    @staticmethod
    def message(doi):
        return {"DOI": doi.lower(), "title": ["A title"], "author": [{"family": "Smith"}, {"family": "Jones"}],
                "issued": {"date-parts": [[2020]]}, "container-title": ["J. Test"],
                "updated-by": [{"type": "retraction", "DOI": "10.1/notice"}] if doi.endswith("retracted") else []}

    def atom(self, identifiers):
        entries = "".join(
            f"<entry><id>http://arxiv.org/abs/{i}v2</id><published>2020-01-01T00:00:00Z</published>"
            f"<title>{self.arxiv[i]}</title><author><name>Ann Smith</name></author></entry>" for i in identifiers)
        return f'<feed xmlns="http://www.w3.org/2005/Atom">{entries}</feed>'.encode()

    def __call__(self, url, timeout, retries=2):
        self.urls.append(url)
        if self.fail:
            raise self.fail.pop(0)
        parts = urllib.parse.urlsplit(url)
        query = dict(urllib.parse.parse_qsl(parts.query))
        if parts.netloc == "api.crossref.org":
            if "filter" in query:
                asked = [term[len("doi:"):] for term in query["filter"].split(",")]
                return json.dumps({"message": {"items": [self.message(d) for d in reversed(asked) if d in self.dois]}}).encode()
            doi = urllib.parse.unquote(parts.path[len("/works/"):])
            if doi not in self.dois and not doi.startswith("10.1000/alias"):
                raise http_error(url, 404)
            return json.dumps({"message": self.message(doi)}).encode()
        if parts.netloc == "export.arxiv.org":
            if "search_query" in query:
                return self.atom(self.arxiv)
            asked = query["id_list"].split(",")
            if any(i.startswith("bad-id") for i in asked):
                raise http_error(url, 400)
            return self.atom([i for i in reversed(asked) if i in self.arxiv])
        if parts.netloc == "api.openalex.org":
            return json.dumps({"results": self.openalex}).encode()
        if url in self.files:
            return self.files[url]
        raise http_error(url, 404)


class LookupCase(unittest.TestCase):
    def setUp(self):
        self.copies = load("open_copies")
        self.verify = self.copies.verify
        environment = {k: v for k, v in os.environ.items() if k != "OPR_RECORD_CACHE"}
        for patcher in (mock.patch.object(self.verify.time, "sleep"), mock.patch.dict(os.environ, environment, clear=True)):
            patcher.start()
            self.addCleanup(patcher.stop)

    def use(self, **tables):
        registries = Registries(**tables)
        self.verify.fetch = registries
        return registries


class VerifyCitations(LookupCase):
    def run_entries(self, *identifiers):
        entries = []
        for number, identifier in enumerate(identifiers):
            kind, value = self.verify.parse_identifier(identifier)
            entries.append((str(number), "A. Smith, A title (2020)", kind, value))
        return self.verify.run(entries, 1)

    def test_many_records_take_one_request_per_registry(self):
        dois = [f"10.1000/x{n}" for n in range(40)]
        arxiv = {f"2001.{n:05d}": "A title" for n in range(30)}
        registries = self.use(dois=dois, arxiv=arxiv)
        results = self.run_entries(*("doi:" + d for d in dois), *("arXiv:" + a for a in arxiv))
        self.assertEqual({r["result"] for r in results}, {"matches"})
        self.assertEqual([r["id"] for r in results], [str(n) for n in range(70)])
        self.assertEqual(len(registries.urls), 2)

    def test_large_lists_are_split(self):
        dois = [f"10.1000/x{n}" for n in range(self.verify.BATCH_SIZE + 2)]
        registries = self.use(dois=dois)
        self.run_entries(*("doi:" + d for d in dois))
        self.assertEqual(len(registries.urls), 2)

    def test_batch_and_single_lookups_give_the_same_record(self):
        self.use(dois=["10.1000/a", "10.1000/retracted"])
        batch = self.run_entries("doi:10.1000/a", "doi:10.1000/retracted")
        single = [self.run_entries("doi:10.1000/a")[0], self.run_entries("doi:10.1000/retracted")[0]]
        self.assertEqual([r["record"] for r in batch], [r["record"] for r in single])
        self.assertIn("retraction (doi:10.1/notice)", batch[1]["detail"])

    def test_a_record_missing_from_the_batch_is_looked_up_alone(self):
        self.use(dois=["10.1000/a"])
        results = self.run_entries("doi:10.1000/a", "doi:10.1000/alias", "doi:10.1000/none")
        self.assertEqual([r["result"] for r in results], ["matches", "matches", "not found"])

    def test_case_and_commas_in_a_doi(self):
        self.use(dois=["10.1000/ABC", "10.1000/a,b", "10.1000/c"])
        results = self.run_entries("doi:10.1000/ABC", "doi:10.1000/a,b", "doi:10.1000/c")
        self.assertEqual({r["result"] for r in results}, {"matches"})

    def test_one_malformed_identifier_does_not_spoil_the_batch(self):
        good = {f"2001.0000{n}": "A title" for n in range(4)}
        self.use(arxiv=good)
        results = self.run_entries(*("arXiv:" + a for a in good), "arXiv:bad-id/0000000")
        self.assertEqual([r["result"] for r in results], ["matches"] * 4 + ["lookup failed"])
        self.assertNotIn("tried again", results[-1]["detail"])

    def test_a_failed_batch_is_tried_again_at_the_end(self):
        registries = self.use(dois=["10.1000/a", "10.1000/b"], fail=[TimeoutError("timed out")])
        results = self.run_entries("doi:10.1000/a", "doi:10.1000/b")
        self.assertEqual({r["result"] for r in results}, {"matches"})
        self.assertEqual(len(registries.urls), 2)

    def test_a_lookup_that_keeps_failing_is_reported_as_failed_not_as_not_found(self):
        self.use(dois=["10.1000/a", "10.1000/b"], fail=[http_error("u", 429), http_error("u", 429)])
        results = self.run_entries("doi:10.1000/a", "doi:10.1000/b")
        self.assertEqual({r["result"] for r in results}, {"lookup failed"})
        self.assertIn("HTTP 429", results[0]["detail"])

    def test_the_wait_a_registry_asks_for_is_kept_within_a_limit(self):
        for asked, low, high in (("30", 30, 35), ("9999", 60, 65), ("Wed, 21 Oct 2026 07:28:00 GMT", 5, 10), (None, 5, 10)):
            with self.subTest(asked=asked):
                delay = self.verify._retry_delay(http_error("u", 429, {"Retry-After": asked} if asked else {}), 0)
                self.assertTrue(low <= delay <= high, delay)

    def test_shared_cache_saves_the_second_request(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(os.environ, {"OPR_RECORD_CACHE": tmp}):
            registries = self.use(dois=["10.1000/a", "10.1000/b"])
            first = self.run_entries("doi:10.1000/a", "doi:10.1000/b")
            self.assertEqual(first, self.run_entries("doi:10.1000/a", "doi:10.1000/b"))
            self.assertEqual(len(registries.urls), 1)


def openalex_work(doi, title, *copies):
    return {"doi": "https://doi.org/" + doi, "title": title, "authorships": [{"author": {"display_name": "Ann Smith"}}],
            "locations": [{"is_oa": True, "pdf_url": url, "source": {"display_name": "Repo"}, "version": "submittedVersion"} for url in copies]}


class OpenCopies(LookupCase):
    def test_index_first_and_one_title_search_for_the_rest(self):
        registries = self.use(
            openalex=[openalex_work("10.1000/a", "Listed work", "https://arxiv.org/pdf/2001.00001"),
                      openalex_work("10.1000/b", "Quantum <i>oscillations</i> in layered crystals"),
                      openalex_work("10.1000/c", "Something entirely different about magnets")],
            arxiv={"2001.00002": "Quantum oscillations in layered crystals"})
        a, b, c = self.copies.find([{"id": x, "identifier": f"doi:10.1000/{x}"} for x in "abc"], 1)
        self.assertEqual([copy["url"] for copy in a["copies"]], ["https://arxiv.org/pdf/2001.00001"])
        self.assertNotIn("arXiv title search", a["searches"])
        self.assertEqual([copy["url"] for copy in b["copies"]], ["https://arxiv.org/abs/2001.00002"])
        self.assertIn("confirm", b["copies"][0]["version"])
        self.assertEqual(c["searches"]["arXiv title search"], "0 candidates")
        self.assertEqual(len(registries.urls), 2)

    def test_a_failed_search_is_not_reported_as_none(self):
        self.use(openalex=[openalex_work("10.1000/b", "Quantum oscillations in layered crystals")])
        real = self.verify.fetch
        def refuse_arxiv(url, timeout, retries=2):
            if "arxiv" in url:
                raise http_error(url, 429)
            return real(url, timeout)
        self.verify.fetch = refuse_arxiv
        result = self.copies.find([{"id": "b", "identifier": "doi:10.1000/b"}], 1)[0]
        self.assertIn("failed", result["searches"]["arXiv title search"])

    def test_pdf_comes_from_the_bucket_and_falls_back_to_arxiv(self):
        base = "https://storage.googleapis.com/arxiv-dataset/arxiv/"
        with tempfile.TemporaryDirectory() as tmp:
            self.use(files={base + "arxiv/pdf/2001/2001.00001v2.pdf": b"%PDF-bucket",
                            base + "cond-mat/pdf/0410/0410550v1.pdf": b"%PDF-old",
                            "https://arxiv.org/pdf/2001.00009v1": b"%PDF-arxiv"})
            for identifier, name, content in (("2001.00001v2", "2001.00001v2.pdf", b"%PDF-bucket"),
                                              ("arXiv:cond-mat/0410550v1", "cond-mat_0410550v1.pdf", b"%PDF-old"),
                                              ("2001.00009v1", "2001.00009v1.pdf", b"%PDF-arxiv")):
                with self.subTest(identifier=identifier):
                    path, _ = self.copies.get_pdf(identifier, Path(tmp), 1)
                    self.assertEqual((path.name, path.read_bytes()), (name, content))

    def test_a_wrong_version_is_explained(self):
        self.use()
        with tempfile.TemporaryDirectory() as tmp, self.assertRaisesRegex(ValueError, "leave the version off"):
            self.copies.get_pdf("2001.00001v7", Path(tmp), 1)

    def test_pdf_refuses_what_is_not_an_identifier_or_not_a_pdf(self):
        self.use(files={"https://arxiv.org/pdf/2001.00009v1": b"<html>"})
        with tempfile.TemporaryDirectory() as tmp:
            for identifier in ("../../etc/passwd", "2001.00009v1", "2001.00001/../x"):
                with self.subTest(identifier=identifier), self.assertRaises(ValueError):
                    self.copies.get_pdf(identifier, Path(tmp), 1)
            self.assertEqual(list(Path(tmp).iterdir()), [])


if __name__ == "__main__":
    unittest.main()
