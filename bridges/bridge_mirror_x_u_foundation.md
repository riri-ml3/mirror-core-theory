# Bridge: Mirror Core × U-Foundation
## World-side Foundation, Observer-internalized Foundation, and Rebaselining
## v0.2 Draft

---

## 0. Status / 位置づけ

### English

This v0.2 draft extends [Mirror Core Theory v0.1](../mirror_core_theory.md) at the Bridge level. The meanings of `O`, `W`, `M`, `S`, and `J`, and the Core's invariants and falsification hooks, continue to apply. The update and measurement rules below are candidate specifications for this Bridge. Their effects have not been established empirically.

### 日本語

本書は [Mirror Core Theory v0.1](../mirror_core_theory.md) を接続層で拡張する v0.2 ドラフトである。`O`、`W`、`M`、`S`、`J` の意味、Core の不変量と反証フックは引き続き適用される。以下の更新則と測定規則は本 Bridge の候補仕様であり、その効果は実証されていない。

---

## 1. Purpose / 目的

### English

This bridge distinguishes between:

1. world-side foundational conditions,
2. observer-internalized foundation,
3. higher-order U2 structures,
4. rebaselining into the next cycle,
5. the dual nature of foundation: stability and rigidity.

### 日本語

本Bridgeでは、以下を区別する。

1. 世界側の基盤条件
2. 観測者内部に内在化された基盤
3. U2的な高次構造
4. 次周期への再基盤化
5. 基盤の二面性、すなわち安定性と硬直性

---

## 2. Relation to Mirror Core / Mirror Coreとの関係

### English

The Core describes reciprocal reflection (`O ↔ W`) and a meaning operator `M` that maps experience into preserved structure. Here `M_O` and `S_O` are observer-indexed instances of `M` and `S`.

In the foundation symbols `U_1^W` and `U_{1,O}`, the subscript `1` marks a functional role: supporting preservation or later activity. Core §5 uses U₁ for the instinctive desire layer, U₂ for the psychological layer, and U∞ for the integrative layer. A learned U₂ structure can acquire a supporting role while retaining its psychological or symbolic origin. The world-side conditions in this Bridge are observable candidates. They are distinct from the Core's Absolute-1 invariants and do not measure Absolute-0.

### 日本語

Core は相互反射 `O ↔ W` と、経験を保存構造に写す意味作用素 `M` を定義する。`M_O` と `S_O` は、それぞれ Core の `M` と `S` を観測者別に表記したものである。

基盤記号 `U_1^W` と `U_{1,O}` の添字 `1` は、保存や後続活動を支える機能上の位置を示す。Core 第5章の U₁ は本能の欲求階層、U₂ は心理層、U∞ は統合層である。U₂ 由来の学習構造は、心理的・記号的な由来を保ったまま、後続活動を支える基盤になりうる。本 Bridge の世界側条件は観測対象となる候補であり、Core の Absolute-1 の不変量とは区別する。Absolute-0 の測定を意味するものでもない。

---

## 3. Symbol Ledger / 記号台帳

### English

| Symbol | Meaning |
|---|---|
| `n`, `n+1` | Consecutive evaluation windows for observer `O` |
| `W_local` | Local domain of `W`, such as the room, tools, resources, and schedules available to `O` |
| `U_1^W`, `U_1^{W,(n)}` | World-side support conditions; the indexed form is the profile in window `n` |
| `C_O^{body}`, `T_O`, `H_O` | Bodily state, timing and rhythm, and relevant prior experience |
| `R_O`, `r_O^{(n)}` | Context-dependent internalization operation and a description of how `O` takes up world-side conditions in window `n` |
| `S_O^{(n)}`, `M_O` | Core preservation schema of `O` in window `n`, and the meaning operator of `O` |
| `Π_foundation` | Rule that identifies the components or roles of `S_O` that support later activity in a specified domain |
| `U_{1,O}^{(n)}` | Functional foundation in `S_O^{(n)}`, identified by that rule |
| `U_{2,O}^{(n)}` | Higher-order psychological or symbolic structures of `O` under consideration for rebaselining |
| `X_O^{(n→n+1)}` | Transition context: relevant world conditions, bodily state, rhythm, history, and internalization description |
| `B_O` | Context-dependent update with two outputs: the next foundation and a rigidity estimate |
| `K_O^{(n)}` | Task-specific estimate of foundation rigidity in window `n` |

