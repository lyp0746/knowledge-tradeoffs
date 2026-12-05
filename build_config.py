# -*- coding: utf-8 -*-
"""knowledge-tradeoffs 的构建配置（引擎见 _series/tools/bookkit/book.py）。"""

ROOT_NAME = 'knowledge-tradeoffs'

FRONT = [
    ('总纲\u3000现实中不存在无限', 'front_finitude.html', 'finitude'),
    ('序章\u3000四件小事，三句话', 'front_intro.html', 'intro'),
    ('零基础读法：连一个公式都不用看', 'front_zerobase.html', 'zerobase'),
    ('怎么读这本书：四种读者，四条路线', 'front_howto.html', 'howto'),
    ('六个核心一页速查', 'front_quick.html', 'quick'),
]

BACK = [
    ('尾声\u3000元学习：一本永远写不完的书', 'back_epilogue.html', 'apxe'),
    ('后记\u3000写给十年后的读者', 'back_postscript.html', 'apxp'),
    ('本系列（九本书）', 'back_series.html', 'apxs'),
    ('术语表\u3000大词变小词', 'back_glossary.html', 'apxg'),
    ('附录 E\u3000工具与清单', 'appendix_e.html', 'apxE'),
    ('附录 F\u3000否证线总表', 'appendix_f.html', 'apxF'),
]

# 特性开关：默认全关；打开即改变版式，改前先量页数
MERGE_PARAGRAPHS = False
FORMULA_LAB = False
FLOW_TABLES = False
PART_ART = False
EXTRA_TERMS = False

# 引擎读取的键名（小写）
merge_paragraphs = MERGE_PARAGRAPHS
formula_lab = FORMULA_LAB
flow_tables = FLOW_TABLES
part_art = PART_ART
extra_terms = EXTRA_TERMS
front = FRONT
back = BACK
