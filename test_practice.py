import sys
import unittest
if __name__ == "__main__" and "--reference" in sys.argv:
    sys.argv.remove("--reference")
    import reference as candidate
else:
    import starter as candidate


class Practice(unittest.TestCase):
    def test_receipts(self):
        for data, result in [("", {}), ("A:3|B:0|A:04", {"A": 7, "B": 0}),
                             ("AU:999999|AU:1", {"AU": 1000000})]:
            self.assertEqual(candidate.receipts(data), result)
        for data in ["a:1", "A:-2", "A:1|", "A:1:2", ":1", "A:", "A:１２", "A:1000000"]:
            with self.subTest(data=data), self.assertRaises(ValueError):
                candidate.receipts(data)

    def test_grid(self):
        for board, pos, result in [
            (["RRB","RBR","BBR"], (0,0), ["..B",".BR","BBR"]),
            (["."], (0,0), ["."]), (["X"], (0,0), ["."]),
            (["AB","BA"], (1,1), ["AB","B."])]:
            before = board.copy()
            self.assertEqual(candidate.grid(board, *pos), result)
            self.assertEqual(board, before)

    def test_meeting(self):
        for board, point in [(["A..B"], (0,1)), (["AB"], None),
                             (["A#B",".#."], None), (["A#B","..."], (1,1)),
                             (["A..","...","..B"], (0,2))]:
            self.assertEqual(candidate.meeting(board), point)

    def test_alert(self):
        for times, k, w, result in [([],1,1,None), ([0,60],2,60,None),
                                   ([0,60,61],2,60,61), ([0],1,5,0),
                                   ([1,1,1],3,1,1), ([1,2],3,2,None)]:
            self.assertEqual(candidate.alert(times,k,w), result)


if __name__ == "__main__":
    unittest.main()
