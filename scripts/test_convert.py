import unittest

from convert import match_item


class MatchItemTest(unittest.TestCase):
    def test_matching_scope(self):
        self.assertEqual(match_item("private", "router.asus.com"), ("domain", "router.asus.com"))
        self.assertEqual(match_item("private", "+.home.arpa"), ("domain_suffix", "home.arpa"))
        self.assertEqual(match_item("telegramcidr", "2001:b28:f23c::/47"), ("ip_cidr", "2001:b28:f23c::/47"))
        self.assertEqual(match_item("applications", "PROCESS-NAME,Surge 4"), ("process_name", "Surge 4"))

    def test_unsupported_input(self):
        for name, item in [("direct", "*.example.com"), ("lancidr", "10.0.0.0/99"),
                           ("applications", "PROCESS-PATH,/bin/test")]:
            with self.subTest(name=name, item=item), self.assertRaises(ValueError):
                match_item(name, item)