### 日本語

| 記号 | 意味 |
|---|---|
| `n`、`n+1` | 観測者 `O` の連続する評価区間 |
| `W_local` | 部屋、道具、資源、利用可能な予定など、`W` の局所的な領域 |
| `U_1^W`、`U_1^{W,(n)}` | 世界側の支援条件。添字付き表記は区間 `n` における条件の組 |
| `C_O^{body}`、`T_O`、`H_O` | 観測者の身体状態、時間配置・リズム、および関連する過去の経験 |
| `R_O`、`r_O^{(n)}` | 文脈に依存する内在化作用と、区間 `n` における世界側条件の取り込み方の記述 |
| `S_O^{(n)}`、`M_O` | 区間 `n` の Core 保存スキーマと、観測者 `O` の意味作用素 |
| `Π_foundation` | 指定領域で後続活動を支える `S_O` の成分や役割を抽出する規則 |
| `U_{1,O}^{(n)}` | その規則で特定される `S_O^{(n)}` 内の機能的基盤 |
| `U_{2,O}^{(n)}` | 再基盤化の対象候補となる観測者 `O` の心理的・記号的な高次構造 |
| `X_O^{(n→n+1)}` | 遷移の文脈。関連する世界側条件、身体状態、リズム、履歴、内在化の記述を含む |
| `B_O` | 次の基盤と硬直度の推定値を組で返す、文脈に依存した更新作用 |
| `K_O^{(n)}` | 区間 `n` の指定課題で推定する基盤硬直度 |

### Evaluation windows / 評価区間

**English.** Define the observation windows (for example, sessions or evaluation blocks) before classifying events. `n` advances even if there is no rebaselining or `J`. It does not prescribe a fixed biological period.

**日本語。** 評価区間はセッションや観測ブロックなどとして、事象の判定より先に定める。再基盤化や `J` がなかった場合にも `n` は進む。固定の生物学的周期を指定する記号ではない。

---

## 4. World-side Foundation and Observer-internalized Foundation
## 世界側基盤と観測者内在化基盤

### English

`U_1^{W,(n)}` describes the relevant support conditions in `W_local` during window `n`: for example, access to food and tools, a time window for rest, environmental interruptions, or a learning space. It is derived from the local domain rather than counted again as an independent copy of that domain. Actual sleep and bodily condition are observer-side states; durable rules or skills used in later activity belong to the schema assessment.

`R_O` describes how the available conditions are taken up given the observer's body, timing, and history. The inputs below are assessed in or up to the indicated window.

```text
r_O^{(n)} = R_O(U_1^{W,(n)}; C_O^{body,(n)}, T_O^{(n)}, H_O^{(n)})
```

The path `U_1^W → R_O → U_{1,O}` represents one contribution to foundation formation. For example, across comparable learning windows, a candidate description `r_O^{(n)}` can record how often an observer actually uses an available interruption-free slot, independently of later task performance. §8 specifies how to assess the full `U_{1,O}^{(n)}` in the preservation schema. A change in an external condition can also affect immediate performance without evidence of a durable foundation change. `R_O` models the direction from conditions to observer. The feedback from observer to local world belongs to the reciprocal loop (§11).

### 日本語

`U_1^{W,(n)}` は、区間 `n` において `W_local` から得られる関連条件の組である。食事や道具へのアクセス、休息に使える時間枠、環境由来の中断、学習空間などを含む。`W_local` から対象条件を取り出したものであり、同じ条件を別の独立変数として重ねて数えない。実際の睡眠や身体状態は観測者側の状態であり、後続活動で持続して使われる規則・技能は保存スキーマの評価対象である。

`R_O` は、利用可能な条件を、観測者が身体、時間配置、履歴に応じてどのように取り込むかを記述する。下式の入力は、示された区間内またはそれ以前の情報から評価する。

