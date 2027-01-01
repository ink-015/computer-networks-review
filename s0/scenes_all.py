# -*- coding: utf-8 -*-
"""汇总本段所有场景函数。"""
import scenes_s0  # noqa: F401

SCENES = {}
for m in (scenes_s0,):
    SCENES.update(m.SCENES)
