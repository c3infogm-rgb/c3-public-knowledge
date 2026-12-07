# 技術体系・制度研究の補足

以下はR2取得時の公開資料から構成した新規編集要約であり、法文・仕様本文・正式翻訳ではない。現行版は原典で確認する。

## 制度OSの起点

通貨・信用・循環の関係を、財政と給付の持続性、観測可能性、停止・回復条件の設計へ結び付ける構想。経済効果や制度実現は未確定。

Source: [WEB-0070](https://www.c3-anchor.jp/definition/c3); English reference: [WEB-0143](https://www.c3-anchor.jp/en/definition/c3).

## MIL

人が決めた制御条件と判定・理由・証拠を分けて記述する基盤。公開概要は完全仕様ではない。

Source: [WEB-0319](https://www.c3-anchor.jp/spec/mil); English reference: [WEB-0213](https://www.c3-anchor.jp/en/spec/mil).

## miniMIL

制度構成、版の関係、検証への接続条件を最小限の記述形式として整理する。

Source: [WEB-0321](https://www.c3-anchor.jp/spec/minimil); English reference: [WEB-0215](https://www.c3-anchor.jp/en/spec/minimil).

## Topological Gatekeeper

証拠が次の検証へ進める状態かを区別する設計。判断不能・不足なら保留し、再評価へ接続する。

Source: [WEB-0328](https://www.c3-anchor.jp/spec/topological-gatekeeper); English reference: [WEB-0222](https://www.c3-anchor.jp/en/spec/topological-gatekeeper).

## ITS v0.11

保留された証拠を再検査する開始条件、反復手順、終了条件を定める。PoC段階のAPIと実経路での強制は別。

Source: [WEB-0316](https://www.c3-anchor.jp/spec/its); English reference: [WEB-0210](https://www.c3-anchor.jp/en/spec/its).

## AMS

制度状態の試験・監視・リスク評価のためのシミュレーター仕様。実運用システムとは区別し、300件の内部基準報告と公開模擬資料も分ける。

Source: [WEB-0313](https://www.c3-anchor.jp/spec/ams).

## LLM SafeControl Profile

LLM外部の安全制御を設計し、出力・外部作用・公開前審査で保留、上申、凍結と回復を扱う。モデル内部の安全性は保証しない。

Source: [WEB-0318](https://www.c3-anchor.jp/spec/llm-safecontrol-profile); English reference: [WEB-0212](https://www.c3-anchor.jp/en/spec/llm-safecontrol-profile).

## MIL Decision Packet Profile

固定入力・規則・理由・証拠参照等を判定記録に結び、受領者のハッシュ再計算を可能にする評価用形式。署名メタデータは信頼の根そのものではない。

Source: [WEB-0320](https://www.c3-anchor.jp/spec/mil-decision-packet-profile); English reference: [WEB-0214](https://www.c3-anchor.jp/en/spec/mil-decision-packet-profile).

## ECHO-VERIFY

仕様・対象版・証拠・手順を結び付け、受領者が観測結果を再確認できるようにする。再実行、独立実装、認証は別の証拠資格。

Source: [WEB-0314](https://www.c3-anchor.jp/spec/echo-verify); English reference: [WEB-0208](https://www.c3-anchor.jp/en/spec/echo-verify).

## GVD Bridge

外部データと公開検証面を接続する変換・版・整合性条件の仕様。外部データ自体の真実性は保証しない。

Source: [WEB-0315](https://www.c3-anchor.jp/spec/gvd-bridge); English reference: [WEB-0209](https://www.c3-anchor.jp/en/spec/gvd-bridge).

## Two-Rail Kernel v0.1

非公開原票の移送を禁止し、受理済みの公開主張、再検証面、説明責任を分離する公開ドラフト。特許誓約の発効・認証を意味しない。

Source: [WEB-0330](https://www.c3-anchor.jp/spec/two-rail-kernel); English reference: [WEB-0223](https://www.c3-anchor.jp/en/spec/two-rail-kernel).

## Verified Web

定義・仕様・更新・検証への経路を版付きで結ぶ公開参照面の設計。AIの検索順位や回答内容は保証しない。

Source: [WEB-0333](https://www.c3-anchor.jp/spec/verified-web); English reference: [WEB-0226](https://www.c3-anchor.jp/en/spec/verified-web).

## Verified Response Layer v0.1

登録済みの公開Answer Cardを静的なJSONで応答する。未登録・根拠不足はHOLD、人の審査が必要ならESCALATE。RELEASEは外部作用の許可ではない。

Source: [WEB-0332](https://www.c3-anchor.jp/spec/verified-response-layer); English reference: [WEB-0225](https://www.c3-anchor.jp/en/spec/verified-response-layer).

## IX v1.0

制度と外部システムの交換条件・変換・接続を規定するインターフェース仕様。文書の確定状態と実運用は別。

Source: [WEB-0317](https://www.c3-anchor.jp/spec/ix); English reference: [WEB-0211](https://www.c3-anchor.jp/en/spec/ix).

## AAX v0.1

AIエージェント間の価格提示、取引適格性、停止を再確認できるようにする構想。公開検証と非公開情報の境界を持つ。取引所の稼働は未主張。

Source: [WEB-0312](https://www.c3-anchor.jp/spec/aax); English reference: [WEB-0207](https://www.c3-anchor.jp/en/spec/aax).

## 制度AIの機能分担

六つの機能的役割と起動条件を制度AIの対話に結び付ける仕様。人格・意識や実行権限の付与ではなく、最終決裁は人が行う。

Source: [WEB-0323](https://www.c3-anchor.jp/spec/persona-architecture); English reference: [WEB-0217](https://www.c3-anchor.jp/en/spec/persona-architecture).

## 日本版UC構想

所得連動の調整層と均等な給付基盤を組み合わせ、既存制度から段階的に進める設計案。実際の給付額、受給資格、法的効力は確定しない。

Source: [WEB-0331](https://www.c3-anchor.jp/spec/uc); English reference: [WEB-0224](https://www.c3-anchor.jp/en/spec/uc).

## 中立配当フライホイール

利益配当上限からの超過分の扱いと国内基金・自治体PoC・制度段階の接続を整理する構想。資金移転や受給権の実績ではない。

Source: [WEB-0322](https://www.c3-anchor.jp/spec/ndf); English reference: [WEB-0216](https://www.c3-anchor.jp/en/spec/ndf).

## RFDロードマップ

T0からS-3へ至る制度AI導入・標準化の段階と進行条件を設計する。法整備のロードマップとは別軸で、段階到達を意味しない。

Source: [WEB-0325](https://www.c3-anchor.jp/spec/rfd); English reference: [WEB-0219](https://www.c3-anchor.jp/en/spec/rfd).

## 社会実装・法整備の順序

既存法内のminiからS-1、時限法のS-2、恒久法のS-3へ進む提案。成立済み法令や運用開始ではない。

Source: [WEB-0266](https://www.c3-anchor.jp/guide/social-implementation-roadmap); English reference: [WEB-0163](https://www.c3-anchor.jp/en/guide/social-implementation-roadmap).

## Stage Bridge S-5

S-4からS-7へ向け、国際接続のためのIX-readyと国別条件の分離を構想する。段階の達成証拠ではない。

Source: [WEB-0327](https://www.c3-anchor.jp/spec/stage-bridge-s5); English reference: [WEB-0221](https://www.c3-anchor.jp/en/spec/stage-bridge-s5).

## S-7国家標準案

手続き、証拠、接続基盤、台帳、証明を対象に標準化する提案。政策値や国家採択を確定しない。

Source: [WEB-0326](https://www.c3-anchor.jp/spec/s7-national-standard); English reference: [WEB-0220](https://www.c3-anchor.jp/en/spec/s7-national-standard).

## Two-Rail RF誓約（原典参照）

R2取得時点では未発効のドラフト。法文は掲載せず、公式原典で署名・発効日・適用条件を確認する。ここでは特許や商標の許諾を付与しない。

Source: [WEB-0291](https://www.c3-anchor.jp/legal/two-rail-rf-pledge); English reference: [WEB-0185](https://www.c3-anchor.jp/en/legal/two-rail-rf-pledge).