```text
r_O^{(n)} = R_O(U_1^{W,(n)}; C_O^{body,(n)}, T_O^{(n)}, H_O^{(n)})
```

`U_1^W → R_O → U_{1,O}` は、基盤形成に寄与する一つの経路を表す。例えば比較可能な学習区間では、中断されずに使える時間枠を実際に利用した頻度を、後続課題の遂行とは独立に記録し、`r_O^{(n)}` の指標候補とする。基盤全体 `U_{1,O}^{(n)}` は、第8章に従って保存スキーマから評価する。外的条件の変化が即時の遂行に影響しても、基盤に持続的な変化が生じた証拠とは限らない。`R_O` の記述範囲は条件から観測者への向きであり、観測者から局所世界への作用も含めた相互反射は第11章で扱う。

---

## 5. Why `U1'` Is Not Used as a Formal Symbol  
## `U1′` を正式記号にしない理由

### English

The informal symbol `U1'` can refer to two different processes:

1. individualization of world-side U1,
2. rebaselining of U2 into the next cycle's U1.

These two processes are related, but they are not identical.

Therefore, this bridge avoids using `U1'` as a formal symbol.  
Instead, it uses:

- `U_1^W` for the world-side foundation,
- `U_{1,O}^{(n)}` for the observer-internalized foundation,
- `U_{1,O}^{(n+1)}` for the next-window foundation, which may include rebaselined components.

### 日本語

非公式な記号 `U1′` は、二つの異なる過程を指しうる。

1. 世界側U1の個別化
2. U2が次周期のU1へ再基盤化される過程

この二つは関連しているが、同一ではない。

そのため、本Bridgeでは `U1′` を正式記号としては用いない。  
代わりに、以下を用いる。

- 世界側基盤：`U_1^W`
- 観測者内在化基盤：`U_{1,O}^{(n)}`
- 次の評価区間の基盤：`U_{1,O}^{(n+1)}`

---

## 6. Rebaselining Operator / 再基盤化作用

### English

Rebaselining occurs when some higher-order structure comes to support later activity as a functional foundation. `B_O` is the Bridge's candidate update interface. Its output is always a pair.

```text
(U_{1,O}^{(n+1)}, K_O^{(n+1)}) =
    B_O(U_{1,O}^{(n)}, U_{2,O}^{(n)}; X_O^{(n→n+1)})
```

The first component is the next foundation. It must agree with the foundation extracted from `S_O^{(n+1)}` under §8's rule; a predictive implementation must check that agreement against independently assessed outcomes. The second component is the task-specific rigidity estimate (§9), recorded as unavailable when there is no valid measurement. The tuple specifies what an implementation needs to represent; it does not imply that these values can already be calculated from the inputs.

The update depends on the prior foundation and continuing world and observer conditions. `X_O^{(n→n+1)}` carries those continuing conditions, including the description from `R_O` of the relevant environmental contribution. A prospective model must restrict its inputs to information available at the specified prediction cutoff. `B_O(U_2^{(n)})` is shorthand only when the observer, previous foundation, and context are implicit; it still denotes the pair.

An update can retain, revise, add, or lose components. A window with no U₂ candidate, or with a candidate that does not sustain later use, can be recorded without classifying it as successful rebaselining. For example, a learned rule can support later judgments; a single successful exercise provides evidence of immediate performance only.

### 日本語

再基盤化は、高次構造の一部が、後続活動を支える機能的基盤になる過程である。`B_O` は本 Bridge の更新作用の候補仕様であり、戻り値は常に組である。

```text
(U_{1,O}^{(n+1)}, K_O^{(n+1)}) =
    B_O(U_{1,O}^{(n)}, U_{2,O}^{(n)}; X_O^{(n→n+1)})
```

第一成分は次の基盤である。第8章の抽出規則を `S_O^{(n+1)}` に適用した値と整合する必要があり、予測モデルにする場合は、独立に評価した結果と一致するかを検査する。第二成分は指定課題での硬直度の推定値である（第9章）。有効な測定がなければ未評価と記録する。この組は実装が表すべき項目を示すものであり、入力から値を計算できることがすでに確立したわけではない。

