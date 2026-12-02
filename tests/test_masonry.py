import pytest
import web.masonry as mod

CASES = [
    ("msn_real_height", (1,)),
    ("msn_shortest_column", (1,)),
    ("msn_append_incremental", (1,)),
    ("msn_keep_position", (1,)),
    ("msn_expand_push", (1,)),
    ("msn_columns_on_resize", (1,)),
    ("load_masonry", (1,)),
    ("build_masonry", (1,)),
    ("render_masonry", (1,)),
    ("validate_masonry", (1,)),
    ("metrics_masonry", (1,)),
    ("audit_masonry", (1,)),
    ("fallback_masonry", (1,)),
    ("determinism_masonry", (1,)),
    ("replay_masonry", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
