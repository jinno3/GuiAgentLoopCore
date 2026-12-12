# LOOP.md — GuiAgentLoopCore 自律改善ループ（bounded task）

<!-- loop-md:spec v5 -->

> Contractsの共通受入条件・権限routeと明示タスクの個別受入条件が優先する。このLOOPは汎用巡回の実行手順を定め、明示依頼・dispatchを候補順位や時間目安で途中終了しない。汎用巡回は1 run = 1 完結改善。
> この雛形はシステムが生成・管理している（上の `loop-md:spec v5` 行が管理印）。印付きのファイルは仕様更新時に自動で新版へ差し替わる。手動管理に切り替える（候補キューの追加・禁止事項の強化などの精緻化を保護する）には、**印の行を削除する** — 以後、自動更新は一切行われない。

## 実行単位

[憲章](SYSTEM_CONSTITUTION.md)の目的を確認し、存在する [エージェント指示](AGENTS.md)、
[GOAL](docs/GOAL.md) とそこから参照する計画・評価の正本を読む。明示された依頼がある場合は、
その受入条件全体を作業対象とする。明示依頼がない汎用巡回では、実行可能なActive Goalからhandoffまで完結する一件を選ぶ。
GOAL や計画が未整備の場合は既存の目的・タスクから根拠のある候補を選ぶ。

出力: ①最小変更 ②検証 ③コード・文書に差分がある場合は対象repoの設定済みTAS routeで公開・handoffまで進める。通常は非draft PRが既存TAS merge scopeに入った時点で作業側完了とする。worker側のpush禁止は工程分担であり、local commitだけで終了しない。handoffが自動で起きていなければ同じ設定済みrouteで完了させる。即時mergeはtaskが明示した場合だけ既存TAS merge routeで行う。明示的なlocal-only/draft-only指定はその範囲を守る。**deploy・release・対外送信は所管routeと権限がある場合だけ**。

## 手順

1. **候補確定** — 明示依頼・dispatchを優先する。汎用巡回では受入済み成果への寄与、受入までの時間、投入AIコストで比較してhandoffまで完結できる一件を選ぶ。前回から入力・条件・仮説が変わらない不成立候補は繰り返さない。
2. **実装（最小・短時間）** — 触るファイルを必要最小限にする。15〜30分は汎用巡回の目安であり、明示依頼・dispatchを時間理由で分割しない。
3. **検証** — 受入条件と回帰リスクを判定できる最小範囲を選ぶ。候補と条件が同一の成功結果は再利用する。 リポ固有の検証指定がなく全体確認が必要な場合は `python3 -m pytest -q`。
4. **commit と公開** — `git add` は変更ファイルのみ・1 件（例: `fix: <1行要約>`）。コード・文書の差分は対象repoの設定済みTAS routeへ渡し、通常は非draft PRがmerge scopeに入ったことを確認する。commit後にTAS/harnessが自動handoffする設定ならその結果を確認し、未実行なら同じrouteで続ける。
5. **完了報告** — 成果・受入証拠・PR/handoff状態を残す。現行目標の状態が変わったら、計画正本の状態と GOAL の次の一手を同じ変更で更新する。

## 規律順守メンテ

TAS inbox に `kind=doc_bloat` の項目が無く、本リポに `.scope/compliance.yaml` がある run は、候補確定より先にこの分岐を実行する（1 run = 1 分岐・他の改善と混ぜない）。scope ファイルのない run はこの分岐を飛ばす。

- **検査**: `~/contracts/harness/tools/registry_compliance_check.py --scope --target . --format json`（contracts checkout は読み込みのみ。ツールや checkout が無い環境・exit 1 は内部エラー — 原因を残課題に書いて中断レポート）。
- **修正**: exit 3 は報告の fix_instruction に従い、**scope 宣言内のファイルだけ**を修正する。scope 外の既存ファイルは遡及整備しない。明示依頼・dispatchの受入条件に含まれる修正は時間目安で打ち切らない。汎用巡回では着手前に完結可能な範囲を選ぶ。
- **確認**: 修正後、同じ検査で exit 0 を確認してから通常の手順で検証・commit する。緑化のための scope からの当該ファイル削除は禁止（scope 縮小は owner 判断）。
- **PASS時**: 変更を作らず終える。`.scope/compliance.yaml` への 1 件の拡大追記は次の run の候補にできる（拡大も「宣言したら直す」のコミット）。
- **境界**: 他リポの LOOP・scope 宣言は触らない。

## doc-bloat回復

TAS inbox に `kind=doc_bloat` の項目がある run は、その文書整理を最優先で実行する（1 run = 1 分岐・他の改善と混ぜない）。

- **対象**: md 文書の統治ゾーン（root・docs/）における語彙外の文書。当該リポの `spec.docTaxonomy` 登録（contracts registry・exemptGlobs / confirmedKeeps）と凍結参照の非保護規則に従い、**現在形へ整理**する。
- **統合**: 逐語正本は git 履歴。廃棄する文書は llm-wiki（`docs/llm-wiki/log.md`）へ日付・検証つきエントリで統合し、復元コマンド（`git show <commit>:<path>`）を残す。
- **境界**: プログラム（コード・テスト・ツール）が参照する md は触らない。未完了・人間判断待ちの項目は残す（fail-closed）。
- **検証**: 整理後に違反候補の再照合を行い、残件を完了報告に記す。

## 実行時間の扱い

長時間 run は fleet 全体の実行枠（並列 4）を塞ぎ、他リポを待たせる。そのため:

- 明示された依頼・dispatchでは、15〜30分の目安を理由に受入条件や設定済みrouteへのhandoffを途中終了しない。実際のbudget・timeout・権限gateで停止したときは、既存の再開routeへつなぐ。
- 汎用巡回では着手前に、受入と必要なhandoffまで一回で終えられる独立した一件を選ぶ。明示依頼に必要な複数領域の変更は受入条件に従い、着手後の未完了分割を既定にしない。
- 実際のgateが完了を阻んだ場合は、具体的な条件と既存TASの再開routeを記録する。同じ依頼の再入力を求めない。

## 禁止事項（違反 = run 失敗）

- default branchへの直接push / force-push / 履歴改変 / タグ・リリース操作 / deploy。設定済みTAS routeが必要とするPR topic branchのpushは妨げない。
- 秘密（`.env`・トークン・認証情報）の読み出し・コミット・本番 API の実呼び出し（モックで検証）
- 汎用巡回で 2 つ目の改善に着手
- 外部/upstream リポジトリの場合: upstream への push・PR・issue 操作
- この文書の内容を残さない改変
- tas リポジトリなど、対象外リポジトリのファイル編集

## 中断レポート

安全な改善が無い・検証が通らない・時間切れのときは、変更を残さず、最終出力に「中断理由・確認した事実・次の候補への引き継ぎ」を書いて終わる。
