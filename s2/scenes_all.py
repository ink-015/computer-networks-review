# -*- coding: utf-8 -*-
"""汇总本段所有场景函数。"""
import scenes_s2a, scenes_s2b, scenes_s2c  # noqa: F401

SCENES = {}
for m in (scenes_s2a, scenes_s2b, scenes_s2c):
    SCENES.update(m.SCENES)
