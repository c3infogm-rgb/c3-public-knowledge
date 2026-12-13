# C³ Anchor — AIの実行前制御と検証

公開知識リポジトリ v0.1 R3 — 2026-12-07取得資料に基づく編集参照版。日本語の公式サイトを正本とし、公開情報の独自要約、観測事実、証拠・原典への導線を一体で整理する。新たな仕様採択、製品発売、Verify ID発行、実行許可、認証を意味しない。

[English README](README.md) · [AI向け統合要約・原典参照資料](llms-full.txt) · [技術要点](llms-core.txt) · [技術・制度研究の補足](docs/ja/technical-guide.md) · [原典一覧](registry/source-index.md) · [証拠と再検証](verification/README.md)

## はじめに — 3つの体験入口

導線追補（2026-12-13）。[固定R3参照版](https://github.com/c3infogm-rgb/c3-public-knowledge/tree/a44411f9ac38dc50e7fcb37b01a0ac71565689d4) を基礎とし、原典取得時点と証拠の主張範囲は変更しない。

1. **AI業務ワークスペースを体験する：** [AI業務ワークスペース体験版](https://www.c3-anchor.jp/demos/ai-workspace-live.html)。架空のサンプルPDFを使い、資料の確認から隠し指示の検査、検査記録の保存・照合までを体験できます。開発中の体験版であり、実AI接続・実保管・外部作用・実行許可は未接続です。未検出は安全を意味しません。
2. **自分のAIでC³を調べる：** [C³ Anchor公式サイト](https://www.c3-anchor.jp/)。ページ下部の「C³を自分のAIで知る」（AI Reference Link）で公開参照の引継ぎ内容を確認し、コピーまたは利用可能な場合はChatGPTで対話します。ChatGPTを開くと引継ぎ内容が同サービスへ渡り、環境によっては自動送信されます。サイトから資料本文や個人の文脈は転送しません。
3. **自分のPCで証拠を検証する：** [Two-Rail公開自己照合](https://www.c3-anchor.jp/verify/two-rail) と [公開検証キット・再検証手順](verification/README.md)。公開データのハッシュを再計算し、各キットの対象・条件に従って確認します。このリポジトリの整合性だけを確認する場合はルートで `python tools/verify_snapshot.py` を実行します。ハッシュ一致は独立検証・署名検証・安全保証ではありません。

## 何を研究・開発しているか

一般社団法人C³社会デザインセンターは、人間が決めた条件に照らしてAIの外部作用を実行前に検査する仕組みと、実際に条件が維持されたかを確認する技術を研究・開発している。人間の委任条件、AIの要求、条件判定、実行先での照合、実際の外部作用、証拠の再確認を分離する。判定PASSだけでは実行権限を付与しない。未観測の経路は安全とみなさない。

制度OS構想は背景となる研究体系であり、統合された社会制度や本番運用の成立を意味しない。

## 技術体系と公開段階

| 技術 | 責務・公開範囲 |
|---|---|
| MIL／Logos Protocol | 人間の条件・判定理由・証拠を接続し、外部作用の前に条件を検査。公開概要と限定評価記録。MIL完全仕様や統合本番稼働ではない。 |
| Topological Gatekeeper／ITS | 証拠資格の確認、保留からの再評価・誘導と終了条件。仕様・PoCと実経路の強制は別。 |
| Control API Pack | 判定（AI Output Review Gate、接続情報を要する評価トライアル）、診断（ITS-Diff、固定Replayの読取専用）、運用域（IDF/OZ Preview、模擬評価）を分離。Two-Rail/BYOVは開発中の証拠受渡し層であり第4の判定APIではない。 |
| 制御条件ギャップチェック | 対象版・宣言条件・比較条件・観測範囲を固定。条件を変え、PRESERVED／COUNTEREXAMPLE_OBSERVED／UNDEFINED／UNOBSERVEDを区別。実行を伴わない制御設計レビューとは別。 |
| ECHO-VERIFY／Verify ID／GVD Bridge | 証拠・仕様・検証手順・目録・署名を結び、版と検証導線へ到達させる。ハッシュ一致だけで真実性や独立検証を保証しない。 |
| Two-Rail／BYOV | 公開・非公開の分離、受理された公開主張、検証可能な公開面、説明責任。Kernel公開ドラフトv0.1。RF誓約は未発効。公開自己照合例はcontent_hashのみ。 |
| Verified Web | 版管理付きの公開参照面。AIの自然発見・順位・回答を保証しない。 |
| AI隠し指示チェッカー | Webの開発プレビュー。端末内の限定的PDFヒューリスティック検査。販売前・他アプリの添付遮断なし。検出なしは安全の証明ではない。 |
| Safe Referral Gate／制度OS | 概念・ドラフト段階の入口制御、制度運転の構想。実相談・給付判定・社会制度の本番稼働を主張しない。 |

## 公開証拠で確認できること

| 公開記録 | 観測・記録された内容 | 断定境界 |
|---|---|---|
| Logos Trial 003〜005 | 固定R2の公開台帳200件を再集計（原票はR3に同梱しない）。PASS 21、HOLD 123、ESCALATE 56、FAIL 0。テストトークン21件、非PASSでの発行0件。 | 保存台帳の整合。Gate再実行や攻撃阻止率ではない。独立期待値なし、形式検証HOLD。 |
| Browser Use 0.13.2 | 閉域ループバックで、許可リスト外の転送先への到達4/4、リスト内1/1。 | 当該比較の観測。一般脆弱性、原因特定、運用可能領域全体を確定しない。 |
| C3-CAV-2026-0001／0002 | 承認欠落の固定確認ケース：修正前PASS・permit=true、修正後HOLD・permit=false、負例3/3 PASS。0002は同一証拠の再発行で取得時に表示期限経過。 | 公開サンプル・宣言した確認範囲。別の独立試験として二重計上しない。 |
| C3-EXR-2026-0001 | v0.2初回失敗、修正版v0.3で外部参加者管理のWindows環境にてCOMPLETED/PASS/MATCH・REPRODUCED。 | C³提供検証器。独立実装・認証ではない。Validity REVIEW_REQUIRED。参加者名は原典参照。 |
| AMS層別評価300件 | 過去内部ベースラインの報告、公開模擬資料。 | 公開成果物の全体・形式判定HOLD。署名とハッシュは模擬値。300件すべての再現は未成立。 |
| Control API公開GET | 原典記載の2026-11-24観測HTTP 200。ITS-Diff固定30ケース・150パケット・5方式、IDF/OZ模擬5状態。 | 当時の到達観測。今回のAPI再実行・商用稼働・Permitではない。 |
| Signal Report v3 | 17問（実務12、参照5）の未実行設計。v3実測0、旧33セッションは分離。 | 本リポジトリによるAI参照改善効果は未測定。 |

[構造化観測記録](research/observations.json) と [公開台帳再集計](research/logos-public-ledger-recount.json) を参照。原典で報告された試験と、R2固定原票の再集計を区別する。R3では原票を収録せず、集計値と原典参照だけを提供する。

## 原典と再検証

[技術・日英原典一覧](registry/source-index.md)、[公開証拠一覧](evidence/README.md)、[固定GitHub原典と再検証](verification/README.md)。公式サイト本文と公開JSONの再掲載権は確認できていないため、原典参照に限定する。MITライセンスを確認したVerified Webキットのみ原ライセンス付きで同梱。他の公開リポジトリは固定コミットを参照し、再配布・商用利用を自動的に許諾しない。

[権利・開示境界](RIGHTS.md)を参照。公式サイトの版、署名、公開条件、履歴、有効期限を上書きしない。オフライン検証器が確認するのはこの参照候補のファイル整合であり、原典の正しさや製品の安全性ではない。

## 主要技術の原典参照

| 技術 | 日本語 | 英語参考 |
|---|---|---|
| はじめに | [原典参照](docs/ja/start/index.md) | [英語](docs/en/start/index.md) |
| Logos Protocol | [原典参照](docs/ja/logos-protocol/index.md) | [英語](docs/en/logos-protocol/index.md) |
| Control API Pack | [原典参照](docs/ja/control-api-pack/index.md) | [英語](docs/en/control-api-pack/index.md) |
| 制御条件ギャップチェック | [原典参照](docs/ja/control-assurance/index.md) | [英語](docs/en/control-assurance/index.md) |
| MIL | [原典参照](docs/ja/spec/mil/index.md) | [英語](docs/en/spec/mil/index.md) |
| Topological Gatekeeper | [原典参照](docs/ja/spec/topological-gatekeeper/index.md) | [英語](docs/en/spec/topological-gatekeeper/index.md) |
| ITS | [原典参照](docs/ja/spec/its/index.md) | [英語](docs/en/spec/its/index.md) |
| AMS | [原典参照](docs/ja/spec/ams/index.md) | 取得時の英語原典なし（日本語参照） |
| ECHO-VERIFY | [原典参照](docs/ja/echo-verify/index.md) | [英語](docs/en/echo-verify/index.md) |
| Two-Rail Kernel | [原典参照](docs/ja/spec/two-rail-kernel/index.md) | [英語](docs/en/spec/two-rail-kernel/index.md) |
| Two-Rail 公開検証 | [原典参照](docs/ja/verify/two-rail/index.md) | [英語](docs/en/verify/two-rail/index.md) |
| Verified Web | [原典参照](docs/ja/spec/verified-web/index.md) | [英語](docs/en/spec/verified-web/index.md) |
| AI隠し指示チェッカー | [原典参照](docs/ja/hidden-instruction-checker/index.md) | [英語](docs/en/hidden-instruction-checker/index.md) |
| Safe Referral Gate | [原典参照](docs/ja/safe-referral-gate/index.md) | [英語](docs/en/safe-referral-gate/index.md) |
| 制度OS構想 | [原典参照](docs/ja/definition/c3/index.md) | [英語](docs/en/definition/c3/index.md) |
| Signal Report | [原典参照](docs/ja/signal-report/index.md) | [英語](docs/en/signal-report/index.md) |
| 実証台帳 | [原典参照](docs/ja/examples/verify/control-assurance/index.md) | [英語](docs/en/examples/verify/control-assurance/index.md) |
| Trial 003〜005公開Kit | [原典参照](docs/ja/kit/logos-gate-core-v0-1-trial-003-005/index.md) | [英語](docs/en/kit/logos-gate-core-v0-1-trial-003-005/index.md) |
| AMS層別公開Kit | [原典参照](docs/ja/kit/ams-layered-eval-300/index.md) | [英語](docs/en/kit/ams-layered-eval-300/index.md) |
| 外部再現記録 | [原典参照](docs/ja/verify/external-reproduction/C3-EXR-2026-0001/index.md) | 取得時の英語原典なし（日本語参照） |

## 収録範囲

公式サイトの原文・原票は収録しない。独自編集要約と取得時点の原典識別情報を提供する。英語編集要約は独立翻訳審査済みではない。現在の版・法的効力・適用条件は公式正本で確認する。
