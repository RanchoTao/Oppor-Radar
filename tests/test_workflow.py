from pathlib import Path


def test_daily_workflow_keeps_database_in_actions_cache():
    """数据库不再提交进仓库（GitHub 单文件上限 100MB），改由 Actions 缓存保存。"""
    for name in ("daily.yml", "refresh.yml"):
        workflow = Path(".github/workflows", name).read_text(encoding="utf-8")
        assert "git add -f data/opportunities.sqlite3" not in workflow
        assert "actions/cache/restore@v4" in workflow
        assert "actions/cache/save@v4" in workflow
        assert workflow.index("cache/restore") < workflow.index("src.scheduler.run_daily") < workflow.index("cache/save")
    daily = Path(".github/workflows/daily.yml").read_text(encoding="utf-8")
    assert "permissions:\n  contents: write" in daily
