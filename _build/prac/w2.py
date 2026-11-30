"""Week 2 tutor practicals: modules 2.1 - 2.11."""
import w2a

MODULES = list(w2a.MODULES)
try:
    import w2b
    MODULES += w2b.MODULES
except ImportError:
    pass
try:
    import w2c
    MODULES += w2c.MODULES
except ImportError:
    pass

from pkit import apply_text  # noqa: E402
import t2  # noqa: E402

apply_text(MODULES, t2)
import x2  # noqa: E402

apply_text(MODULES, x2, prefix="X")

import p2  # noqa: E402

apply_text(MODULES, p2.P2)

import keep  # noqa: E402

keep.apply(MODULES, keep.KEEP2)

import i2  # noqa: E402

apply_text(MODULES, i2.LIVE)
