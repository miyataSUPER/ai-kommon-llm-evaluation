"""LLM比較実験の実行ロジックを提供するモジュール。

このモジュールでは、モデル設定・シナリオ定義・LLMクライアントを受け取り、
全組み合わせの実験を実行して結果をまとめる関数を提供します。

主な仕様:
- 各モデル × 各シナリオに対して1回ずつプロンプトを投げ、
  応答テキスト・トークン数・レイテンシを収集する。
- 現段階では、実際のAPIクライアント実装が未確定のため、
  Notebookからはダミークライアントを注入して挙動確認できるようにする。

制限事項:
- 永続化（ファイル保存など）は本モジュールでは行わず、
  Notebook側または別ユーティリティに任せる。

将来の改善点 (TODO):
- 実験結果をCSV/JSONに書き出すヘルパー関数の追加。
- 並列実行やリトライ戦略の実装。
"""

from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Iterable, List, Dict, Any

from llm_eval.clients.base_client import BaseLlmClient, LlmResponse
from llm_eval.config.models import ModelConfig
from llm_eval.config.scenarios import EvaluationScenario


@dataclass
class ExperimentResult:
    """単一の (モデル, シナリオ) 組み合わせに対する実験結果を表現するデータクラス。

    属性:
        model_name (str):
            使用したモデルの論理名。
        provider (str):
            モデル提供元（"gemini" / "claude" / "gpt" など）。
        scenario_id (str):
            実行したシナリオID。
        category (str):
            シナリオのカテゴリ（基礎技術・戦術判断など）。
        sport (str):
            シナリオの競技種別。
        prompt (str):
            実際にモデルに投げたプロンプト文字列。
        response_text (str):
            モデルから返却された応答テキスト。
        input_tokens (int):
            推定入力トークン数。
        output_tokens (int):
            推定出力トークン数。
        latency_ms (float):
            応答レイテンシ（ミリ秒）。
    """

    model_name: str
    provider: str
    scenario_id: str
    category: str
    sport: str
    prompt: str
    response_text: str
    input_tokens: int
    output_tokens: int
    latency_ms: float


def run_all_experiments(
    model_configs: Iterable[ModelConfig],
    scenarios: Iterable[EvaluationScenario],
    client_factory_map: Dict[str, BaseLlmClient],
) -> List[ExperimentResult]:
    """すべてのモデルとシナリオの組み合わせで実験を実行する関数。

    引数:
        model_configs (Iterable[ModelConfig]):
            実験対象とするモデル設定の反復可能オブジェクト。
        scenarios (Iterable[EvaluationScenario]):
            実験対象とする評価シナリオ定義の反復可能オブジェクト。
        client_factory_map (Dict[str, BaseLlmClient]):
            provider名またはモデル名をキーとし、対応するクライアントインスタンスを
            返すためのマッピング。
            ここでは簡略化のため「すでに初期化済みインスタンス」を渡す形式とする。

    戻り値:
        List[ExperimentResult]:
            実行されたすべての (モデル, シナリオ) 組み合わせに対する結果リスト。

    例外:
        - 指定された provider に対応するクライアントが `client_factory_map` に存在しない場合、
          KeyError を送出する。
    """
    results: List[ExperimentResult] = []

    for model in model_configs:
        if model.provider not in client_factory_map:
            raise KeyError(
                f"モデルプロバイダ '{model.provider}' に対応するクライアントが "
                f"client_factory_map に存在しません。"
            )

        client: BaseLlmClient = client_factory_map[model.provider]

        for scenario in scenarios:
            llm_response: LlmResponse = client.generate(scenario.prompt)

            result = ExperimentResult(
                model_name=model.name,
                provider=model.provider,
                scenario_id=scenario.scenario_id,
                category=scenario.category,
                sport=scenario.sport,
                prompt=scenario.prompt,
                response_text=llm_response.text,
                input_tokens=llm_response.input_tokens,
                output_tokens=llm_response.output_tokens,
                latency_ms=llm_response.latency_ms,
            )
            results.append(result)

    return results


def experiment_results_to_dicts(
    results: Iterable[ExperimentResult],
) -> List[Dict[str, Any]]:
    """実験結果のリストを辞書リストに変換するユーティリティ関数。

    引数:
        results (Iterable[ExperimentResult]):
            実験結果の反復可能オブジェクト。

    戻り値:
        List[Dict[str, Any]]:
            各 `ExperimentResult` を辞書化したリスト。
            CSVやJSONへの保存、およびPandas DataFrame化などに利用できる。
    """
    return [asdict(r) for r in results]
