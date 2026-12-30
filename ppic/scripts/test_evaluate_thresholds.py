"""Local tests for the deterministic threshold classifier; no network."""
import unittest
from evaluate_thresholds import evaluate

def make(row_id, total, minimum, **kw):
    return {"row_id":row_id, "verification":"verified", "stock_basis":"stok_total",
            "stok_total":total, "stock_qty":total, "batas_minimal":minimum, **kw}

class Thresholds(unittest.TestCase):
    def test_default_and_statuses(self):
        rows = [
            make(2,-3,5), make(3,0,5), make(4,4,10),
            make(5,10,10), make(6,12,8),
            make(7,12,8,stok_gudang_utama=0)
        ]
        out=evaluate({"rows":rows})
        self.assertEqual([r["status"] for r in out["rows"]],
                         ["NEGATIF","HABIS","DI BAWAH MINIMUM","BATAS MINIMUM","AMAN","AMAN"])
        self.assertEqual([r["kurang"] for r in out["rows"]],[8,5,6,0,0,0])
        self.assertEqual(out["summary"]["alert_rows"],4)
    def test_strict_and_zero(self):
        out=evaluate({"alert_when":"strict_below","rows":[make(2,10,10),make(3,0,0),make(4,2,0)]})
        self.assertEqual([r["alert"] for r in out["rows"]],[False,False,False])
        self.assertEqual(out["rows"][1]["status"],"HABIS")
    def test_unverified_and_invalid(self):
        rows=[make(2,None,5),make(3,10,-1),make(4,3,None),make(5,3,1.5),
              {"row_id":6,"batas_minimal":5,"verification":"sku_ambiguous","reason":"Jenis belum pasti"},
              make(7,3,5,stock_basis="stok_gudang_utama"),
              make(8,3,5,stock_qty=4),make(9,True,5),make(10,2.5,5)]
        out=evaluate({"rows":rows})
        self.assertEqual(out["summary"]["unverified_rows"],len(rows))
        self.assertEqual(out["summary"]["alert_rows"],0)
        self.assertTrue(all(r["stok_total"] is None and r["alert"] is None and r["kurang"] is None for r in out["rows"]))
    def test_string_threshold_and_duplicate_sku_rows(self):
        out=evaluate({"rows":[make(2,5," 10 ",kodebarang="S1"),
                               make(3,5,3,kodebarang="S1")]})
        self.assertEqual(out["summary"]["total_rows"],2)
        self.assertEqual(out["summary"]["alert_rows"],1)
        self.assertEqual([r["kurang"] for r in out["rows"]],[5,0])
    def test_duplicate_row_id_rejected(self):
        with self.assertRaises(ValueError):
            evaluate({"rows":[make(2,5,10),make(2,5,10)]})
    def test_invalid_mode_rejected(self):
        with self.assertRaises(ValueError):
            evaluate({"alert_when":"maybe","rows":[]})

if __name__=="__main__":
    unittest.main()
