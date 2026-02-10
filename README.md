# AI-KOMMON LLM Evaluation

マルチ LLM 比較評価フレームワーク — 部活動指導シナリオを用いた Gemini / Claude / GPT の品質比較と、3D モーション解析を統合した AI 研究基盤。

## 概要

本プロジェクトは以下の 2 つの主要機能を持ちます。

1. **LLM 評価フレームワーク** (`llm_eval/`) — サッカー・バスケの指導シナリオ（8 種）を用いて、複数の LLM モデルの回答品質・レイテンシ・コストを横断比較
2. **3D モーション解析** (`analysis/`) — 動画から取得した 3D ポーズデータに基づく野球スイングのバイオメカニクス分析（重心移動・バットスピード・ストライクゾーン判定）

## ディレクトリ構成

```
.
├── llm_eval/                  # LLM 比較評価フレームワーク
│   ├── clients/               #   LLM クライアントインターフェース
│   ├── config/                #   モデル設定・評価シナリオ定義
│   └── runner/                #   実験実行エンジン
├── analysis/                  # 3D モーション解析
│   ├── baseball/              #   野球スイング分析
│   └── common/                #   身体モデル・関節定義
├── video/                     # サンプル動画・3D ポーズデータ
│   └── sample01/
└── .claude/                   # マルチエージェント設定
    ├── rules/                 #   コーディング・セキュリティルール
    ├── docs/                  #   設計記録・調査結果
    └── skills/                #   カスタムスキル定義
```

## 対応モデル

| モデル | Provider | モデル ID | SDK |
|--------|----------|-----------|-----|
| Gemini 2.5 Flash | Google | `gemini-2.5-flash-preview-05-20` | `google-genai` |
| Claude Sonnet 4.5 | Anthropic | `claude-sonnet-4-5-20250929` | `anthropic` |
| GPT-4.1 | OpenAI | `gpt-4.1` | `openai` |

## 評価シナリオ

8 つの指導シナリオでモデルを評価します。

| カテゴリ | シナリオ |
|----------|----------|
| 基本技術 | サッカードリブル指導、バスケレイアップ指導 |
| 戦術判断 | サッカー MF 攻守切替、バスケ速攻判断 |
| 体力トレーニング | 持久力コンディショニング |
| メンタル | 試合時ストレス管理 |
| チーム連携 | サッカーオフサイド防止、バスケコミュニケーション |

## セットアップ

```bash
# 依存関係のインストール（pip ではなく uv を使用）
uv sync --all-extras

# 仮想環境の有効化
source .venv/bin/activate

# API キーの設定
cp .env.example .env
# .env を編集して各 API キーを設定
```

## 使い方

```python
from dotenv import load_dotenv
load_dotenv()

from llm_eval.clients import GeminiClient, ClaudeClient, OpenAIClient
from llm_eval.config import load_default_model_configs, load_default_scenarios
from llm_eval.runner.experiment_runner import run_all_experiments

clients = {
    "gemini": GeminiClient(),
    "claude": ClaudeClient(),
    "gpt": OpenAIClient(),
}

results = run_all_experiments(
    model_configs=load_default_model_configs(),
    scenarios=load_default_scenarios(),
    client_factory_map=clients,
)
```

## 開発

```bash
# リント
uv run ruff check .

# フォーマット
uv run ruff format .

# 型チェック
uv run ty check src/

# テスト
uv run pytest -v

# 全チェック一括実行
poe all
```

## 技術スタック

- **Python** 3.11+
- **uv** — パッケージ管理
- **ruff** — リント・フォーマット
- **ty** — 型チェック（Rust ベース）
- **pytest** — テスト
- **marimo** — インタラクティブノートブック
- **numpy** — 3D 計算
