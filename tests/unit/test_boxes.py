import unittest

from vision_core import boxes


class TestBoxes(unittest.TestCase):
  def test_iou_return(self):
    a = [0,0,10,10]
    b = [0,0,10,10]
    self.assertIsInstance(boxes.iou(a, b), float)
  
  

if __name__ == '__main__':
  unittest.main()