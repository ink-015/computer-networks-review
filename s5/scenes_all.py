# -*- coding: utf-8 -*-
"""汇总本段所有场景函数。"""
import scenes_s5  # noqa: F401

SCENES = {}
for m in (scenes_s5,):
    SCENES.update(m.SCENES)
