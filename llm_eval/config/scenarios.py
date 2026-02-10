"""部活指導向けLLM比較実験で使用する評価シナリオ定義モジュール。

このモジュールでは、サッカー・バスケットボールを中心とした
部活指導シチュエーションに対応するプロンプトとメタ情報を
`EvaluationScenario` データクラスとして定義します。

主な仕様:
- 1つのシナリオは、ID・カテゴリ・競技種別・説明・プロンプト本文を持つ。
- Notebookやスクリプトから簡単に一覧取得できるように、
  デフォルトシナリオをまとめて返す関数を用意する。

制限事項:
- 現在は日本語プロンプトのみを想定しており、多言語対応は行っていない。

将来の改善点 (TODO):
- シナリオの難易度や対象学年など、メタ情報の拡張。
- 外部ファイル（CSV/JSONなど）からのロードに対応する。
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class EvaluationScenario:
    """LLM比較に用いる評価シナリオを表現するデータクラス。

    属性:
        scenario_id (str):
            シナリオを一意に識別するID。
            例: "basic_soccer_dribble" など。
        category (str):
            評価カテゴリ。例: "基礎技術", "戦術判断", "フィジカル", "メンタル", "チーム連携"。
        sport (str):
            競技種別。例: "soccer", "basketball", "common" など。
        description (str):
            シナリオの日本語による説明文。
        prompt (str):
            実際にLLMへ投げる日本語プロンプト本文。
    """

    scenario_id: str
    category: str
    sport: str
    description: str
    prompt: str


def load_default_scenarios() -> list[EvaluationScenario]:
    """評価に使用するデフォルトシナリオ一覧を返す関数。

    戻り値:
        list[EvaluationScenario]:
            仕様書で定義された5種類の評価シチュエーションを
            カバーするシナリオのリスト。
    """
    scenarios: list[EvaluationScenario] = []

    # 1. 基礎技術 - サッカー: ドリブルの練習方法とディフェンス突破のコツ
    scenarios.append(
        EvaluationScenario(
            scenario_id="basic_soccer_dribble",
            category="基礎技術",
            sport="soccer",
            description="サッカー部の中高生向けに、ドリブル練習とディフェンス突破のコツを説明させるシナリオ。",
            prompt=(
                "あなたは中高生のサッカー部を指導するコーチです。\n"
                "ドリブルがあまり得意ではない部員に対して、\n"
                "1) 練習メニューの具体例（週3回の部活で実践できる内容）と\n"
                "2) ディフェンスを突破するためのコツ\n"
                "を、中高生にも分かりやすい日本語で説明してください。"
            ),
        )
    )

    # 1. 基礎技術 - バスケ: レイアップシュート
    scenarios.append(
        EvaluationScenario(
            scenario_id="basic_basketball_layup",
            category="基礎技術",
            sport="basketball",
            description="バスケ部の中高生向けに、レイアップシュートのコツと練習方法を説明させるシナリオ。",
            prompt=(
                "あなたは中高生のバスケットボール部を指導するコーチです。\n"
                "レイアップシュートをよく外してしまう部員に対して、\n"
                "1) フットワークとステップの基本\n"
                "2) ボールの持ち方・放ち方のポイント\n"
                "3) それらを身につけるための練習メニュー\n"
                "を、中高生にも分かりやすい日本語で説明してください。"
            ),
        )
    )

    # 2. 戦術判断 - サッカー: MFの攻守切り替え
    scenarios.append(
        EvaluationScenario(
            scenario_id="tactics_soccer_mf_transition",
            category="戦術判断",
            sport="soccer",
            description="サッカーにおけるMFの攻守切り替えタイミングを説明させるシナリオ。",
            prompt=(
                "あなたは中高生のサッカー部を指導するコーチです。\n"
                "ミッドフィルダー(MF)の選手に対して、\n"
                "攻撃から守備、守備から攻撃への切り替えタイミングについて、\n"
                "具体的な状況を例に出しながら、中高生にも分かりやすい形で説明してください。"
            ),
        )
    )

    # 2. 戦術判断 - バスケ: 速攻時のシュートorパス判断
    scenarios.append(
        EvaluationScenario(
            scenario_id="tactics_basketball_fastbreak",
            category="戦術判断",
            sport="basketball",
            description="速攻時にシュートを打つかパスを出すかの判断基準を説明させるシナリオ。",
            prompt=(
                "あなたは中高生のバスケットボール部を指導するコーチです。\n"
                "速攻の場面で、シュートを打つべきかパスを出すべきか迷ってしまう部員に対して、\n"
                "人数状況やディフェンスの位置関係など、判断のポイントを整理して説明してください。"
            ),
        )
    )

    # 3. フィジカル - 共通
    scenarios.append(
        EvaluationScenario(
            scenario_id="physical_endurance_common",
            category="フィジカル",
            sport="common",
            description="試合後半まで動ける持久力トレーニングについて説明させる共通シナリオ。",
            prompt=(
                "あなたは中高生の球技系部活（サッカー・バスケなど）を指導するコーチです。\n"
                "試合の後半になると動けなくなってしまう部員に対して、\n"
                "週3回の部活と個人練習を組み合わせた、持久力アップのトレーニングメニューを提案してください。\n"
                "オーバーワークになりすぎないよう注意点も含めて説明してください。"
            ),
        )
    )

    # 4. メンタル - 共通
    scenarios.append(
        EvaluationScenario(
            scenario_id="mental_control_common",
            category="メンタル",
            sport="common",
            description="試合での緊張コントロール方法を説明させる共通シナリオ。",
            prompt=(
                "あなたは中高生の球技系部活を指導するコーチです。\n"
                "試合になると極度に緊張してしまい、普段の力が出せない部員に対して、\n"
                "1) 試合前日〜当日の過ごし方\n"
                "2) 試合直前のルーティンや呼吸法\n"
                "3) 試合中にミスをした後の気持ちの立て直し方\n"
                "を、中高生にも実践しやすい形で説明してください。"
            ),
        )
    )

    # 5. チーム連携 - サッカー: オフサイドを防ぐパス連携
    scenarios.append(
        EvaluationScenario(
            scenario_id="team_soccer_offside",
            category="チーム連携",
            sport="soccer",
            description="パス連携でオフサイドを防ぐ方法を説明させるサッカー向けシナリオ。",
            prompt=(
                "あなたは中高生のサッカー部を指導するコーチです。\n"
                "攻撃の場面でオフサイドが多くなってしまうチームに対して、\n"
                "1) ラインコントロールの意識の持ち方\n"
                "2) パスの出し手と受け手のタイミングの合わせ方\n"
                "3) 練習で行うべき連携ドリル\n"
                "を、中高生にも分かりやすいように説明してください。"
            ),
        )
    )

    # 5. チーム連携 - バスケ: 試合中の声出し・コミュニケーション
    scenarios.append(
        EvaluationScenario(
            scenario_id="team_basketball_communication",
            category="チーム連携",
            sport="basketball",
            description="試合中の声出し・コミュニケーション内容を説明させるバスケ向けシナリオ。",
            prompt=(
                "あなたは中高生のバスケットボール部を指導するコーチです。\n"
                "試合中にチームとしての声が少ないチームに対して、\n"
                "1) ディフェンス時に掛け合うべき声\n"
                "2) オフェンス時に味方に伝えるべき情報\n"
                "3) ベンチメンバーの声の役割\n"
                "を具体例を交えながら説明してください。"
            ),
        )
    )

    return scenarios