更新は、旧基盤と、その後も関わる世界・観測者側の条件に依存する。`X_O^{(n→n+1)}` には継続する条件と、関連する環境の取り込み方を示す `R_O` の記述を含める。将来を予測するモデルでは、指定した予測時点までに利用可能な情報だけを入力に用いる。`B_O(U_2^{(n)})` は観測者・旧基盤・文脈を省略した略記であり、この場合も組を返す。

更新には、成分の維持、修正、追加、喪失がありうる。U₂ の候補がない区間や、候補が後続活動で保持・利用されなかった区間も、再基盤化が成立しなかった例として記録できる。例えば、学んだ規則は後の判断を支えうるが、一度の練習で正答したことは即時の遂行の証拠である。

---

## 7. Spiral Structure of U-Foundation / U基盤のスパイラル構造

### English

After a structure is rebaselined, its new supporting role can affect later activity and learning. The spiral describes this possible recurrence (§§4, 6), rather than a geometrical trajectory or a proven limit. A stable foundation may support some U₂ activities in a specified context. Mere exposure to U₂ activity does not guarantee rebaselining.

U∞ remains a higher-order integrative layer or direction. It is neither a required stage of each cycle nor a guaranteed endpoint. Prediction of U∞ activation is deferred until a separate event criterion is specified.

### 日本語

ある構造が再基盤化すると、その新しい支持機能が、その後の活動や学習に関与しうる。スパイラルはこの反復的な関係（第4・6章）を記述する図式であり、幾何学的な軌道や収束を表すものではない。基盤の安定は、特定の文脈では U₂ 活動を支えうる。U₂ 活動が行われたことだけから再基盤化の成立は導けない。

U∞ は高次の統合層または統合の方向として保持する。各周期で必ず通過する段階でも、到達が保証される終点でもない。U∞ の発動に関する予測は、独立した事象判定を定義するまで保留する。

---

## 8. Relation to Preservation Schema / 保存スキーマとの関係

### English

`Π_foundation` extracts the functional foundation from the schema. The notation does not require the Core schema to be a mathematical set.

```text
U_{1,O}^{(n)} := Π_foundation(S_O^{(n)})
```

For a specified domain, first identify the candidate components of `S_O` (for example, decision rules and their relations). Fix the scoring rule across comparable windows and state the assessment conditions, delay, and task family in advance. Include a component in the assessed foundation when it is retained after the specified delay and repeatedly used to support later tasks. Test transfer on a specified new task when claiming generalization. Track any aids required. An unassessable component is not evidence of absence.

Measure initial acquisition of a U₂ candidate separately from its later supporting role. Classify rebaselining when an adequately assessed baseline and the specified follow-up show that a supporting role was newly established. To measure stability, report performance level and variation separately across comparable tasks; consistently poor performance does not establish an adequate foundation. Use outcomes distinct from those that defined membership when testing a predictive claim.

For a possible Core jump, independently score self-objectification and objectification of the meaning operation. For example, in a task with reports, score separately whether the observer treats their own response as an object of inspection and whether they examine the rule by which they assigned that response its meaning. Use a rubric that does not depend on later change. Then assess changes in the decision rules or relations of the schema, including components outside the foundation, and record whether the change persists. A changed explanation or a change in `Π_foundation(S_O)` alone is insufficient for `J`. Keep cases with evidence of meaning inversion but no detected schema change available for evaluating Core F1; assess persistence of inquiry separately for F3. Distinguish inadequate measurement from evidence of no meaningful change.

### 日本語

`Π_foundation` は、保存スキーマから機能的基盤を抽出する。Core の `S` を数学的な集合とみなすことは前提としない。

```text
U_{1,O}^{(n)} := Π_foundation(S_O^{(n)})
```

対象領域を定め、まず `S_O` を構成する候補（例えば判断規則とその関係）を特定する。比較する区間で採点規則を揃え、測定条件、遅延、課題の範囲を先に定める。指定した遅延後に保持され、後続課題を支えるために繰り返し使われた成分を、評価対象の基盤に含める。一般化を主張する場合は、指定した未見の課題で転移を測る。使用した補助も記録する。評価できなかった成分を、不存在の証拠にはしない。

