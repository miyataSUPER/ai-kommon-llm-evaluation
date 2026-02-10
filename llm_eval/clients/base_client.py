"""LLM比較実験用の共通クライアントインターフェース定義モジュール。

このモジュールでは、Gemini / Claude / GPT など個別サービスに依存しない
共通のクライアントインターフェースとレスポンス構造を定義します。

主な仕様:
- すべてのLLMクライアントは `BaseLlmClient` を継承して実装する。
- 応答テキストだけでなく、トークン数やレイテンシ計測結果も
  `LlmResponse` データクラスで一元的に扱う。

制限事項:
- 各プロバイダ固有の追加メタデータ（例: ストップ理由など）は本モジュールでは扱わない。

将来の改善点 (TODO):
- ストップ理由やエラーステータスなどの詳細メタデータを表現するフィールドを追加する。
- 複数ターンの対話履歴を保持するためのヘルパーの導入。
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol, runtime_checkable


@dataclass
class LlmResponse:
    """LLMからの単一応答を表現するデータクラス。

    属性:
        text (str):
            モデルから返却された応答テキスト全文。
        input_tokens (int):
            推定される入力トークン数。
        output_tokens (int):
            推定される出力トークン数。
        latency_ms (float):
            リクエスト開始から応答完了までの実測時間（ミリ秒）。
    """

    text: str
    input_tokens: int
    output_tokens: int
    latency_ms: float


@runtime_checkable
class BaseLlmClient(Protocol):
    """LLMクライアント実装が満たすべき共通インターフェース。

    すべてのクライアント実装は、このプロトコルを満たすクラスとして実装し、
    Notebookや実験ランナーからは型を意識せず同様に扱えるようにする。
    """

    def get_model_name(self) -> str:
        """利用しているモデルの論理名を返すメソッド。

        戻り値:
            str: モデルの論理名（例: "gemini-3-latest"）。
        """

    def generate(self, prompt: str) -> LlmResponse:
        """与えられたプロンプトに対して1回の応答を生成するメソッド。

        引数:
            prompt (str):
                モデルに与える日本語プロンプト文字列。

        戻り値:
            LlmResponse:
                応答テキストおよびトークン数・レイテンシ情報を含むレスポンス。

        例外:
            実装クラスによっては、ネットワークエラーや認証エラーなどの
            例外を送出する可能性がある。
        """
