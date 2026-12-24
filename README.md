# bone_quiz

![test](https://github.com/kokesineko/robosys2026-Assignment2/actions/workflows/test.yml/badge.svg)


- 骨の和名と英名に関するクイズを定期的に配信するROS 2 パッケージです。
## ノードとトピック

### `quiz_publisher`
- ランダムに選んだ骨の名前からクイズの問題文を生成し、一定間隔でトピックにパブリッシュするノードです。

* **パブリッシュするトピック**: `/bone_quiz` (`std_msgs/msg/String`)

### パラメータ
* `interval` (float, デフォルト: `2.0`): クイズを配信する間隔(秒)。`0.0`以下の値が指定された場合はデフォルト値(`2.0`秒)で動作します。
* `mode` (string, デフォルト: `ja_to_en`): 出題モードを切り替えます。
  * `ja_to_en`: 日本語の骨の名前から英語名を問う問題を出題
  * `en_to_ja`: 英語の骨の名前から日本語名を問う問題を出題
  * `with_answer`: 日本語名と英語名の両方を出力

## 使い方

ワークスペースでビルドおよびセットアップを行ったあと、ノードを起動します。

```bash
$ ros2 run bone_quiz quiz_publisher
```

# 著作権と1[]ライセンス
- このソフトウェアパッケージは、3条項BSDライセンスの下、再頒布および使用が許可されます。
- © 2026 Utaka Mantani
