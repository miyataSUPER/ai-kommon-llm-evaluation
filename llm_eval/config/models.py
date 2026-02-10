"""LLM比較実験で利用するモデル設定定義モジュール。

このモジュールでは、Gemini / Claude / GPT 系モデルの
モデル名・識別子・料金情報などを表現するデータクラスを定義し、
デフォルト設定を読み込むための関数を提供します。

主な仕様:
- 各モデルを `ModelConfig` データクラスで表現する。
- モデルIDや課金単価は環境変数や外部設定で後から上書きできるよう、
  本モジュールではあくまで「デフォルト候補」として扱う。

制限事項:
- 実際の課金単価や最新モデルIDは、必ず公式ドキュメントを参照して更新する必要がある。

将来の改善点 (TODO):
- 単価情報をAPIバージョンごとに保持し、履歴管理できるようにする。
- 通貨単位や小数点以下の扱いをより厳密に定義する。
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class ModelConfig:
    """LLMモデル1つ分の設定情報を表現するデータクラス。

    属性:
        provider (str):
            モデル提供元。例: "gemini", "claude", "gpt" など。
        name (str):
            モデルの論理名。例: "gemini-3", "claude-4.5-sonnet" など。
        model_id (str):
            実際のAPIで利用するモデルID文字列。
            例: "gpt-4.1-mini" など（ここでは暫定文字列とする）。
        input_price_per_million (Optional[float]):
            入力トークン100万トークンあたりの料金（USD想定）。
            不明な場合は None を許容する。
        output_price_per_million (Optional[float]):
            出力トークン100万トークンあたりの料金（USD想定）。
            不明な場合は None を許容する。
    """

    provider: str
    name: str
    model_id: str
    input_price_per_million: Optional[float] = None
    output_price_per_million: Optional[float] = None


def load_default_model_configs() -> list[ModelConfig]:
    """デフォルトのモデル設定一覧を読み込む関数。

    戻り値:
        list[ModelConfig]:
            LLM比較実験で利用する候補モデル設定のリスト。

    備考:
        - ここで定義するモデルIDや単価はあくまでプレースホルダーであり、
          実際の値は公式ドキュメントに基づいて別途更新する必要がある。
        - main.ipynb や他スクリプト側で、このリストを基に
          有効・無効を切り替えることを想定している。
    """
    return [
        ModelConfig(
            provider="gemini",
            name="Gemini 2.5 Flash",
            model_id="gemini-2.5-flash-preview-05-20",
            input_price_per_million=0.15,
            output_price_per_million=0.60,
        ),
        ModelConfig(
            provider="claude",
            name="Claude Sonnet 4.5",
            model_id="claude-sonnet-4-5-20250929",
            input_price_per_million=3.00,
            output_price_per_million=15.00,
        ),
        ModelConfig(
            provider="gpt",
            name="GPT-4.1",
            model_id="gpt-4.1",
            input_price_per_million=2.00,
            output_price_per_million=8.00,
        ),
    ]
