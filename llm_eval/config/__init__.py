"""LLM比較実験用の設定モジュール群。

このモジュールは、LLM比較実験で用いるモデル設定および
シナリオ設定サブモジュールをまとめて公開します。

主な仕様:
- モデルに依存しない共通設定と、モデル固有の識別子・単価などを分離する。
- 評価シナリオ（プロンプト群）をPythonコードとして定義し、
  Notebookやスクリプトから簡単に利用できるようにする。

制限事項:
- 単価や最新モデルIDは、暫定値または未設定として扱われる可能性がある。

将来の改善点 (TODO):
- 外部設定ファイル（例: YAML / JSON）から設定を読み込めるようにする。
"""

from .models import ModelConfig, load_default_model_configs
from .scenarios import EvaluationScenario, load_default_scenarios

__all__ = [
    "ModelConfig",
    "load_default_model_configs",
    "EvaluationScenario",
    "load_default_scenarios",
]
