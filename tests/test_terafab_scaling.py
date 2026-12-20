import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "engine"))
from terafab_scaling import TerafabScalingEngine, cp

class ChunkTests(unittest.TestCase):
    def test_2d_tiles_cover_all_cells(self):
        eng = TerafabScalingEngine(tile_dim=2)
        tiles = list(eng._chunk_data([[1,2,3],[4,5,6],[7,8,9]]))
        self.assertEqual(sorted(v for t in tiles for row in t for v in row), list(range(1,10)))
        self.assertTrue(all(len(t) <= 2 and all(len(r) <= 2 for r in t) for t in tiles))
    def test_1d_chunks(self):
        eng = TerafabScalingEngine(tile_dim=2)
        self.assertEqual(list(eng._chunk_data([1,2,3])), [[1,2],[3]])
    def test_gpu_path_fails_closed_without_cupy(self):
        if cp is not None: self.skipTest("cupy present")
        with self.assertRaises(RuntimeError):
            TerafabScalingEngine().stream_to_blackwell([[1]])
    def test_kernel_not_faked(self):
        with self.assertRaises(NotImplementedError):
            TerafabScalingEngine()._invoke_kernel([[1]])

if __name__ == "__main__":
    unittest.main()