U₂ の候補を獲得したかどうかと、それが後続活動を支えたかどうかは、別の時点・基準で評価する。開始時点と指定の追跡時点の両方を十分に測定し、支持機能が新たに成立した場合に再基盤化と判定する。安定性については、比較可能な課題での遂行水準とばらつきを分けて記録する。低い遂行が一定でも、十分な基盤の証拠にはならない。基盤への採否を決めた観測を、そのまま予測の成功判定には使わない。

Core のジャンプ候補を評価する際は、自己客体化と意味作用の対象化を独立に採点する。例えば報告を用いる課題では、観測者が自分の反応を検討対象として扱ったか、その反応に意味を与えた規則そのものを検討したかを別々に記録する。採点基準に後の変化を含めない。そのうえで、基盤以外の成分も含め、スキーマの判断規則や関係の変化と、その持続を評価する。説明の言い換えや `Π_foundation(S_O)` の変化だけでは `J` の条件を満たさない。意味反転の証拠が得られてもスキーマ変化が検出されなかった例は Core F1 の検討対象として残し、問いの持続と更新は F3 のために別々に測る。測定が不十分な場合と、意味のある変化がないという証拠が得られた場合を区別する。

---

## 9. Dual Nature of Rebaselining / 再基盤化の二面性

### English

Rebaselining can make later activity more stable or efficient. Some ways of establishing a rule may also make it harder to revise under changed conditions. Foundation stability and rigidity are separate properties.

One candidate proxy for `K_O` is measured on a predefined rule-switch probe:

```text
K_O estimate = old-rule errors / eligible conflict trials
```

Only include trials on which the old and new rules call for different responses, with comprehension of the task and its new rule checked independently. Set the minimum number of eligible trials before assessment. The estimate is in `[0, 1]` when measurable; an insufficient denominator gives an unavailable estimate, not a zero.

Assess later adaptation on a separate task, for example by time or corrections needed to reach the new criterion. Using the same errors for `K_O` and for the adaptation outcome would make the relationship circular. No proportionality or universal increase in rigidity is assumed.

### 日本語

再基盤化は、後続活動の安定性や効率を高めうる。規則を定着させる方法によっては、条件が変わったときに修正しにくくなる場合もある。基盤の安定性と硬直度は別の性質である。

`K_O` の測定候補の一つは、事前に定めた規則切替課題で評価する。

```text
K_O estimate = old-rule errors / eligible conflict trials
```

分子は旧規則に沿った誤答数、分母は新旧の規則で正答が異なる有効な試行数である。課題と新規則を理解していることは別に確認し、評価に必要な最小試行数を先に決める。測定できる場合の推定値は `[0, 1]` の範囲にある。分母が不足する場合は未評価であり、硬直度ゼロではない。

その後の適応は、別の課題で基準に達するまでの時間や修正回数などにより測る。`K_O` と適応結果に同じ誤答を使用すると、関係の検証が循環する。比例関係や、硬直度が必ず増加することは仮定しない。

---

## 10. Relation to the Duality Principle / 表裏性原理との関係

### English

The same structure can preserve continuity under one set of conditions and constrain revision under another. This is a candidate instance of the duality principle. Test the gain in stability and the cost of adapting separately; a stable and flexible foundation is possible.

### 日本語

同じ構造が、ある条件では連続性を支え、別の条件では更新を制約しうる。これは表裏性原理の適用候補である。安定性の向上と適応にかかる費用は別々に検査する。安定と柔軟性は両立しうる。

---

## 11. Local Environment and Daily Maintenance / 局所環境と日常メンテナンス

### English

Local maintenance can instantiate `O ↔ W_local`: the observer changes the placement of tools or the schedule, the changed conditions affect subsequent activity, and the feedback informs later adjustments. Record the intervention, the environment before and after it (for example, search time or interruptions), the cost of maintenance (such as time and effort), and a later outcome distinct from the intervention, such as retention or transfer on a specified task. An observational association alone does not identify the direction or completeness of this loop.

