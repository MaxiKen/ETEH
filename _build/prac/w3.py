"""Week 3 tutor practicals: modules 3.1 - 3.10."""
import w3a
import w3b

MODULES = w3a.MODULES + w3b.MODULES

from pkit import apply_text  # noqa: E402
import t3  # noqa: E402

apply_text(MODULES, t3)

import x3  # noqa: E402

apply_text(MODULES, x3, prefix="X")

import p3  # noqa: E402

apply_text(MODULES, p3.P3)

import keep  # noqa: E402

keep.apply(MODULES, keep.KEEP3)

import i3  # noqa: E402

apply_text(MODULES, i3.LIVE)
