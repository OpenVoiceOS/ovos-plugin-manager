"""A failed stream extraction is logged without the text of the exception."""
import logging
import unittest
from unittest.mock import patch

from ovos_plugin_manager.ocp import StreamHandler
from ovos_plugin_manager.templates.ocp import OCPStreamExtractor

URL = "https://user:PASSWORD1@example.com/PATHKEY2/live.m3u8?token=SECRET3"


class FailingExtractor(OCPStreamExtractor):
    @property
    def supported_seis(self):
        return ["fail"]

    def validate_uri(self, uri):
        return True

    def extract_stream(self, uri, video=True):
        try:
            raise ConnectionError(f"no route to {uri}")
        except ConnectionError as e:
            raise RuntimeError(f"403 Client Error for url: {uri}") from e


class TestFailedExtractionLog(unittest.TestCase):
    def _logged(self, uri):
        """The records of the failed extraction, formatted as a log file has them."""
        with patch("ovos_plugin_manager.ocp.find_ocp_plugins",
                   return_value={"ovos-ocp-failing-plugin": FailingExtractor}):
            handler = StreamHandler()
        logger = logging.getLogger(self.id())
        with patch("ovos_plugin_manager.ocp.LOG", logger), \
                self.assertLogs(logger, "DEBUG") as logs:
            result = handler.extract_stream(uri)
        # the stream still goes to the player as it came
        self.assertEqual(result, {"uri": uri})
        return [(r.levelname, logging.Formatter().format(r)) for r in logs.records]

    def test_the_log_has_no_part_of_the_url(self):
        for uri in (URL, "fail//" + URL):
            with self.subTest(uri=uri):
                text = "\n".join(text for _, text in self._logged(uri))
                for secret in ("PASSWORD1", "PATHKEY2", "SECRET3"):
                    self.assertNotIn(secret, text)

    def test_the_error_names_the_plugin_and_the_exception(self):
        errors = [text for level, text in self._logged(URL) if level == "ERROR"]
        self.assertEqual(errors, ["ovos-ocp-failing-plugin failed to extract a stream: RuntimeError"])

    def test_the_debug_log_has_the_stack(self):
        debug = [text for level, text in self._logged(URL) if level == "DEBUG"]
        self.assertEqual(len(debug), 1)
        self.assertIn("in extract_stream", debug[0])


if __name__ == "__main__":
    unittest.main()