At the sleep interface, record three distinct kinds of variables:

- **Opportunity:** time available for rest and environmental conditions such as noise.
- **Realized state:** observed or estimated sleep timing and continuity; report the measurement method. Record self-reported rest separately from the sleep measure.
- **Outcome:** subsequent performance, retention, or assessed schema maintenance or change. Repeated observations are needed to distinguish temporary performance changes from durable ones.

Ordinary adjustment alone does not establish a jump. Classify `J` by [Core §4.2](../mirror_core_theory.md#42-awakening-jump-subjectivation-jump): self-objectification and meaning inversion generate a new preservation schema that establishes continuity for the next phase. Physiological awakening and rebaselining are assessed separately. Mismatch, load, and rigidity are candidate contributors to specific transition pathways. Their thresholds are not claimed to be necessary or sufficient for every `J`; any such threshold model belongs in the [Jump Points](bridge_mirror_x_jump_points.md) and [Deficit / Information Load](bridge_mirror_x_deficit_load.md) extensions.

### 日本語

日常メンテナンスは `O ↔ W_local` の観測例になりうる。観測者が道具の配置や予定を変え、変わった条件がその後の活動に影響し、その結果が次の調整に返る、という過程である。作業内容、作業前後の環境（探索時間や中断回数など）、作業の費用（時間・労力など）、および指定課題での保持・転移など後続の結果を別に記録する。観察上の関連だけで、この循環の向きや全体が特定できるわけではない。

睡眠との接続では、次の三種類の変数を区別する。

- **機会：** 休息に使える時間枠と、騒音などの環境条件。
- **実際の状態：** 睡眠の時刻と連続性の観測値または推定値。測定法を明示し、主観的休息感は睡眠の測定値と別に記録する。
- **結果：** その後の遂行、保持、保存スキーマの維持または変化。一時的な遂行変化と持続的な変化の区別には、繰り返しの観測が必要である。

日常調整だけではジャンプの成立を示さない。`J` は [Core 第4.2章](../mirror_core_theory.md#42-awakening-jump-subjectivation-jump)に従い、自己客体化と意味反転を通じて、次の段階の連続性を支える新しい保存スキーマが生成される事象として判定する。睡眠からの生理的覚醒と再基盤化は別に評価する。差分・負荷・硬直は、特定の遷移経路に寄与する候補要因である。その閾値をすべての `J` の必要条件や十分条件とはせず、閾値モデルは [Jump Points](bridge_mirror_x_jump_points.md) と [Deficit / Information Load](bridge_mirror_x_deficit_load.md) の拡張で検討する。

---

## 12. Interface with AI as an Auxiliary Mirror / 補助ミラーAIとの接続

### English

Here `AI_tool` denotes an external aid used by the human observer. Its output can be part of the experience that the observer processes through `M_O`. The preservation schema may remain unchanged; if it changes, only the components that satisfy §8's measurement criteria count as new or revised foundation components.

```text
AI-assisted experience → M_O → S_O after exposure (possibly unchanged)
assessed S_O → Π_foundation → U_{1,O}
```

Measure immediate assistance while the tool is available (for example, accuracy or time), durable retention and transfer on later tasks with the tool withheld when appropriate, and learned skill in using and checking the tool on a new assisted task. Immediate usefulness can occur without durable schema change. Durable adoption can also preserve an error, so check accuracy and the ability to revise independently. This interface concerns the human observer; an independent AI observer and Dual-U coupling remain separate topics.

### 日本語

ここで `AI_tool` は、人間の観測者が使う外部の補助手段である。AI の出力は、観測者が `M_O` を通して処理する経験に含まれうる。保存スキーマが変化しない場合もあり、変化した場合にも、新規・更新された基盤に数えるのは第8章の測定条件を満たす成分である。

```text
AI-assisted experience → M_O → S_O after exposure (possibly unchanged)
assessed S_O → Π_foundation → U_{1,O}
```

ツール利用中の即時効果（正確性や所要時間など）、必要に応じてツールを外した後続課題での保持・転移、そして新しい課題でツールを使い検証する技能を、別々に測る。持続的なスキーマ変化がなくても、その場では有用な場合がある。一方、誤った内容が持続的に採用されることもあるため、正確性と修正能力は別に評価する。この接続は人間の観測者についてのものであり、AI の独立した観測系や Dual-U 結合は別の課題である。

---

## 13. Predictions / 予測

### English

The following expectations apply only in the domains and time windows specified for each test (§14):

1. A prespecified account of observer-specific uptake can improve prediction of later foundation stability over a model using external conditions and baseline performance alone.
2. Given independently verified U₂ acquisition, specified learning conditions can improve delayed supporting use on later tasks relative to a comparison condition.
3. A specified mode of rebaselining can increase rigidity under a valid rule change. Whether a rigidity estimate predicts adaptation on another task is a separate question.
4. In a specified AI-assisted task, active explanation and checking may improve delayed retention or transfer relative to otherwise comparable assistance.
5. A specified change in the local environment, such as fewer interruptions, may improve a later task outcome once its maintenance cost is recorded.

The claim that foundation stability supports later U₂ activity can be tested separately by measuring that activity independently. No U∞ activation prediction is made here.

### 日本語

以下は、各検査で指定する対象領域と観測窓に限った予測である（第14章）。

1. 観測者固有の取り込み方を事前に定義したモデルは、外的条件と開始時の遂行水準だけを使うモデルより、後の基盤安定性の予測を改善しうる。
2. U₂ の獲得を独立に確認したうえで、特定の学習条件は、比較条件よりも、遅延後にその構造を利用して後続課題を行う能力を高めうる。
3. 特定の定着条件では、明確な規則変更に対する硬直度が高まりうる。硬直度の推定値が別課題での適応を予測するかは、別に調べる。
4. 特定の AI 補助課題では、自己説明・検証を加えることで、それ以外の条件を揃えた補助と比べ、遅延後の保持や転移が改善しうる。
5. 中断の減少など、局所環境に加えた特定の変化は、維持に必要な費用も記録したうえで、後続課題の結果を改善する可能性がある。

基盤安定性が後の U₂ 活動を支えるという別の仮説は、その活動を独立に測定して検査できる。本書では U∞ の発動を予測しない。

---

## 14. Falsification Hooks / 反証フック

### English

Before testing a claim, specify the task and population, observation window, measured outcome, comparison, direction, minimum effect, measurement precision, and revision decision. For example, if the claim requires a positive gain of at least `δ`, an adequately precise estimate with an upper uncertainty bound below `δ` counts against that specified claim. A result too imprecise to test the bound is inconclusive. UF1–UF5 target separate Bridge hypotheses; an unsuccessful prediction does not show that an unobserved process is absent.

| Hook | Comparison and outcome | Revise if the specified prediction fails |
|---|---|---|
| UF1 | Compare an uptake model with a matched external-conditions baseline on held-out windows. Evaluate prediction of later stability using an independent outcome. | The proposed `R_O` predictors and their added predictive value. An immediate external effect is compatible with this test. |
| UF2 | Verify U₂ acquisition before assigning a practice condition or its matched comparator. Compare delayed supporting use and specified transfer. | The target-domain rebaselining prediction, rather than the possibility of rebaselining in all settings. |
| UF3 | Compare fixed-rule and varied practice for a predefined rule change, controlling task comprehension and practice exposure. Measure `K_O` on an independent probe and any claimed adaptation effect on a different task. | The rigidity or adaptation effect under those training conditions. Flexible rebaselining remains possible. |
| UF4 | Compare the same AI assistance with versus without specified explanation and verification, controlling task exposure and time. Score delayed retention or transfer separately from assisted output. | The proposed benefit of those observable integration steps. The comparison does not measure the absence of `M_O`. |
| UF5 | Compare a defined environmental condition or maintenance intervention against a stated baseline. Measure a later outcome, such as cross-task transfer, and record maintenance cost. | The environmental effect for that design. A purely observational design tests association. |

Core F1–F4 remain separate. Check F1 against independently scored schema change, including non-foundation structure, and F3 against independently assessed inquiry and renewal. UF1's conditions and UF5's local outcomes do not establish or replace F2's criterion about stable subjectivity and reciprocal reflection. UF4 concerns an external aid for the human observer and supplies no test of F4's Dual-U claim.

### 日本語

各仮説を検査する前に、対象課題・母集団、観測窓、測定する結果、比較条件、予測の方向、最小効果、測定の精度、修正条件を定める。例えば「改善が少なくとも `δ`」という予測なら、十分な精度の推定で不確実性区間の上限が `δ` を下回る場合、その限定予測を修正する根拠となる。その境界を判定できる精度がなければ結論を保留する。UF1〜UF5 は個別の Bridge 仮説を対象とし、予測が支持されなかったことから未観測過程の不存在を結論しない。

| フック | 比較・結果の測定 | 指定した予測が外れた場合の修正対象 |
|---|---|---|
| UF1 | 取り込み方を含むモデルを、外的条件を使う比較モデルと、学習に使っていない観測窓で比べる。後の安定性を独立の結果指標で評価する。 | 提案した `R_O` の予測変数と予測改善の仮説。外的条件の即時効果があってもこの検査と両立する。 |
| UF2 | U₂ の獲得を確認した後、練習条件または条件を揃えた比較群に割り付ける。遅延後の後続課題での支持機能と、指定した転移を比べる。 | 対象領域での再基盤化の予測。あらゆる条件で再基盤化が不可能だとは判定しない。 |
| UF3 | 固定規則の練習と変化を含む練習を、課題理解や練習量を揃えて比較する。独立課題で `K_O` を測り、適応への効果を主張する場合は別課題を使う。 | その定着条件での硬直化・適応効果。柔軟な再基盤化は排除しない。 |
| UF4 | 同じ AI 補助の下で、指定した自己説明・検証の有無を、課題への曝露と時間を揃えて比較する。利用中の成果と遅延後の保持・転移を分けて測る。 | 観測可能な統合手続きの追加効果。この比較で `M_O` の不存在は測れない。 |
| UF5 | 指定した環境条件やメンテナンスの介入を基準条件と比べ、課題間の転移など後続の結果を測る。作業費用も記録する。 | その設計で予測した環境効果。観察のみの設計で検査できるのは関連である。 |

Core の F1〜F4 は別に適用する。F1 では基盤以外の成分を含むスキーマ変化を独立に採点し、F3 では問いの持続と更新を別々に評価する。UF1 の外的条件や UF5 の局所的成果だけでは、安定した主体性と相互反射に関する F2 の条件を確認したことにならない。UF4 は人間に対する補助手段の検査であり、Dual-U に関する F4 の検査ではない。

---

## 15. Not Covered in This Bridge / 本Bridgeで扱わないもの

### English

This bridge does not fully cover:

- AI as an independent observing system,
- Dual-U coupling between human and AI agents,
- destructive mirror coupling,
- trauma or schema collapse,
- death, inheritance, and civilizational information transfer,
- zeta or prime structures,
- full empirical measurement protocols.

These should be handled in separate bridge documents.

### 日本語

本Bridgeでは、以下を本格的には扱わない。

- 独立した観測系としてのAI
- 人間AI間のDual-U結合
- 崩壊ミラー結合
- トラウマまたは保存スキーマ崩壊
- 死、継承、文明的情報転移
- ζ構造または素数構造
- 完全な実証測定プロトコル

これらは、別のBridge文書で扱う。

---

## 16. Summary / 要約

### English

World-side conditions can contribute to a foundation through observer-specific internalization. Within the preservation schema, the foundation is the part that supports later activity. Rebaselining can change which structures occupy that role. Measure any accompanying gains in stability or costs of revision separately. Each extension uses the Core definition of `J` and tests its own proposed contributions.

### 日本語

世界側条件は、観測者ごとの取り込み方を通じて、基盤形成に寄与しうる。保存スキーマ内の基盤は、後続活動を支える部分である。再基盤化により、その役割を担う構造が変わりうる。安定性の向上や修正の費用は別々に測る。各接続では Core の `J` を適用し、その接続が提案する効果を個別に検査する。
