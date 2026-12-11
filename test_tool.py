# Created and owned by Shoukhin.
import json
import pathlib
import tempfile
import unittest
from tool import compare,load_document
class Tests(unittest.TestCase):
    def test_order(self):
        self.assertTrue(compare({"a":1,"b":2},{"b":2,"a":1})["equal"])
    def test_types(self):
        r=compare({"a":True,"b":1},{"a":1,"b":1.0})
        self.assertEqual(r["counts"]["type_changed"],2)
    def test_nested(self):
        r=compare({"a":[1,2],"b":3},{"a":[1,4,5],"c":3})
        self.assertEqual(r["counts"],{"added":2,"removed":1,"value_changed":1,"type_changed":0})
    def test_redaction(self):
        r=compare({"private_key":"secret-one"},{"private_key":"secret-two"})
        self.assertNotIn("private_key",json.dumps(r))
        self.assertNotIn("secret",json.dumps(r))
    def test_pointer(self):
        r=compare({"a/b":{"~":0}},{"a/b":{"~":1}},True)
        self.assertEqual(r["changes"],[{"kind":"value_changed","path":"/a~1b/~0"}])
    def test_root(self):
        self.assertEqual(compare([],{},True)["changes"],[{"kind":"type_changed","path":""}])
    def test_nonfinite(self):
        for x in (float("nan"),float("inf")):
            with self.assertRaises(ValueError): compare(0,x)
    def test_duplicate_json(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/"test.json"
            p.write_text('{"a":1,"a":2}',encoding="utf-8")
            with self.assertRaises(ValueError): load_document(p)
    def test_overflow_json(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/"test.json"
            p.write_text('1e999',encoding="utf-8")
            with self.assertRaises(ValueError): compare(0,load_document(p))
