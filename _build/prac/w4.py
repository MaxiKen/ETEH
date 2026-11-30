"""Week 4 tutor practicals: modules 4.1 - 4.14 (the 4.10 Audit Case is not part of the practicals)."""
import w4a
import w4b

MODULES = w4a.MODULES + w4b.MODULES

from pkit import apply_text  # noqa: E402
import t4  # noqa: E402

apply_text(MODULES, t4)

import x4  # noqa: E402

apply_text(MODULES, x4, prefix="X")

import p4  # noqa: E402

apply_text(MODULES, p4.P4)

import keep  # noqa: E402

keep.apply(MODULES, keep.KEEP4)

import i4  # noqa: E402

apply_text(MODULES, i4.LIVE)
