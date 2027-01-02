# -*- coding: utf-8 -*-
"""汇总 s3 全部场景。"""
from scenes_s3a import SCENES as A
from scenes_s3b import SCENES as B
from scenes_s3c import SCENES as C

SCENES = {}
SCENES.update(A)
SCENES.update(B)
SCENES.update(C)
