"""Teste de fumaça: o dashboard abre sem erros (usa o banco gerado pelo pipeline)."""

from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

RAIZ = Path(__file__).resolve().parent.parent

pytestmark = pytest.mark.skipif(
    not (RAIZ / "data" / "economia.duckdb").exists(),
    reason="rode src/pipeline.py antes para gerar o banco",
)


def test_dashboard_abre_sem_erros():
    app = AppTest.from_file(str(RAIZ / "src" / "dashboard.py"), default_timeout=30).run()
    assert not app.exception
    assert len(app.metric) == 3
