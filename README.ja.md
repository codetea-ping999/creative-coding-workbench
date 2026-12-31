# Creative Coding Workbench

**クリエイティブ制作の候補13件を、用途・実行環境・ライセンスで選ぶための集約キット。**

[English](README.md) · [日本語カタログ](docs/CATALOG.ja.md) · [評価基準](docs/REVIEW.md) · [追加20件の重複整理と制作ルート](docs/STUDIO_ROUTES.md)

共有された途中までのURLと名称を照合し、13件の正式リポジトリを確認しました。固定SHAのREADME、取得時点の最新安定Release（6件、Latest Releaseを確認できなかった7件）を記録。上流コードや作品、音源、映像、モデルの取得・同梱・実行はしていません。

| 作りたいもの | 候補 |
|---|---|
| 映像的・没入型Web | MotionSites、Scroll World、Walk-In |
| 造形風アニメーション | Claymation、Papercraft、Stickman、Lemo Animi |
| 既存の対話型体験 | Tailfin、Abyssal Garden |
| 教育用シミュレーション | Teardown、Factory Skill |
| 3D世界モデル研究 | HY-World 2.0 |
| 作品の参照のみ | Claude of Tanks |

**汎用生成器と既存作品、スキル、研究モデルは別物です。** Scroll Worldは映像クリップ連結、Papercraftはデジタルの紙風表現、HY-Worldは重み・GPU等の別検証が必要。既存作品が任意の作品を生成できる保証はありません。

## 読み取り専用CLI

Python 3.11以上・標準ライブラリ。ネット通信・認証・画像動画音楽生成・エンジン起動・インストールなし。

```sh
python3 workbench.py validate
python3 workbench.py list --category animation
python3 workbench.py show scroll-world
python3 workbench.py plan --profile silent-animation
python3 workbench.py plan --profile benign-education
python3 workbench.py plan --profile world-research
python3 render_catalog.py --check
python3 -m unittest discover -s tests -v
```

用途に合う候補と実施前の評価条件を選べます。HY-WorldとLemo Animiはライセンス・環境の確認待ち。参照のみのゲームは実行計画に入りません。

- [13件の固定SHA・安定版メタデータ](sources.lock.json)
- [日本語用途・要件・限界一覧](docs/CATALOG.ja.md)
- [品質検証・素材・費用チェック](docs/REVIEW.md)

当リポジトリの自作コード・文書のみMIT。MotionSites例題の一部素材等、Lemo Animiの非商用・版別条件、HY-Worldの独自ライセンス等は別。技術的互換性、商用利用、実機性能・出力品質は未検証です。
