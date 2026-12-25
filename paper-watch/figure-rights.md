# 研究ウォッチ：新規6記事の図版権利確認

確認日：2026年10月24日。対象版をarXiv v1に固定。これはサイトの管理記録であり、各図の利用条件をサイト全体へ一律に適用するものではありません。

## 判断基準

- arXivに掲載されている事実、無料閲覧、学術的引用、著者名の表示だけを転載許諾としません。各論文自身の概要ページの「view license」とHTML本文のライセンス表示を照合しました。
- 採用するのは著者ら自身の解析・計算図。図とキャプション、関連節に第三者の別権利表示や転載クレジットがないことを確認しました。出版社版・別論文の図・写真には、この許諾を拡張しません。
- [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)は著作者・原典・ライセンスの表示と変更点の明示を条件に利用します。
- [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)のアンモニア図は同ライセンスを保持します。元SVGを無改変で複製し、図と記事の解説文を区別します。今後この図の翻案を配布する場合もShareAlike条件を守る必要があります。図を含む一覧やサイト全体の文章を一律にCC BY-SAへ変更したという意味ではありません。
- 画像の表示縮小、PNG→可逆WebP変換を明示。図内のパネル、目盛、凡例、注記は削除・描き換えしていません。日本語キャプションは紹介記事側の説明です。
- [arXivの再利用案内](https://info.arxiv.org/help/license/reuse.html)と[非独占配布ライセンス](https://arxiv.org/licenses/nonexclusive-distrib/1.0/license.html)を参照。後者はarXivへの配布許諾であり、本サイトの図版転載根拠にはしません。

## ngc6302-pah-formation

- 対応記事：`ngc6302-pah-formation/index.html`
- 原論文：*JWST observations of the planetary nebula NGC 6302 IV: PAH spectral characteristics, formation and evolution*。Nicholas Clark et al.（2026）。
- **採用：原著 Figure 2**。記事内は図1、一覧にも同じファイルの縮小表示を使用。
- 一次根拠：[arXiv v1概要](https://arxiv.org/abs/2610.30441v1)のview license → [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。本文冒頭のLicense表示も一致。
- 原著図・キャプション：https://arxiv.org/html/2610.30441v1#S4.F2
- 取得元画像：https://arxiv.org/html/2610.30441v1/template_spectra.svg
- 選定理由：著者らが星雲内の四つの領域から取り出した代表スペクトルです。横軸は波長、縦軸は表面輝度。縦の破線は主なPAH放射帯、色付きの破線は各スペクトルの連続光、灰色部分は装置由来の影響がある範囲です。領域間の違いが、PAHの状態を比較する出発点になります。
- 別権利確認：採用図は本論文の著者らによる作図。図・キャプション・関連節に、この図を論文の明示ライセンスから除外するクレジットや条件は確認されませんでした。先行研究や解析ソフトの引用を、そのまま第三者の図の転載とみなしたものではありません。
- 加工：原著HTMLのSVGを無改変で複製。表示サイズのみCSSで調整。
- 配置：`paper-watch/images/ngc6302-pah-formation/template-spectra.svg`（701 × 367、843,360 bytes）。
- 掲載ファイルSHA256：`6c20de435786ee418f157edb8ee3da7834903703ec55a3e8d1d6fa2b40777d6a`
- ページ上のattribution：出典：Nicholas Clark et al.（2026）。© 著者。原著図・キャプション（arXiv v1） · CC BY 4.0。原著HTMLのSVGを無改変で複製。表示サイズのみCSSで調整。日本語の解説は本サイトによります。
- 原著キャプションの照合点：NGC 6302自身の4領域の代表スペクトル。Orion Barの比較スペクトルを含む図3〜7は今回使わない。灰色は装置由来の影響、破線はPAH位置と連続光。

## krome-x-astrochemistry

- 対応記事：`krome-x-astrochemistry/index.html`
- 原論文：*KROME-X: a GPU-ready library for chemistry and microphysics in astrophysical simulations*。Alessandro Lupi, Tommaso Grassi & Stefano Bovino（2026）。
- **採用：原著 Figure 3**。記事内は図1、一覧にも同じファイルの縮小表示を使用。
- 一次根拠：[arXiv v1概要](https://arxiv.org/abs/2610.28917v1)のview license → [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。本文冒頭のLicense表示も一致。
- 原著図・キャプション：https://arxiv.org/html/2610.28917v1#S5.F3
- 取得元画像：https://arxiv.org/html/2610.28917v1/performance.svg
- 選定理由：著者らが同じ許容誤差の条件で比較した、ベンチマークごとの1セルあたりの計算時間と高速化率です。試験問題によって改善の幅が異なります。ここでの従来コードとの比較と、本文で述べるGPU対CPUの比較は別の試験です。最大の速度比を任意の計算へ適用することはできません。
- 別権利確認：採用図は本論文の著者らによる作図。図・キャプション・関連節に、この図を論文の明示ライセンスから除外するクレジットや条件は確認されませんでした。先行研究や解析ソフトの引用を、そのまま第三者の図の転載とみなしたものではありません。
- 加工：原著HTMLのSVGを無改変で複製。表示サイズのみCSSで調整。
- 配置：`paper-watch/images/krome-x-astrochemistry/solver-performance.svg`（405 × 269、68,367 bytes）。
- 掲載ファイルSHA256：`86fee6e41528ecc82accdc1778afca3a7ee75f7169780d1ebe76f95c83fa1f1f`
- ページ上のattribution：出典：Alessandro Lupi, Tommaso Grassi & Stefano Bovino（2026）。© 著者。原著図・キャプション（arXiv v1） · CC BY 4.0。原著HTMLのSVGを無改変で複製。表示サイズのみCSSで調整。日本語の解説は本サイトによります。
- 原著キャプションの照合点：ベンチマークの1セルあたりsolver時間と高速化率。GPU/CPU比較の図7と混同しない。

## ammonia-multiple-velocity-components

- 対応記事：`ammonia-multiple-velocity-components/index.html`
- 原論文：*Ammonia Fitting of Multiple Velocity Components in High-Mass Star-Forming Regions*。T. Withers et al.（2026）。
- **採用：原著 Figure 2**。記事内は図1、一覧にも同じファイルの縮小表示を使用。
- 一次根拠：[arXiv v1概要](https://arxiv.org/abs/2610.28746v1)のview license → [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。本文冒頭のLicense表示も一致。
- 原著図・キャプション：https://arxiv.org/html/2610.28746v1#S3.F2
- 取得元画像：https://arxiv.org/html/2610.28746v1/Figures-RequiresThirdComp_78_49.svg
- 選定理由：著者らがM17の一つの画素で比較したNH₃スペクトルです。上段は一成分、中段は二成分、下段は三成分のフィットで、成分を分けると推定される線幅も変わります。これは全領域の代表値ではなく具体例です。衛星線群の強度にはモデルとのずれも残り、原著では超微細構造の強度異常として議論されています。
- 別権利確認：採用図は本論文の著者らによる作図。図・キャプション・関連節に、この図を論文の明示ライセンスから除外するクレジットや条件は確認されませんでした。先行研究や解析ソフトの引用を、そのまま第三者の図の転載とみなしたものではありません。
- 加工：原著HTMLのSVGを無改変で複製。表示サイズのみCSSで調整。
- 配置：`paper-watch/images/ammonia-multiple-velocity-components/velocity-components.svg`（429 × 275、211,743 bytes）。
- 掲載ファイルSHA256：`4f3bbe15c0845a0a85b491363cdfc807aff1ff1908df2177cbef853fd9ff22cb`
- ページ上のattribution：出典：T. Withers et al.（2026）。© 著者。原著図・キャプション（arXiv v1） · CC BY-SA 4.0。原著HTMLのSVGを無改変で複製。表示サイズのみCSSで調整。日本語の解説は本サイトによります。
- 原著キャプションの照合点：M17の同一画素の1/2/3成分フィット。超微細構造の強度異常による残差も注記。既存KEYSTONEデータから当該著者らが比較図を作成。

## phosphaethynyl-molecules

- 対応記事：`phosphaethynyl-molecules/index.html`
- 原論文：*A Potential New Dimension of Astrophysical Aromatic Functionalization: Phosphaethynyl (CP) Derivatives*。Reace H. J. Willis, Vincent J. Esposito, Thomas H. Speak, Ilsa R. Cooke & Ryan C. Fortenberry（2026）。
- **採用：原著 Figure 1**。記事内は図1、一覧にも同じファイルの縮小表示を使用。
- 一次根拠：[arXiv v1概要](https://arxiv.org/abs/2610.30509v1)のview license → [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。本文冒頭のLicense表示も一致。
- 原著図・キャプション：https://arxiv.org/html/2610.30509v1#S2.F1
- 取得元画像：https://arxiv.org/html/2610.30509v1/c-C3HCP_PES_Final-wide.png
- 選定理由：著者らが計算したc-C₃H₂とCPの反応のエネルギー図です。数値は反応物を基準にしたエネルギー（kcal/mol）です。橙色と濃灰色の実線は異なる中間体を経る経路、黒い破線は中間体間の水素移動を表します。色の異なる数値には計算法の違いも含まれます。反応物を上回る障壁がないという予測を示す図で、実際の天体内の反応速度や存在量を測ったものではありません。
- 別権利確認：採用図は本論文の著者らによる作図。図・キャプション・関連節に、この図を論文の明示ライセンスから除外するクレジットや条件は確認されませんでした。先行研究や解析ソフトの引用を、そのまま第三者の図の転載とみなしたものではありません。
- 加工：PNGを1655 × 742から1600 × 717 pxへ縮小し、可逆WebPで保存。図の範囲・内容は保持。
- 配置：`paper-watch/images/phosphaethynyl-molecules/reaction-energy.webp`（1600 × 717、66,186 bytes）。
- 掲載ファイルSHA256：`d722e5b97c7c84189e636f439614d80c154028ec298ac2faa036952318a67af4`
- ページ上のattribution：出典：Reace H. J. Willis, Vincent J. Esposito, Thomas H. Speak, Ilsa R. Cooke & Ryan C. Fortenberry（2026）。© 著者。原著図・キャプション（arXiv v1） · CC BY 4.0。PNGを1655 × 742から1600 × 717 pxへ縮小し、可逆WebPで保存。図の範囲・内容は保持。日本語の解説は本サイトによります。
- 原著キャプションの照合点：c-C3H2 + CPのポテンシャルエネルギー面。中間体I1/I2、黒破線は水素移動。著者らの量子化学計算と分子構造図。

## shock-chromosphere-mass-transfer

- 対応記事：`shock-chromosphere-mass-transfer/index.html`
- 原論文：*Enhanced Mass Transfer from Extended Shock-Supported Stellar Chromospheres*。
- 取得・確認元：[arXiv v1概要](https://arxiv.org/abs/2610.29323v1)・[公開本文](https://arxiv.org/html/2610.29323v1)。
- 一次根拠：概要のview license → [arXiv non-exclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/license.html)。
- **不採用：全図。利用図番号なし、図の取得・配置なし、attributionなし。**
- 不採用理由：著者コメントではPASP査読後の改訂段階。公開原稿のライセンスは非独占配布で、転載を認める個別の出版社条件・許諾は確認できませんでした。
- 対応：本文と書誌情報を整えて図なしで掲載。一覧にも擬似的な論文図や代替画像は追加しません。

## neural-astrochemistry-tmc1

- 対応記事：`neural-astrochemistry-tmc1/index.html`
- 原論文：*A neural-network model to find correlations in astrochemical space*。
- 取得・確認元：[arXiv v1概要](https://arxiv.org/abs/2610.30842v1)・[公開本文](https://arxiv.org/html/2610.30842v1)。
- 一次根拠：概要のview license → [arXiv non-exclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/license.html)。
- **不採用：全図。利用図番号なし、図の取得・配置なし、attributionなし。**
- 不採用理由：A&A掲載決定の著者コメントはありますが、本原稿の公開版は非独占配布ライセンス。掲載決定や他のA&A論文のCC表示だけから、この原稿の図を転載可能とは推定しません。個別の出版社版ライセンスは確認できませんでした。
- 対応：本文と書誌情報を整えて図なしで掲載。一覧にも擬似的な論文図や代替画像は追加しません。

## 既存3記事と証拠の追跡

- 既存3図は差し替え・加工せず保持。版・図番号・CC BY 4.0の根拠は[sources.md](./sources.md)の各記事記録を参照。既存のattributionも保持。
- 上記の一次根拠URLと図番号を再確認できるよう、版番号を固定しました。今回取得した概要HTMLと本文HTMLのSHA256は以下のとおりです（確認用HTML自体はリポジトリへ再配布しません）。

| arXiv v1 | 概要HTML SHA256 | 本文HTML SHA256 |
| --- | --- | --- |
| 2610.29323 | `30ab0627b17fd2bf15303b03afed41bb6378b758ced45d4858f18bd7e193e373` | `039aa1bb14850323622871a843f31bf6f8e5a320ef8866a1b116dee8dc658c2f` |
| 2610.30441 | `47c785f7b136a414f198465ebda096dc4204d6486fe1078005639022021a0659` | `cf112b555022442e05056cdf7b47e15354d8e3a534938317c693cd99499506f4` |
| 2610.30842 | `5e282ae84237f4abc3fe48f052651a93d052a174a38366ce4ff33ae7161dcbf2` | `034f8828d20ce8ab85166ad60631752b7b451278232ceca5569e11dc0025ab99` |
| 2610.28917 | `e557c2575e107be0f9cb98e20b09ab0c769146f636c005ad2b49e7641ea5a036` | `662baf0e92d3b2c079e15133bb354e3f9a48c4584817399a25037ce8b3b79a07` |
| 2610.28746 | `741b1598b5b5716525711ff6cd0db43bd5ac9e6363fced6312b01e849638bf44` | `04e00df0ae711319e192ff3c4b32733dd079a77c2776cfc8ca94542dfb006e78` |
| 2610.30509 | `8a92ab5bf6d1704305587d397627c16219285d2bf701d94f40a50610bbfbc7ff` | `e875bb15218a94131d647872b9241a7ab29e9b6041ba00741a92452a8c7ef69e` |

## 2026年10月30日追加記事：図版の確認・掲載記録

各arXiv v1のHTMLには CC BY 4.0 が明示されています。採用図は当該原著中の図とキャプションを個別に確認し、第三者画像の転載や別ライセンスの表示は見当たりません。図中の既発表観測データ・比較研究は各原著のキャプションに出典があります。作者が作成した図をarXiv HTMLの表示画像から取得し、画像自体は変換・クロップせず保存。図番号、著者、原図、ライセンスと日本語解説を記事に表示しています。一覧は同じ画像の縮小表示です。

- T. J. Millar（2026）、[arXiv:2610.36369v1 Figure 1](https://arxiv.org/html/2610.36369v1#S3.F1)、[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。取得ファイル `irc10216-silicon-carbon-chains/images/abundance.svg`。
- Mathias Schultheis, Maria-Rosa L. Cioni, Samuele Anoardo（2026）、[arXiv:2610.37385v1 Figure 4](https://arxiv.org/html/2610.37385v1#S2.F4)、[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。取得ファイル `lmc-agb-star-formation-history/images/history.svg`。 他研究の比較結果を含むため原著キャプションの出典を参照。
- Yuma Takeichi, Daichi Tsuna, Daichi Hiramatsu, Morgan MacLeod, Masato Sato（2026）、[arXiv:2610.37574v1 Figure 7](https://arxiv.org/html/2610.37574v1#S4.F7)、[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。取得ファイル `dust-electron-capture-supernovae/images/light-colour.svg`。 他研究の比較結果を含むため原著キャプションの出典を参照。
- Kyung-Won Suh（2026）、[arXiv:2610.33991v1 Figure 8右](https://arxiv.org/html/2610.33991v1#S4.F8)、[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。取得ファイル `oxygen-rich-agb-star-catalog/images/colour-magnitude.png`。 右パネルのみ選択。
- Jeremy Darling, Jennie Paine, Matthew Hosek Jr., Shoko Sakai, Stefan Gillessen, Tatsuya Akiba-Lewis, Andrea Ghez, Frank Eisenhauer, Reinhard Genzel（2026）、[arXiv:2610.31766v1 Figure 1](https://arxiv.org/html/2610.31766v1#S1.F1)、[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。取得ファイル `galactic-center-sio-reference-frame/images/maser-motion.png`。
- Rudnitskij（2002）：出版社版の図の第三者転載許可を確認できないため原著図は不採用。[原著本文](https://doi.org/10.1071/AS02018)を参考に、本サイトで独立に作成した概念図 `variable-star-molecular-masers/images/maser-concept.svg` を掲載。距離・時間の数値は設定せず、推測された因果関係として表示。原著図の複製・改変ではない。
- Naunet Leonhardes-Barboza, Andrea Antoni, Morgan MacLeod, Angela Twum, Enrico Ramirez-Ruiz（2026）：[arXiv:2610.31755v1 Figure 4](https://arxiv.org/html/2610.31755v1#S4.F4)、[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。以前から掲載している無加工SVGを維持。


## 2026年11月7日追加：6記事の図版判定

概要のview licenseとarXiv v1 HTMLのLicense表示を照合。採用図はキャプション・関連節・実画像を確認し、写真や転載図、当該図を除外する別権利表示は見当たりませんでした。観測サーベイやソフトウェアの出典は原著を参照し、データの出典と第三者画像の転載を区別しています。画像はバイト単位で無改変、CSSによる表示縮小のみ。原著PDFは配置しません。CC BYは帰属・原典・ライセンス・変更点を表示し、CC BY-SA図は同ライセンスを保持します。今後翻案を配布する場合もShareAlike条件が必要です。記事本文やサイト全体を一律に同ライセンスとするものではありません。

### long-period-carbon-mira

- 原著：Ming To Suen, Kishalay De, Sam Rose, Rajorshi Bhattacharya, Viraj Karambelkar, Michael C. B. Ashley, Cuc Dinh, Nicholas Earley, Danielle Frostig, Matthew Hankins, Charles D. Kilpatrick, Mansi M. Kasliwal, Anna M. Moore, Roberto Soria, Aswin Suresh, Tony Travouillon（2026）、*Infrared spectroscopy of the longest-period Galactic Mira variables from Palomar Gattini-IR: Identification of a candidate thermally pulsing Super-Asymptotic Giant Branch star*。
- 使用版：[arXiv:2610.38685v1](https://arxiv.org/abs/2610.38685v1) ／ [HTML本文](https://arxiv.org/html/2610.38685v1)。
- 判定：原著図は不採用。概要のview licenseとHTML本文はarXivの非独占配布ライセンス。第三者による図の再配布を許す根拠は未確認。
- 候補：Figure 1（光度曲線）、Figure 3（スペクトル）。転載許可が未確認のため画像を取得・配置せず、原著本文にリンク。

### necklace-nebula-kinematics

- 原著：E. Santamaría, J. A. Toalá, L. Sabin, M. A. Guerrero, G. Ramos-Larios（2026）、*A morpho-kinematic view of the Necklace nebula*。
- 使用版：[arXiv:2610.38858v1](https://arxiv.org/abs/2610.38858v1) ／ [HTML本文](https://arxiv.org/html/2610.38858v1)。
- 判定：今回は図なし。arXiv非独占配布ライセンスを転載根拠にしない。
- 出版社受理原稿ページ：https://academic.oup.com/mnras/advance-article/doi/10.1093/mnras/stag2030/8997910 。ブラウザで2026年10月24日公開、© The Author(s) 2026、CC BY 4.0表示を直接確認。したがって論文全体を「転載不可」とは判定しない。
- 再検討した候補：出版社受理原稿 Figure 2（観測とSHAPEモデルの[N II] PV図）。出版社ページのPDFリンクへの取得はセキュリティ検証・配信先への遷移後に失敗し、当該版の実画像と個別の別権利表示を最終照合できなかった。arXivの似た図へ出版社の許諾を無条件に適用せず、画像の取得・公開配置は行わない。
- 対応：記事本文を完成させ、出版社原著とarXiv本文へリンク。確認済みの出版社ライセンスと、未完了の図別照合を区別する。

### long-secondary-period-phase-offsets

- 原著：D. M. Skowron, I. Soszyński, P. Iwanek, P. A. Kołaczek-Szymański（2026）、*Phase Offsets Between the Minimum Light and Radial Velocity in Long Secondary Period Stars*。
- 使用版：[arXiv:2611.07018v1](https://arxiv.org/abs/2611.07018v1) ／ [HTML本文](https://arxiv.org/html/2611.07018v1)。
- 採用：原著 Figure 5。概要のview licenseとHTML冒頭はいずれも[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。
- 図・キャプション：https://arxiv.org/html/2611.07018v1#S3.F5
- 図の読み方・選定理由：良質標本の規格化したVバンド光度（各パネル上段）と視線速度（下段）。左からLSP星100個、ミラ型40個、半規則型180個で、狭い画面では上から同じ順に並びます。横軸は光度最小を基準にした位相、赤線は平均です。規格化した図なので、集団間の絶対振幅は比較できません。
- 第三者素材：図・キャプション・関連節に別権利表示なし。各著者による観測解析・計算結果の作図。写真・転載図は含まれない。
- 加工：画像自体は無改変。表示縮小と画面幅による3パネルの配置替えのみ。原著図番号、全著者、©、出典、ライセンス、加工内容を図注に表示。
- 取得元：https://arxiv.org/html/2611.07018v1/usrednione_V_rv_LSP_100.png
  - 配置：`paper-watch/long-secondary-period-phase-offsets/images/lsp.png`（856 × 965 px、278774 bytes）。SHA256：`d2ef981863ccf4651039df0c7ca4c3a5b3acb99e8aa5dc36802d345ad78f2464`。
- 取得元：https://arxiv.org/html/2611.07018v1/usrednione_V_rv_MIRAS_40.png
  - 配置：`paper-watch/long-secondary-period-phase-offsets/images/miras.png`（856 × 965 px、151936 bytes）。SHA256：`38827b3e3c6a58d9535eaa563867c9c7a5fd0102b65901cb4f8410ff23a8f2a7`。
- 取得元：https://arxiv.org/html/2611.07018v1/usrednione_V_rv_SRV_180.png
  - 配置：`paper-watch/long-secondary-period-phase-offsets/images/srv.png`（856 × 965 px、226645 bytes）。SHA256：`b7d08ab2d5a65159d5c59f7437027638e7b502176f0ef48ea5917f06cc7bef36`。

### galah-low-accretion-symbiotic-stars

- 原著：U. Munari, P. Valisa, N. Masetti, M. Fiorucci, M. Perko, B. Jamnik, G. Traven, A. Frigo, J. Bland-Hawthorn, S. Buder, A. R. Casey, G. M. De Silva, P. B. Das, K. C. Freeman, M. R. Hayden, J. Kos, G. F. Lewis, J. Lin, S. L. Martell, K. J. Schlesinger, S. Sharma, J. D. Simpson, D. Stello, D. B. Zucker, T. Zwitter（2026）、*The Galah survey and symbiotic stars. II. Discovery, validation, and intensive follow-up of 44 new systems accreting at the lowest detectable levels*。
- 使用版：[arXiv:2611.05200v1](https://arxiv.org/abs/2611.05200v1) ／ [HTML本文](https://arxiv.org/html/2611.05200v1)。
- 採用：原著 Figure 1。概要のview licenseとHTML冒頭はいずれも[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。
- 図・キャプション：https://arxiv.org/html/2611.05200v1#S3.F1
- 図の読み方・選定理由：GaSS 2-38の視線速度（上段）とASAS-SN測光（下段）。左は時刻順、右は分光軌道の周期470日で折り重ねた表示です。上段右の緑線は軌道モデル。Gaiaの平均速度と観測期間、Galahと追跡分光の測定も区別されています。44系のうち一つの例であり、全標本の代表軌道ではありません。
- 第三者素材：図・キャプション・関連節に別権利表示なし。各著者による観測解析・計算結果の作図。写真・転載図は含まれない。
- 加工：画像自体は無改変。表示縮小のみ。原著図番号、全著者、©、出典、ライセンス、加工内容を図注に表示。
- 取得元：https://arxiv.org/html/2611.05200v1/aa60724-26_fig01.png
  - 配置：`paper-watch/galah-low-accretion-symbiotic-stars/images/orbit-light-curve.png`（2025 × 1013 px、259813 bytes）。SHA256：`9798e44f450e1ee7b03fb89a45eb8695e435448895c9ac09418dcbca0de0d5ce`。

### substellar-common-envelope-survivors

- 原著：Nicolas F. Miranda, Alex Mauch-Soriano, Joaquin A. Barraza-Jorquera, Matthias R. Schreiber, Maria Paula Ronco, Felipe Lagos-Vilches（2026）、*Population synthesis of substellar companions surviving common-envelope evolution*。
- 使用版：[arXiv:2611.06549v1](https://arxiv.org/abs/2611.06549v1) ／ [HTML本文](https://arxiv.org/html/2611.06549v1)。
- 採用：原著 Figure 6。概要のview licenseとHTML冒頭はいずれも[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。
- 図・キャプション：https://arxiv.org/html/2611.06549v1#S3.F6
- 図の読み方・選定理由：共通外層進化後に残る伴星の計算上の質量と軌道周期。橙の三角は重力＋熱・効率1、青の丸と緑の四角は内部エネルギー全体を含めた効率0.3と1を表します。上の軌道長半径は代表質量による近似換算、赤破線は伴星がロッシュローブを満たす境界です。観測された天体の分布ではありません。
- 第三者素材：図・キャプション・関連節に別権利表示なし。各著者による観測解析・計算結果の作図。写真・転載図は含まれない。
- 加工：画像自体は無改変。表示縮小のみ。原著図番号、全著者、©、出典、ライセンス、加工内容を図注に表示。
- 取得元：https://arxiv.org/html/2611.06549v1/fig3_postCE_period_mass_survivors_hours.png
  - 配置：`paper-watch/substellar-common-envelope-survivors/images/survivor-period-mass.png`（2012 × 1860 px、147826 bytes）。SHA256：`8b366c3963fc5b6557fae2a3b1f81971183f132e182dcdc35989c79418fd1f4b`。

### verifiable-astrophysics-agent-pipeline

- 原著：Fang Zhou（2026）、*A semi-autonomous multi-agent pipeline for high-energy astrophysics research with enforced provenance and verifiable self-extension*。
- 使用版：[arXiv:2611.05251v1](https://arxiv.org/abs/2611.05251v1) ／ [HTML本文](https://arxiv.org/html/2611.05251v1)。
- 採用：原著 Figure 3。概要のview licenseとHTML冒頭はいずれも[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。
- 図・キャプション：https://arxiv.org/html/2611.05251v1#S4.F3
- 図の読み方・選定理由：6観測を5キロ秒ごとの区間に分けた、規格化ストークスパラメータq＝Q/Iとu＝U/Iの分布。点は時間区間、誤差棒は測定の不確かさ、色は観測開始からの経過時間です。各パネル上部は観測IDで、原点からの隔たりと時間変動は異なる情報です。03006001の偏光度は有意検出されていません。
- 第三者素材：図・キャプション・関連節に別権利表示なし。各著者による観測解析・計算結果の作図。写真・転載図は含まれない。
- 加工：画像自体は無改変。表示縮小のみ。原著図番号、全著者、©、出典、ライセンス、加工内容を図注に表示。
- 取得元：https://arxiv.org/html/2611.05251v1/figures/p2_stokes_plane_3x2.png
  - 配置：`paper-watch/verifiable-astrophysics-agent-pipeline/images/stokes-plane.png`（2242 × 1318 px、338270 bytes）。SHA256：`2cfee078ce527223bc30298575f2a842e091525cabeca6dfa6ff34aea6f2716a`。

## 2026年12月5日公開の8記事

### lmc-oxygen-rich-miras

[星の明るさの変化からたどる、赤色巨星の進化](./lmc-oxygen-rich-miras/)。[Do T. Hoai, Pham T. Nhung, Pierre Darriulat（2026）、arXiv:2611.40404v1](https://arxiv.org/abs/2611.40404v1)。

- **原著図4** — [原著 v1・PDF p.7](https://arxiv.org/pdf/2611.40404v1#page=7)。著者によるOGLE測光の解析・作図。データ出典はOGLE（Soszyński et al. 2009）。 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図を切り出し、可逆WebPに変換。 [掲載ファイル](lmc-oxygen-rich-miras/images/figure-4.webp)（1720 × 691 px、SHA-256 `d94e06e4b5d05d52603c5239ab1182cef1b9800fdddf2d614be6d2b729d02a7a`）。
- **原著図8** — [原著 v1・PDF p.10](https://arxiv.org/pdf/2611.40404v1#page=10)。著者がOGLEデータから集計・作図。 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図を切り出し、可逆WebPに変換。 [掲載ファイル](lmc-oxygen-rich-miras/images/figure-8.webp)（1720 × 678 px、SHA-256 `70cc5d47216f0b73f7b5a8dd5475c90b5efc70a79518db1242d0ed6e9ce66f8f`）。
- **原著図9** — [原著 v1・PDF p.11](https://arxiv.org/pdf/2611.40404v1#page=11)。著者がOGLEデータから集計・作図。 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図を切り出し、可逆WebPに変換。 [掲載ファイル](lmc-oxygen-rich-miras/images/figure-9.webp)（1720 × 581 px、SHA-256 `fb4c3d0696bf637b0af41ab24c6191d4b16c4750ed89c1f11da6c38cdbc30804`）。

### agb-weakened-inspirals

[巨大な星に包まれた伴星は、どこまで接近するのか](./agb-weakened-inspirals/)。[J. Nibbs, Orsola De Marco, Lionel Siess, Miguel Gonzalez-Bolivar, Ryosuke Hirai, Daniel J. Price（2026）、arXiv:2611.37022v1](https://arxiv.org/abs/2611.37022v1)。

- **原著図5** — [原著 v1・PDF p.7](https://arxiv.org/pdf/2611.37022v1#page=7)。著者のPHANTOM計算の作図。 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図を切り出し、可逆WebPに変換。 [掲載ファイル](agb-weakened-inspirals/images/figure-5.webp)（1901 × 1927 px、SHA-256 `b7fb4d7c89e44d4714a37a79021deca05ee4be3a710bb58c5865f9da10f91b86`）。
- **原著図4** — [原著 v1・PDF p.6](https://arxiv.org/pdf/2611.37022v1#page=6)。著者のPHANTOM計算の作図。原キャプションは150Mを列挙していないが画像の行ラベルと表1–2で照合。 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図を切り出し、可逆WebPに変換。 [掲載ファイル](agb-weakened-inspirals/images/figure-4.webp)（2319 × 2565 px、SHA-256 `eea71cb1f683b395dc7aa8d8b94581826745c14c00317483eade477d415e207d`）。

### e3-short-period-post-agb-binary

[34日で回る、球状星団の老いた連星](./e3-short-period-post-agb-binary/)。[Ricardo Salinas, Carolina Salgado, Nicolás Rodríguez-Segovia, Catalina Sáez-Carvajal, Venu Kalari, Márcio Catelan, Stefan Kimeswenger, Frédéric Marcadon, Piotr Wielgórski, Ana Escorza（2026）、arXiv:2611.37897v1](https://arxiv.org/abs/2611.37897v1)。

- **独自補助図** — [原著 v1・PDF p.5](https://arxiv.org/pdf/2611.37897v1#page=5)。付録表A.1のジェミニGMOS観測値16点だけを使用。観測日を初回からの経過日数へ換算し、観測順の散布図を新規作図。 数値から新規作図。 [掲載ファイル](e3-short-period-post-agb-binary/images/figure-original.webp)（1450 × 790 px、SHA-256 `ab994ee061b9f588fe2734639717b3d56461a0bb0f3ea2f4b088c647646b0be8`）。

原著v1の版表示は[arXivへの非独占配布許諾](https://arxiv.org/licenses/nonexclusive-distrib/1.0/license.html)。掲載画像は承認済みの独自補助図です。

### hd59509-post-agb-heating

[十年あまりで表面温度が上昇した星](./hd59509-post-agb-heating/)。[Sh. T. Nurmakhametova, N. L. Vaidman, A. S. Miroshnichenko, S. Danford, S. V. Zharikov, V. G. Klochkova, N. Manset, I. V. Reva, Ch. T. Omarov, A. V. Kusakin, N. L. Wasserberg, S. A. Khokhlov, A. T. Agishev, A. A. Khokhlov（2026）、arXiv:2612.05717v1](https://arxiv.org/abs/2612.05717v1)。

- **原著図7** — [原著 v1・PDF p.14](https://arxiv.org/pdf/2612.05717v1#page=14)。著者による温度推定とMiller Bertolami（2016）の進化計算の比較作図（図7、§4.9）。 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図を切り出し、可逆WebPに変換。 [掲載ファイル](hd59509-post-agb-heating/images/figure-7.webp)（1082 × 1130 px、SHA-256 `f31fd6c7fe65a4d3827c15a45c2e378fa0dd8957a39a5691f5fc75091e497c69`）。
- **原著図5** — [原著 v1・PDF p.13](https://arxiv.org/pdf/2612.05717v1#page=13)。著者による各観測系列の集計・作図。Hipparcos、TShAO、ASAS-3、APASS、KWS、ASAS-SN、WISE/NEOWISEの出典は原著§2・図5を参照。 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図を切り出し、可逆WebPに変換。 [掲載ファイル](hd59509-post-agb-heating/images/figure-5.webp)（2235 × 1187 px、SHA-256 `b958d52c33ded7fb07838aa2bac3d36904c9414f9f8b81436cdf95ae4c0b4e7c`）。

### gaia-dr4-long-period-variables

[444万の変光星候補から探る赤色巨星の動き](./gaia-dr4-long-period-variables/)。[N. Mowlavi, M. Trabucchi, T. Lebzelter, M. Audard, C. Chaudet, N. Chornay, B. Holl, G. Jevardat de Fombelle, K. Nienartowicz, L. Rimoldini, P. García-Lario, P. Gavras, D. W. Evans, M. Riello, L. Eyer（2026）、arXiv:2612.06074v1](https://arxiv.org/abs/2612.06074v1)。

- **原著図7** — [原著 v1・PDF p.9](https://arxiv.org/pdf/2612.06074v1#page=9)。著者がGaia DR4（ESA/Gaia/DPAC）とOGLE-III・IVデータから作図。 PDF表紙に©ESO 2026。 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図を切り出し、可逆WebPに変換。 [掲載ファイル](gaia-dr4-long-period-variables/images/figure-7.webp)（1131 × 1003 px、SHA-256 `124723b582c2baebbaba21b89be0593e7f005ad7b426c43978578f0e175f452f`）。
- **原著図F.9** — [原著 v1・PDF p.23](https://arxiv.org/pdf/2612.06074v1#page=23)。著者によるDR4データの作図。DR3論文から選んだのは天体で、図自体はDR4データとモデル。データ提供ESA/Gaia/DPAC。 PDF表紙に©ESO 2026。 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図を切り出し、可逆WebPに変換。 [掲載ファイル](gaia-dr4-long-period-variables/images/figure-f9.webp)（2345 × 2287 px、SHA-256 `4a276a9eeef348f70a590318440c9f2d93cb1f316e5bc15bff99766e8b17be19`）。

### irc10420-yellow-hypergiant-wind

[黄色極超巨星の風はどのように変化しているのか](./irc10420-yellow-hypergiant-wind/)。[A. S. Miroshnichenko, V. G. Klochkova, G. S. Zhuklevich, V. E. Panchuk（2026）、arXiv:2612.06065v1](https://arxiv.org/abs/2612.06065v1)。

- **原著図2** — [原著 v1・PDF p.6](https://arxiv.org/pdf/2612.06065v1#page=6)。著者らのBTA/NES観測と過去の同チーム観測の比較作図。 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図を切り出し、可逆WebPに変換。 [掲載ファイル](irc10420-yellow-hypergiant-wind/images/figure-2.webp)（2137 × 1263 px、SHA-256 `3602a3901f044b13a13d376bb66aaf719086347f7bf1a673d81871d6d5762f12`）。
- **原著図3** — [原著 v1・PDF p.8](https://arxiv.org/pdf/2612.06065v1#page=8)。著者のBTA/NES観測作図。日付キーは原キャプションから日本語化。 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図を切り出し、可逆WebPに変換。 [掲載ファイル](irc10420-yellow-hypergiant-wind/images/figure-3.webp)（1979 × 787 px、SHA-256 `8247aeb9756237146876563a14621b0690b5bf46c9c8650f37ef20dae2f164b3`）。
- **原著図4** — [原著 v1・PDF p.8](https://arxiv.org/pdf/2612.06065v1#page=8)。著者のBTA/NES観測作図。日付キーは図3と共通。 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図を切り出し、可逆WebPに変換。 [掲載ファイル](irc10420-yellow-hypergiant-wind/images/figure-4.webp)（1992 × 839 px、SHA-256 `690fe9d2d5a22a8fd7ef90a145a85684a6f62af6d87db913292e1e9ad87435c3`）。

### carbon-stars-fluorine

[炭素星に含まれるフッ素から、星の過去を探る](./carbon-stars-fluorine/)。[K. E. Brady, C. A. Pilachowski, Z. G. Maas（2026）、arXiv:2612.05003v1](https://arxiv.org/abs/2612.05003v1)。

- **原著図2** — [原著 v1・PDF p.6](https://arxiv.org/pdf/2612.05003v1#page=6)。著者のIRTF/iSHELLスペクトルと合成計算による作図。 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図を切り出し、可逆WebPに変換。 [掲載ファイル](carbon-stars-fluorine/images/figure-2.webp)（1095 × 831 px、SHA-256 `12ccf7d7cef3f35aaf2c364d9d6154a99cb182e7324d1c6bac58b2c01372b824`）。
- **原著図3** — [原著 v1・PDF p.6](https://arxiv.org/pdf/2612.05003v1#page=6)。著者による作図。先行測定値はAbia et al.（2015, 2019）、予測値はFRUITY（原著図3・§IV）。既刊図の転載表示は見当たらない。 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図を切り出し、可逆WebPに変換。 [掲載ファイル](carbon-stars-fluorine/images/figure-3.webp)（1095 × 857 px、SHA-256 `627b82f22346edc6d4111a7b6144690eb271a496844c4a13370b132281c8d417`）。

### red-giants-xray-rotation

[赤色巨星はなぜX線を放射するのか](./red-giants-xray-rotation/)。[Cheyanne Shariat, Kareem El-Badry, Jim Fuller, Facundo Pérez Paolino, Antonio C. Rodriguez, Domani Sharkey（2026）、arXiv:2612.00141v1](https://arxiv.org/abs/2612.00141v1)。

- **独自補助図** — [原著 v1・PDF p.11](https://arxiv.org/pdf/2612.00141v1#page=11)。表1（PDF p.11）の件数から新規作図。分類保留の2天体は図の3群の集計から除外しており、論文全体の検出は191件。 数値から新規作図。 [掲載ファイル](red-giants-xray-rotation/images/figure-original.webp)（1450 × 790 px、SHA-256 `24469375b88c58673606dd7065d85dd69f6fb4d63fd3122ecb7fc43dced5101a`）。 分類保留の2天体（うち1天体がX線で検出）を除いたため、3群の合計は4,105天体、190検出です。

原著v1の版表示は[arXivへの非独占配布許諾](https://arxiv.org/licenses/nonexclusive-distrib/1.0/license.html)。掲載画像は承認済みの独自補助図です。

### pulsar-oh-pencil-beam

[パルサーの電波で調べる星間OH分子の吸収線](./pulsar-oh-pencil-beam/)。Mengting Liu, Di Li, J. R. Dawson, Joel M. Weisberg, Michael P. Busch, Daniel R. Rybarczyk, George Hobbs, Donghui Quan, Chao-Wei Tsai, Thomas Bisbas (2026), *First High-Sensitivity OH Measurements toward a Pulsar (PSR J1644−4559)*. The Astrophysical Journal 1013, 77（2026年12月4日刊行）。[arXiv:2612.12456v1](https://arxiv.org/abs/2612.12456v1) · [DOI](https://doi.org/10.3847/1538-4357/aeb941)。

- **原著図3** — [使用版 PDF p.7](https://arxiv.org/pdf/2612.12456v1#page=7)。著者らのパークスOH観測、ガウス成分分解、励起温度モデルの作図。図3キャプションに第三者図版の権利表示はない。図1・2のMopra COスペクトルは採用図に含まれない。出版社版もCC BY 4.0を明記。 [版のライセンス表示](https://arxiv.org/abs/2612.12456v1) · [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)。本文と一覧に掲載。図領域を切り出してPNG化し、パネル・軸・凡例は保持。 [掲載ファイル](pulsar-oh-pencil-beam/images/figure-3.png)（2337 × 1356 px、SHA-256: 3befacfbfed947a08e17fab60c16156e7edc2843680d57a0aa1617aec45ec5c8）。確認日 2026-12-12。

### hd56159-long-secondary-period

[赤色巨星HD 56159の302日の変光周期と伴星の軌道](./hd56159-long-secondary-period/)。Piotr A. Kołaczek-Szymański, Patryk Iwanek, Dorota M. Skowron, Igor Soszyński, Grzegorz Pojmański, Łukasz Wyrzykowski (2026), *The Long Secondary Period in HD 56159 Cannot Be Caused by an Orbiting Companion*. The Astrophysical Journalに投稿中（arXiv v1の記載）。[arXiv:2612.15654v1](https://arxiv.org/abs/2612.15654v1)。

- **原著図6** — [使用版 PDF p.9](https://arxiv.org/pdf/2612.15654v1#page=9)。著者らがGaia DR4の軌道解と三体系の安定性判定を使って作図した結果。図6のキャプション、§4と謝辞に転載図・第三者素材の表示はない。 [版のライセンス表示](https://arxiv.org/abs/2612.15654v1) · [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)。本文と一覧に掲載。図領域を切り出してPNG化し、パネル・軸・凡例は保持。 [掲載ファイル](hd56159-long-secondary-period/images/figure-6.png)（1047 × 837 px、SHA-256: 3e857a1e53a9621331dea888410fac5b117c6a71a1f293816cb27b94ecf43b01）。確認日 2026-12-12。

### psr-b1259-gaia-vlbi-masses

[光と電波で測るパルサー連星の二つの質量](./psr-b1259-gaia-vlbi-masses/)。Yingjie Li, Xianjin Shen, Zehao Lin, Dejian Liu, Kangteng Chang, Jingjing Li, Yao Huang, Xiuhui Chen, Ye Xu (2026), *Geometric Determination of Both Component Masses and Orbital Elements in PSR B1259-63/LS 2883*. arXivプレプリント（出版社版の掲載状況未確認）。[arXiv:2612.15999v1](https://arxiv.org/abs/2612.15999v1)。

- **原著図1** — [使用版 PDF p.4](https://arxiv.org/pdf/2612.15999v1#page=4)。図1はGaia DR4とMiller-Jonesら（2018）の電波位置測定値を著者らが同時解析して新規作図したもの。図1キャプションと§2にデータの出典があり、第三者が制作した図の転載や個別の権利条件の表示は見当たらない。 [版のライセンス表示](https://arxiv.org/abs/2612.15999v1) · [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)。本文と一覧に掲載。図領域を切り出してPNG化し、パネル・軸・凡例は保持。 [掲載ファイル](psr-b1259-gaia-vlbi-masses/images/figure-1.png)（1893 × 1392 px、SHA-256: b44aedc72ebae5c4981ab4c5079c6ba7ab43647231095b9c5fdf556856353992）。確認日 2026-12-12。

### pulsation-phase-warping

[脈動する星の非対称な変光曲線を少ないパラメータで表す](./pulsation-phase-warping/)。Bogumił Pilecki, Jorge Federico González (2026), *Phase Warping: An Efficient Method for Fitting Pulsation Light and Radial Velocity Curves. Application to Classical Cepheids*. The Astrophysical Journal Lettersに投稿中（arXiv v1の記載）。[arXiv:2612.12077v1](https://arxiv.org/abs/2612.12077v1)。

- **原著図2** — [使用版 PDF p.4](https://arxiv.org/pdf/2612.12077v1#page=4)。著者がセファイドの視線速度を複数の近似法で比較して作図。図2キャプション、§3.1、データ公開節に転載図や個別の権利条件の表示は見当たらない。 [版のライセンス表示](https://arxiv.org/abs/2612.12077v1) · [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)。本文と一覧に掲載。図領域を切り出してPNG化し、パネル・軸・凡例は保持。 [掲載ファイル](pulsation-phase-warping/images/figure-2.png)（2052 × 990 px、SHA-256: 4d96a62ed3cbec08dd07cda50e07ff0dabe80f7d49b88315f02a797a1ec637cc）。確認日 2026-12-12。

### ngc1365-dense-gas-chemistry

[銀河NGC 1365の高密度分子ガスと星形成](./ngc1365-dense-gas-chemistry/)。Blake Ledger, Vreda Kensy, Sara L. Ellison, Christine D. Wilson, Sophia Stuber, Mallory Thorp, Toshiki Saito, Ashley Bemis, Osvald Klimi (2026), *ALMA reveals 200 pc-scale variations in the dense gas fraction and dense gas star formation efficiency in NGC 1365*. The Open Journal of Astrophysicsに投稿中（arXiv v1の記載）。[arXiv:2612.08307v1](https://arxiv.org/abs/2612.08307v1)。

- **原著図4** — [使用版 PDF p.6](https://arxiv.org/pdf/2612.08307v1#page=6)。図4は著者らのALMA観測の物理量換算とマップ・散布図。図1のJWST合成画像は採用図に含まれない。図4キャプションと§3.1に他者の図版の転載・個別の権利表示は見当たらない。 [版のライセンス表示](https://arxiv.org/abs/2612.08307v1) · [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)。本文と一覧に掲載。図領域を切り出してPNG化し、パネル・軸・凡例は保持。 [掲載ファイル](ngc1365-dense-gas-chemistry/images/figure-4.png)（2025 × 1182 px、SHA-256: 9f8da1d9f1706e8618fb20b22f95cd40140bce7cc46608f3f72d75fe32fc260e）。確認日 2026-12-12。

### disk-reconnection-chemistry

[磁場が加速する粒子は、原始惑星系円盤の化学を変えるか](./disk-reconnection-chemistry/)。Valentin Brunn, Christian Rab, Daniele Galli, Marco Padovani, Alexandre Marcowith (2026), *Energetic particles accelerated via turbulent magnetic reconnection in protoplanetary discs -- II. Feedback on chemistry and observables*. Astronomy & Astrophysicsの関連DOIの記載あり（確認した本文はarXiv v1）。[arXiv v1](https://arxiv.org/abs/2612.13288v1) · [DOI](https://doi.org/10.1051/0004-6361/202661410)。

- **原著図3** — [使用版 PDF p.7](https://arxiv.org/pdf/2612.13288v1#page=7)。図3は著者らのProDiMo基準モデルの合成スペクトルとその差分。図に第三者の画像・図版の転載表示は見当たらない。arXiv v1のCC BY 4.0表示を使用版の根拠とし、出版社版は取得・利用せず。PDFのESO著作権表示を維持してクレジットに記載。 [版のライセンス表示](https://arxiv.org/abs/2612.13288v1) · [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)。本文と一覧に掲載。図領域を切り出してPNG化し、パネル・軸・凡例は保持。 [掲載ファイル](disk-reconnection-chemistry/images/figure-3.png)（1920 × 738 px、SHA-256: 1184bd76517e3af2c9b19f04dc3fd5d5ebc62e5a306e870ba3debf1012337df4）。確認日 2026-12-12。 · © ESO 2026

### milky-way-molecular-disk-flaring

[銀河系の外側で厚くなる分子雲の円盤](./milky-way-molecular-disk-flaring/)。Yan Sun, Xin Liu, Xin Zhou, Yang Su, Shaobo Zhang, Ji Yang, Xuepeng Chen, Qing-Zeng Yan, Shiyu Zhang, Xiangyu Ou, Ruiqi Dong, Yuan Li (2026), *The Flaring Molecular Cloud Disk of the Milky Way and Its Cloud-Motion Support: Insights from the MWISP Survey*. The Astrophysical Journal Letters 1013, L29（2026年12月11日オンライン刊行）。[出版社版](https://iopscience.iop.org/article/10.3847/2041-8213/aec43b)。

- **原著図2** — [使用版 PDF p.4](https://iopscience.iop.org/article/10.3847/2041-8213/aec43b/pdf#page=4)。出版社版の論文冒頭と公式HTMLに著者による原著内容へのCC BY 4.0表示。図2は著者のMWISP分子雲カタログ解析。中性水素の比較線は既刊文献の参照プロファイルを著者が同じ軸上に作図しており図の転載表示は見当たらない。arXiv v1は非独占配布許諾のため素材に用いない。 [版のライセンス表示](https://iopscience.iop.org/article/10.3847/2041-8213/aec43b) · [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)。本文と一覧に掲載。図領域を切り出してPNG化し、パネル・軸・凡例は保持。 [掲載ファイル](milky-way-molecular-disk-flaring/images/figure-2.png)（1755 × 1452 px、SHA-256: 4b30b9330408e5ad70b63b4ca88cc918f7d9b92e54bd7378c29b684e642a1ff4）。確認日 2026-12-12。 · © 2026 The Author(s)

### swag-water-masers

[銀河系の中心で、メーザーから恒星の風を探る](./swag-water-masers/)。Dylan Ward, Jürgen Ott, David S. Meier, Adam Ginsburg, Tierra M. Candelaria, Dana K. Baylis-Aguirre, Nazar Budaiev, Philip G. Edwards, Christian Henkel, James M. Jackson, Sergio Martín, Elisabeth A. C. Mills, Mark R. Morris, Fabian Walter (2026), *Searching for Water Masers in the Central Molecular Zone with SWAG*。[arXiv:2612.27470v1](https://arxiv.org/abs/2612.27470v1)。

- **原著図15** — Ward et al.（2026）、原著図15。© 著者。 原著図・キャプション · CC BY 4.0。PDFから図領域を抽出、可逆WebP変換（色・科学的内容変更なし）。 [使用版](https://arxiv.org/abs/2612.27470v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [掲載ファイル](swag-water-masers/images/figure-01.webp)（738 × 582 px、SHA-256: 1984ab32c0fefc6d29fbdfaa249e65eb54476af28f12dabccf07bda5f97fa6e9）。確認日 2026-12-19。
- **原著図16** — Ward et al.（2026）、原著図16。© 著者。 原著図・キャプション · CC BY 4.0。PDFから図領域を抽出、可逆WebP変換（色・科学的内容変更なし）。 [使用版](https://arxiv.org/abs/2612.27470v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [掲載ファイル](swag-water-masers/images/figure-02.webp)（1551 × 1200 px、SHA-256: 98328532f171553abb3b0cbfa7a1f092113b4814265a32298f58ea653287d9e2）。確認日 2026-12-19。
- **原著図20** — Ward et al.（2026）、原著図20。© 著者。 原著図・キャプション · CC BY 4.0。PDFから図領域を抽出、可逆WebP変換（色・科学的内容変更なし）。 [使用版](https://arxiv.org/abs/2612.27470v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [掲載ファイル](swag-water-masers/images/figure-03.webp)（1545 × 1242 px、SHA-256: d8eb95fbf6a1ba4a8d75e788363fe64fecb0058233ba8ddb612d0b3ce3af5bfc）。確認日 2026-12-19。

### galactic-carbon-miras

[銀河系の外側ほど高くなる、炭素に富むミラ型変光星の割合](./galactic-carbon-miras/)。Noriyuki Matsunaga, Arief Ahmad (2026), *The carbon-rich fraction of Mira variables across the Galactic disk: a stellar-population perspective*。[arXiv:2612.19972v1](https://arxiv.org/abs/2612.19972v1)。

- **原著図4** — Matsunaga & Ahmad（2026）、原著図4。© 著者。 原著図・キャプション · CC BY 4.0。版別HTMLの原画像を取得、可逆WebP変換（色・科学的内容変更なし）。 [使用版](https://arxiv.org/abs/2612.19972v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [掲載ファイル](galactic-carbon-miras/images/figure-01.webp)（1406 × 1596 px、SHA-256: 209b9ece67c511d70df4cb3dbf489c9ae8e45a7a7e36a52b450afab54d9542cd）。確認日 2026-12-19。
- **原著図5** — Matsunaga & Ahmad（2026）、原著図5。© 著者。 原著図・キャプション · CC BY 4.0。版別HTMLの原画像を取得、可逆WebP変換（色・科学的内容変更なし）。 [使用版](https://arxiv.org/abs/2612.19972v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [掲載ファイル](galactic-carbon-miras/images/figure-02.webp)（1760 × 1210 px、SHA-256: 2e3af150b918e830f8fac587391d5cd44919413de8876e035a3fe544b2a5591e）。確認日 2026-12-19。
- **原著図8** — Matsunaga & Ahmad（2026）、原著図8。© 著者。 原著図・キャプション · CC BY 4.0。PDFから図領域を抽出、可逆WebP変換（色・科学的内容変更なし）。 [使用版](https://arxiv.org/abs/2612.19972v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [掲載ファイル](galactic-carbon-miras/images/figure-03.webp)（1524 × 1011 px、SHA-256: d90db9642f2a86df0f7d3d5ad0d600e3f1816aea46afe140c38b59f8a407dddb）。確認日 2026-12-19。

### gaia-secular-parallax

[太陽系の運動によって、遠方の銀河はどのように動いて見えるか](./gaia-secular-parallax/)。Tianqing Zhang, Risa H. Wechsler (2026), *Secular Parallax beyond the Local Group from Resolved Stars in Gaia DR4*。[arXiv:2612.29414v1](https://arxiv.org/abs/2612.29414v1)。

- **原著図4** — Zhang & Wechsler（2026）、原著図4。© 著者。 原著図・キャプション · CC BY 4.0。PDFから図領域を抽出、可逆WebP変換（色・科学的内容変更なし）。 [使用版](https://arxiv.org/abs/2612.29414v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [掲載ファイル](gaia-secular-parallax/images/figure-01.webp)（1545 × 642 px、SHA-256: a7c423e5b1a2db0a76fe598a368ef7c3c617a82cfe6e8ef505c89c7f82a7b24f）。確認日 2026-12-19。

### stellar-collision-mass-loss

[恒星の衝突で、より小さな星が大きな星の物質を吹き飛ばす](./stellar-collision-mass-loss/)。Julian Leon Saling, Michela Mapelli, M. Paola Vaccaro, Irene Paulus (2026), *Enhanced Mass Loss in Off-Axis Stellar Collisions Involving Terminal-Age Main-Sequence Stars*。[arXiv:2612.24725v1](https://arxiv.org/abs/2612.24725v1)。

- **原著図1** — Saling et al.（2026）、原著図1。© 著者。 原著図・キャプション · CC BY 4.0。PDFから図領域を抽出、可逆WebP変換（色・科学的内容変更なし）。 [使用版](https://arxiv.org/abs/2612.24725v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [掲載ファイル](stellar-collision-mass-loss/images/figure-01.webp)（1545 × 558 px、SHA-256: af0bbe0dade6a215a7286882ef691250813f9104dccdd9948113302ebf516b3b）。確認日 2026-12-19。
- **原著図2** — Saling et al.（2026）、原著図2。© 著者。 原著図・キャプション · CC BY 4.0。PDFから図領域を抽出、可逆WebP変換（色・科学的内容変更なし）。 [使用版](https://arxiv.org/abs/2612.24725v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [掲載ファイル](stellar-collision-mass-loss/images/figure-02.webp)（1545 × 1038 px、SHA-256: 80186ba432cea716a778e3a481f80b14cc9ce2bec794a7537f07f63a311a50ad）。確認日 2026-12-19。

### alma-band1-pebbles

[ALMAの新しい波長帯で探る、惑星になる前の小さな粒](./alma-band1-pebbles/)。James M. Miley, Elizabeth Artur de la Villarmois, Miguel Cárcamo, Sebastian Pérez, Anibal Sierra, John Ilee, Miguel Vioque (2026), *Probing pebbles with the first ALMA Band 1 image of the HD 163296 protoplanetary disc*。[arXiv:2612.21925v1](https://arxiv.org/abs/2612.21925v1)。

- **原著図1（上段）** — Miley et al.（2026）、原著図1（上段）。© 著者。 原著図・キャプション · CC BY 4.0。版別HTMLの上段パネルのみ取得（他パネルを省略）、可逆WebP変換（色・科学的内容変更なし）。 [使用版](https://arxiv.org/abs/2612.21925v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [掲載ファイル](alma-band1-pebbles/images/figure-01.webp)（800 × 700 px、SHA-256: 1412641a179db4926861491cb8a92ee7c197f506e94c0f1ec2ce8d2f8af4730e）。確認日 2026-12-19。
- **原著図4** — Miley et al.（2026）、原著図4。© 著者。 原著図・キャプション · CC BY 4.0。PDFから図領域を抽出、可逆WebP変換（色・科学的内容変更なし）。 [使用版](https://arxiv.org/abs/2612.21925v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [掲載ファイル](alma-band1-pebbles/images/figure-02.webp)（1036 × 776 px、SHA-256: 9b04ae1dca1b1f74665a3f60c13eaf8ab259741966b1e87fa660cc29cbaef2aa）。確認日 2026-12-19。
- **原著図13** — Miley et al.（2026）、原著図13。© 著者。 原著図・キャプション · CC BY 4.0。PDFから図領域を抽出、可逆WebP変換（色・科学的内容変更なし）。 [使用版](https://arxiv.org/abs/2612.21925v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [掲載ファイル](alma-band1-pebbles/images/figure-03.webp)（777 × 1062 px、SHA-256: b05f41281e574734d68e4bdf36207fc090131df67ae23595a11d94d1f125177b）。確認日 2026-12-19。
- 使用版PDFのESO著作権表示を確認。使用版の明示ライセンス CC BY 4.0 に基づく。

### abell-2597-molecular-heating

[巨大ブラックホールは、星の材料を温めている](./abell-2597-molecular-heating/)。Osase Omoruyi, Grant R. Tremblay, Michael Reefe, Francoise Combes, Megan Donahue, Jade A. Gray, Stefi A. Baum, Elizabeth L. Blanton, Esra Bulbul, Tracy E. Clarke, Thomas Connor, Timothy A. Davis, Alastair C. Edge, Louise O. V. Edwards, Andrew C. Fabian, Christine Forman, William R. Forman, Massimo Gaspari, Salmoli Ghosh, Pierre Guillard, Julie Hlavacek-Larrondo, Ralph P. Kraft, Yuan Li, Michael A. McDonald, Brian R. McNamara, Christopher P O&#x27;Dea, Patrick Ogle, J. B. Raymond Oonk, Fabio Pacucci, Scott W. Randall, H. R. Russell, Philippe Salomé, Aurora Simionescu, Yuanyuan Su, Ming Sun, Prathamesh Tamhane, Belinda Wilkes, Keduse Worku (2026), *Stirring the Heart of the Fountain: JWST&#x27;s View of Black Hole-Driven Jets, Shocks, and Star Formation in Abell 2597*。[arXiv:2612.29438v1](https://arxiv.org/abs/2612.29438v1)。

- **原著図5** — Omoruyi et al.（2026）、原著図5。© 著者。 原著図・キャプション · CC BY 4.0。PDFから図領域を抽出、可逆WebP変換（色・科学的内容変更なし）。 [使用版](https://arxiv.org/abs/2612.29438v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [掲載ファイル](abell-2597-molecular-heating/images/figure-01.webp)（1530 × 1365 px、SHA-256: e97de44b2cc0e0009aa9dcbb92b7387167abdfb3ab89d704127456745448cfa2）。確認日 2026-12-19。
- **原著図7** — Omoruyi et al.（2026）、原著図7。© 著者。 原著図・キャプション · CC BY 4.0。PDFから図領域を抽出、可逆WebP変換（色・科学的内容変更なし）。 [使用版](https://arxiv.org/abs/2612.29438v1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [掲載ファイル](abell-2597-molecular-heating/images/figure-02.webp)（1530 × 1311 px、SHA-256: 16194ea6dcee493217db76616eaf79060501b30cb106abc897b99bbf0b77e8c7）。確認日 2026-12-19。


## 研究ウォッチ　2026年12月25日

### agb-pulsation-binary-winds

[脈動する赤色巨星の風に、二本のらせんが生まれるまで](./agb-pulsation-binary-winds/)。Owen Vermeulen, Lionel Siess, Florian Driessen, Camille Landri, Mats Esseldeurs, Davide Dionese, Leen Decin (2026). 3D simulations of AGB stellar winds - III. Pulsation driven outflows. プレプリント。[arXiv:2612.29755v1](https://arxiv.org/abs/2612.29755v1) · [PDF](https://arxiv.org/pdf/2612.29755v1)

Vermeulen et al. (2026), 2612.29755v1 原著図4。© ESO 2026。Phantom連星モデル。 [原著図](https://arxiv.org/pdf/2612.29755v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig4.webp](./agb-pulsation-binary-winds/images/fig4.webp)　2096 × 1316 px　SHA-256 4c96f7c2d85d5e1c1610bf71ff178923fafb5518946971741478646b5e2fbdf6。確認日 2026-12-25。

### alf-s-type-agb

[はくちょう座χ星でフッ化アルミニウムの電波を捉える](./alf-s-type-agb/)。Prasanta Gorai, Maryam Saberi (2026). A search for aluminum monofluoride towards asymptotic giant branch stars. Astronomy & Astrophysics 掲載決定。[arXiv:2612.38899v1](https://arxiv.org/abs/2612.38899v1) · [PDF](https://arxiv.org/pdf/2612.38899v1)

Gorai & Saberi (2026), 2612.38899v1 原著図2。© ESO 2026。ACA観測と放射輸送モデル。 [原著図](https://arxiv.org/pdf/2612.38899v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig2.webp](./alf-s-type-agb/images/fig2.webp)　2112 × 500 px　SHA-256 68ddbcbd02018e17bb521bbc6bf37fe9540953b7e1490605b350c17414518d6d。確認日 2026-12-25。

### sn2026sqf-progenitor

[爆発前の赤外線が映す超新星SN 2026sqfの前駆天体候補](./sn2026sqf-progenitor/)。Aswin Suresh, Charles D. Kilpatrick, Wynn V. Jacobson-Galán, Hila Glanz, Alexa C. Gordon, Anan Lu, Woorak Choi, Timothy A. Davis, Kishalay De, Maria R. Drout, Daichi Hiramatsu, Viraj Karambelkar, Lindsey A. Kwok, Allison W. S. Man, Adam A. Miller, Nabeel Rehemtulla, Armin Rest, Sam Rose, Kirsty Taggart, Samaporn Tinyanont, Selçuk Topal, Daichi Tsuna (2026). A Luminous Common-Envelope Progenitor Candidate for the Type Ia-CSM SN 2026sqf. プレプリント。[arXiv:2612.35463v1](https://arxiv.org/abs/2612.35463v1) · [PDF](https://arxiv.org/pdf/2612.35463v1)

Suresh et al. (2026), 2612.35463v1 原著図6。JWST測光とDUSTY。 [原著図](https://arxiv.org/pdf/2612.35463v1#page=10) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig6.webp](./sn2026sqf-progenitor/images/fig6.webp)　2084 × 936 px　SHA-256 5b2b952f83c75becf3a36ef0ecc21bdf8c64e140d1ad9558815d9ea6ab0817e9。確認日 2026-12-25。

### ngc2440-jwst-multipolar

[NGC 2440に重なる三組の噴出構造](./ngc2440-jwst-multipolar/)。Joel H. Kastner, Paula Moraga Baez, Rodolfo Montez Jr., Anika Kumar, Ryan W. Butler, Bruce Balick, Mikako Matsuura, Jeyhan Kartaltepe (2026). The anatomy of the multipolar planetary nebula NGC 2440: a JWST/NIRCam imaging study. The Astrophysical Journal 掲載決定。[arXiv:2612.31214v1](https://arxiv.org/abs/2612.31214v1) · [PDF](https://arxiv.org/pdf/2612.31214v1)

Kastner et al. (2026), 2612.31214v1 原著図10。JWST/NIRCam再処理と著者注釈。 [原著図](https://arxiv.org/pdf/2612.31214v1#page=17) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig10.webp](./ngc2440-jwst-multipolar/images/fig10.webp)　2000 × 1864 px　SHA-256 017fdc3f2725220e9871170dc476aabc63ed0dffb435120fb9bf2bd6ce992f47。確認日 2026-12-25。

### high-redshift-380ghz-water-masers

[遠方銀河の水分子は電波を増幅しているか](./high-redshift-380ghz-water-masers/)。C. Y. Kuo, C. Yang, Y. Hung, R. Canameras, L. Zhang, C. Henkel, S. Martin, E. Gonzalez-Alfonso, P. Cox, M. D. Gorski, S. Aalto, A. Beelen, J. A. Braatz, E. M. L. Humphreys, R. J. Ivison, H. Messias, R. Neri, A. Omont, D. W. Pesce, C. M. V. Impellizzeri, R. Raphael Gavazzi (2026). The First ALMA Survey of the 380 GHz H2O Line in High-redshift Strongly Lensed HyLIRGs: Evidence for Maser Emission. プレプリント。[arXiv:2612.36243v1](https://arxiv.org/abs/2612.36243v1) · [PDF](https://arxiv.org/pdf/2612.36243v1)

Kuo et al. (2026), 2612.36243v1 原著図2。ALMA分子線スペクトル。 [原著図](https://arxiv.org/pdf/2612.36243v1#page=10) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig2.webp](./high-redshift-380ghz-water-masers/images/fig2.webp)　2104 × 1940 px　SHA-256 4bc7adfc28a493cd5d693777ca475115e7bd98518e088ced00ace01cb3d81d93。確認日 2026-12-25。

### microquasar-molecular-outflow

[ブラックホールから噴き出すジェットは分子雲をどう動かすか](./microquasar-molecular-outflow/)。Shunya Takekawa, Tomoharu Oka (2026). A Jet-driven Bipolar Molecular Outflow from the Microquasar 1E 1740.7-2942. The Astrophysical Journal Letters 掲載決定。[arXiv:2612.36224v1](https://arxiv.org/abs/2612.36224v1) · [PDF](https://arxiv.org/pdf/2612.36224v1)

Takekawa & Oka (2026), 2612.36224v1 原著図3。ALMA・野辺山の合成とMeerKAT等高線。 [原著図](https://arxiv.org/pdf/2612.36224v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig3.webp](./microquasar-molecular-outflow/images/fig3.webp)　1748 × 1820 px　SHA-256 6d493d2a53b6c8e12a6090ea10d8867ddfeaa0705cf491be88794f5c6fc5c5cc。確認日 2026-12-25。

### rsg-pulsation-metallicity

[赤色超巨星の脈動を抑える、重い外層](./rsg-pulsation-metallicity/)。Shota Wajima, Keiichi Maeda (2026). Pulsational Stability of Red Supergiants: Metallicity Dependence, New Stability Thresholds, and Implications for Supernova Progenitors. The Astrophysical Journal 投稿中。[arXiv:2612.38155v1](https://arxiv.org/abs/2612.38155v1) · [PDF](https://arxiv.org/pdf/2612.38155v1)

Wajima & Maeda (2026), 2612.38155v1 原著図2。MESA数値実験。 [原著図](https://arxiv.org/pdf/2612.38155v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig2.webp](./rsg-pulsation-metallicity/images/fig2.webp)　2068 × 836 px　SHA-256 4e2d6958f49db2e127a5c765854c9c0552fca8a61ddd4e528042c2997f4f23db。確認日 2026-12-25。

### deuterated-cyano-pahs

[重水素を含む芳香族分子は、どの波長で光るのか](./deuterated-cyano-pahs/)。C. Boersma, L. J. Allamandola, V. J. Esposito, J. D. Bregman, R. C. Fortenberry, A. Maragkoudakis, P. Temi, T. J. Lee, E. Peeters (2026). JWST: Deuterated PAHs, PAH-nitriles, and PAH Overtone and Combination Bands II: Deuterated- and Cyano-PAHs Along the Low-mass Stellar Life Cycle. The Astrophysical Journal。[arXiv:2612.29666v1](https://arxiv.org/abs/2612.29666v1) · [PDF](https://arxiv.org/pdf/2612.29666v1) · [10.3847/1538-4357/aecb3c](https://doi.org/10.3847/1538-4357/aecb3c)

Boersma et al. (2026), 2612.29666v1 原著図7。JWST分光と分子計算。 [原著図](https://arxiv.org/pdf/2612.29666v1#page=13) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig7.webp](./deuterated-cyano-pahs/images/fig7.webp)　2088 × 1100 px　SHA-256 19c30431be95004e4448b9a1af02fa59c7737bc4ed7ac59c572ada32bde5875e。確認日 2026-12-25。

### crab-ohplus-excitation

[かに星雲の分子イオンが放つ赤外線から、電離の頻度を探る](./crab-ohplus-excitation/)。David A. Neufeld, Arshia M. Jacob (2026). First mid-infrared detection of OH⁺ rotational emission: JWST/MIRI observations of highly excited OH⁺ and OH in the Crab Nebula. Astronomy & Astrophysics Letters 掲載決定。[arXiv:2612.35596v1](https://arxiv.org/abs/2612.35596v1) · [PDF](https://arxiv.org/pdf/2612.35596v1)

Neufeld & Jacob (2026), 2612.35596v1 原著図1。© ESO 2026。JWST/MIRIアーカイブの再解析。 [原著図](https://arxiv.org/pdf/2612.35596v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig1.webp](./crab-ohplus-excitation/images/fig1.webp)　1416 × 1316 px　SHA-256 4fd4cc3065526d6bcdc438b2996d426cb489df545f3b13a6f9bdcd45f4ddaa9f。確認日 2026-12-25。

### acetylene-isotopologue-spectroscopy

[見落としていたアセチレンの光が、分子の量を変えて見せる](./acetylene-isotopologue-spectroscopy/)。R. P. P. P. M. Rijpers, A. M. Arabhavi, M. Melosso, L. Bizzocchi, F. Tamassia, S. Alessandrini, C. Puzzarini, I. Kamp, S. Brünken (2026). Spectroscopic and JWST analysis of the acetylene isotopologue ¹³CCH₂ in protoplanetary disk spectra. Astronomy & Astrophysics 掲載決定。[arXiv:2612.32327v1](https://arxiv.org/abs/2612.32327v1) · [PDF](https://arxiv.org/pdf/2612.32327v1)

Rijpers et al. (2026), 2612.32327v1 原著図2。© ESO 2026。著者の分光データとHITRANによる合成計算。 [原著図](https://arxiv.org/pdf/2612.32327v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig2.webp](./acetylene-isotopologue-spectroscopy/images/fig2.webp)　1052 × 844 px　SHA-256 45699edea4549249c8b5ce7047177e995a738e501eba85f83a50529a4d56470e。確認日 2026-12-25。

### faust-n2-cold-gas

[電波を出しにくい窒素分子を、イオンの地図から探る](./faust-n2-cold-gas/)。G. Sabatini, C. Ceccarelli, L. Podio, C. Codella, S. Bovino, C. J. Chandler, M. De Simone, N. Sakai, B. Svoboda, P. Ugliengo, E. Bianchi, M. Bouvier, L. Chahine, L. Loinard, A. López-Sepulcre, Y. Oya, C. Vastel, Z. E. Zhang, S. Yamamoto (2026). FAUST - XXXIII. A novel method to derive N₂ abundance in cold molecular environments. Monthly Notices of the Royal Astronomical Society 554, stag2187。[arXiv:2612.36022v1](https://arxiv.org/abs/2612.36022v1) · [PDF](https://arxiv.org/pdf/2612.36022v1) · [10.1093/mnras/stag2187](https://doi.org/10.1093/mnras/stag2187)

Sabatini et al. (2026), 2612.36022v1 原著図1。© 2026 The Authors。ALMA FAUST分子線から導出。 [原著図](https://arxiv.org/pdf/2612.36022v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig1.webp](./faust-n2-cold-gas/images/fig1.webp)　2060 × 756 px　SHA-256 8910e34d15d34e8bc3d634cb4145405af7c84ddb6886f69475eba6b544c0bc6e。確認日 2026-12-25。

### rr-lyrae-xrays

[こと座RR型変光星の衝撃波とX線はどう結びつくか](./rr-lyrae-xrays/)。Junzhang Li, Mingjun Liu, Haonan Yang, Yun Wang, He-Yang Liu (2026). X-rays from RR Lyrae stars. The weak energetic coupling between shock and magnetic activities in the atmosphere. Astronomy & Astrophysics 掲載決定。[arXiv:2612.40780v1](https://arxiv.org/abs/2612.40780v1) · [PDF](https://arxiv.org/pdf/2612.40780v1)

Li et al. (2026), 2612.40780v1 原著図2。© ESO 2026。磁気流体シミュレーション。 [原著図](https://arxiv.org/pdf/2612.40780v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig2.webp](./rr-lyrae-xrays/images/fig2.webp)　2136 × 2436 px　SHA-256 a3db0072e3c4776a9d61a38cb668c5865d81764afe7e973fdfa25b101907644d。確認日 2026-12-25。

### g301-runaway-massive-star

[生まれた雲を駆け抜ける大質量星の候補、G301A](./g301-runaway-massive-star/)。Toktarkhan Komesh, Andrey M. Sobolev, Sergey Yu. Parfenov, Dominique M. -A. Meyer, Guido Garay, Jarken Esimbek, Zhandos Assembay, Maxim Voronkov, Aruzhan Omar, Dmitry A. Ladeyschikov, Andrés E. Guzmán, Tie Liu, Dilda Berdikhan, Ernazar Abdikamalov (2026). A runaway massive star paving its way through its parent cloud after an explosive event. プレプリント。[arXiv:2612.34579v1](https://arxiv.org/abs/2612.34579v1) · [PDF](https://arxiv.org/pdf/2612.34579v1)

Komesh et al. (2026), 2612.34579v1 原著図3。ALMA分子線と物理量推定。 [原著図](https://arxiv.org/pdf/2612.34579v1#page=6) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig3.webp](./g301-runaway-massive-star/images/fig3.webp)　1900 × 2104 px　SHA-256 5f932430e3aee9e4ca033c8704cd0a7f320aa5de61d03246f294982f07f9d522。確認日 2026-12-25。

### gaia-dr4-parallax-zero-point

[Gaiaの視差を補正しても、赤い星に残るずれ](./gaia-dr4-parallax-zero-point/)。Shunhong Deng, Yang Huang, Shunxuan He, Qikang Feng, Haozhu Fu, Chuanjie Zheng (2026). Characterizing the Gaia DR4 Parallax Zero Point with Standard Candles. Research in Astronomy and Astrophysics 投稿中。[arXiv:2612.30241v1](https://arxiv.org/abs/2612.30241v1) · [PDF](https://arxiv.org/pdf/2612.30241v1)

Deng et al. (2026), 2612.30241v1 原著図6。原稿冒頭の表記 © 2019 National Astronomical Observatories, CAS and IOP Publishing Ltd.。Gaia星団メンバー再集計。 [原著図](https://arxiv.org/pdf/2612.30241v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig6.webp](./gaia-dr4-parallax-zero-point/images/fig6.webp)　1964 × 584 px　SHA-256 2fd083abe69147679de0fd956059239985e315bb27536aa52fc0751ad8d84bc1。確認日 2026-12-25。

### specclip-dr4-stellar-parameters

[14億個を超す星の成分を、Gaiaの粗いスペクトルから読む](./specclip-dr4-stellar-parameters/)。Hongrui Gu, Bowen Zhang, Yang Huang, Chuanjie Zheng, Xiaosheng Zhao, Shunhong Deng, Qikang Feng, Shenglan Sun, Ruizheng Jiang, Dongwei Fan, Yangming Lin, Timothy C. Beers, Kai Xiao, Jifeng Liu (2026). The SpecCLIP Gaia DR4 Catalog I: Model Adaptation, Stellar Atmospheric Parameters, and Chemical Abundances. プレプリント。[arXiv:2612.41000v1](https://arxiv.org/abs/2612.41000v1) · [PDF](https://arxiv.org/pdf/2612.41000v1)

Gu et al. (2026), 2612.41000v1 原著図7。Gaia XPからの推定と二星比較。 [原著図](https://arxiv.org/pdf/2612.41000v1#page=12) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig7.webp](./specclip-dr4-stellar-parameters/images/fig7.webp)　1708 × 2360 px　SHA-256 251d580f8077b9af74a9044e56ae9e986f7a2fe40f32a113ffb6b649c0312336。確認日 2026-12-25。

### specclip-dr4-distances

[同じ視差でも、銀河のどこに属するかで距離が変わる理由](./specclip-dr4-distances/)。Shunhong Deng, Yang Huang, Hongrui Gu, Bowen Zhang, Haozhu Fu, Qikang Feng, Chuanjie Zheng, Shenglan Sun, Xiaosheng Zhao, Timothy C. Beers (2026). The SpecCLIP Catalog II: Stellar Distance Estimates from Gaia DR4 Parallaxes with SpecCLIP-informed Priors. プレプリント。[arXiv:2612.41001v1](https://arxiv.org/abs/2612.41001v1) · [PDF](https://arxiv.org/pdf/2612.41001v1)

Deng et al. (2026), 2612.41001v1 原著図1。著者による距離分布の例示。 [原著図](https://arxiv.org/pdf/2612.41001v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig1.webp](./specclip-dr4-distances/images/fig1.webp)　2084 × 668 px　SHA-256 839c1b4e2b70f686bd790fd32f84d8aeb1888e8a2ec3c6a09fbb35b6b55d9901。確認日 2026-12-25。

### gaia-dr4-close-pairs

[一つに見える星の幅から、二つの星の間隔を測る](./gaia-dr4-close-pairs/)。Thomas Marquart (2026). It takes two to broaden: Close pairs in Gaia DR4 epoch images - Relative astrometry and flux ratios below 250 mas. プレプリント。[arXiv:2612.32202v1](https://arxiv.org/abs/2612.32202v1) · [PDF](https://arxiv.org/pdf/2612.32202v1)

Marquart (2026), 2612.32202v1 原著図1。© ESO 2026。Gaia走査とORB6軌道の比較。 [原著図](https://arxiv.org/pdf/2612.32202v1#page=3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig1.webp](./gaia-dr4-close-pairs/images/fig1.webp)　2128 × 728 px　SHA-256 dece91a2d6d3c41839882134dd40adb6ae10afdb2a8b6d661b440ef1b4e40e14。確認日 2026-12-25。

### spherex-background-atlas

[天の川の中央は、どの波長から周囲より明るくなるのか](./spherex-background-atlas/)。Wanggi Lim, Jae Hwan Kang, Keunho Kim (2026). A SPHEREx Spectral Background Atlas of the Roman Galactic Plane Survey Footprint. The Astrophysical Journal Supplement Series 投稿中。[arXiv:2612.38508v1](https://arxiv.org/abs/2612.38508v1) · [PDF](https://arxiv.org/pdf/2612.38508v1)

Lim et al. (2026), 2612.38508v1 原著図2。SPHERExの強度比の統計。 [原著図](https://arxiv.org/pdf/2612.38508v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig2.webp](./spherex-background-atlas/images/fig2.webp)　996 × 1196 px　SHA-256 d36db6281dfc9f8a81969e4fad33d6c7ccb4a8afe81729665cbdc436e71efc43。確認日 2026-12-25。

### seismic-evolution-classification

[星の振動を測らずに、進化の段階をどこまで見分けられるか](./seismic-evolution-classification/)。P. Figueira, M. S. Cunha, R. Luque (2026). Direct classification of stellar evolutionary stages from fundamental stellar parameters. Astronomy & Astrophysics 掲載決定。[arXiv:2612.35668v1](https://arxiv.org/abs/2612.35668v1) · [PDF](https://arxiv.org/pdf/2612.35668v1)

Figueira et al. (2026), 2612.35668v1 原著図1。© ESO 2026。Gaia FLAMEからの分類。 [原著図](https://arxiv.org/pdf/2612.35668v1#page=4) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig1.webp](./seismic-evolution-classification/images/fig1.webp)　2096 × 716 px　SHA-256 e44b5cba76d66893dfd0d238491b5afbf8062e937c38f0d7175de0b00bcce45c。確認日 2026-12-25。

### openorbit-gaia-dr4

[Gaiaが描いた楕円は本当に連星の軌道か](./openorbit-gaia-dr4/)。Kareem El-Badry, Hans-Walter Rix, Casey Y. Lam, Natsuko Yamaguchi, Cheyanne Shariat, Leonardo Betancourt, Kevin B. Burdge, Maude Gull, Jessica R. Lu, Laurent Mahy, Tsevi Mazeh, Geoffrey Mo, Johanna Müller-Horn, Pranav Nagarajan, Ben Pennell, Dominick Rowan, Sahar Shahaf, Mitchel Stoop (2026). OpenOrbit: Four million binaries and 45 black hole candidates from Gaia DR4 astrometry. プレプリント。[arXiv:2612.30798v1](https://arxiv.org/abs/2612.30798v1) · [PDF](https://arxiv.org/pdf/2612.30798v1)

El-Badry et al. (2026), 2612.30798v1 原著図4。Gaia時系列の軌道適合。 [原著図](https://arxiv.org/pdf/2612.30798v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig4.webp](./openorbit-gaia-dr4/images/fig4.webp)　2080 × 1476 px　SHA-256 ae258a5162c11d018376e36eebf3566d67592ce9cecaa5b0c54fecee1e54d357。確認日 2026-12-25。

### k-giant-mir-standards

[明るさの物差しにする星は、どれほど安定しているか](./k-giant-mir-standards/)。Yuki Kojima, Takafumi Kamizuka, Takashi Miyata, Yuki Hirao, Itsuki Sakon, Akira C. Naruse, Riko Senoo (2026). Variability analysis of K giants for their use as mid-infrared standard stars. Publications of the Astronomical Society of Japan, psag160。[arXiv:2612.29691v1](https://arxiv.org/abs/2612.29691v1) · [PDF](https://arxiv.org/pdf/2612.29691v1) · [10.1093/pasj/psag160](https://doi.org/10.1093/pasj/psag160)

Kojima et al. (2026), 2612.29691v1 原著図7。© 2026 Astronomical Society of Japan。NEOWISE時系列の分布。 [原著図](https://arxiv.org/pdf/2612.29691v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig7.webp](./k-giant-mir-standards/images/fig7.webp)　1828 × 1236 px　SHA-256 eb3669636dfe572b87be7c7f91ce9c5f01880894f57be0c9032156cfd036a758。確認日 2026-12-25。

### t-crb-gaia-orbit

[かんむり座T星の軌道から、高温の光の出どころを探る](./t-crb-gaia-orbit/)。Christian Knigge, Poshak Gandhi, Yue Zhao, Pornisara Nuchvanichakul, Simone Scaringi (2026). The orbit of the recurrent nova T Coronae Borealis as seen by Gaia and analysed with Claude. Monthly Notices of the Royal Astronomical Society 投稿中。[arXiv:2612.35597v1](https://arxiv.org/abs/2612.35597v1) · [PDF](https://arxiv.org/pdf/2612.35597v1)

Knigge et al. (2026), 2612.35597v1 原著図5。© 2026 The Authors。Gaiaと視線速度の同時適合。 [原著図](https://arxiv.org/pdf/2612.35597v1#page=7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig5.webp](./t-crb-gaia-orbit/images/fig5.webp)　2096 × 2212 px　SHA-256 59631003432dd320ad4d85ca7a8a52670779214f95d3041b2e04a15c804a88b0。確認日 2026-12-25。

### camsper-science-ai

[同じAIでも、観測チームの資料と道具が使えると何が変わるか](./camsper-science-ai/)。A. Molaeinezhad, M. Riello, N. A. Walton, R. Daniels, F. De Angeli, E. A. González-Solares, D. Bressan, G. D'Ago, L. Smith, T. Whitmarsh, P. Burgess (2026). CAMSPER: a governed agentic AI platform for data-intensive science. プレプリント。[arXiv:2612.39236v1](https://arxiv.org/abs/2612.39236v1) · [PDF](https://arxiv.org/pdf/2612.39236v1)

Molaeinezhad et al. (2026), 2612.39236v1 原著図2。著者による対応のある比較試験。 [原著図](https://arxiv.org/pdf/2612.39236v1#page=5) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig2.webp](./camsper-science-ai/images/fig2.webp)　1004 × 1712 px　SHA-256 598a775be985c91f8834448c6041a881b1824fcc45df2461a13ba6ca8067ea50。確認日 2026-12-25。

### technetium-technosignatures

[恒星の光にテクネチウムを探すとき、何が感度を決めるか](./technetium-technosignatures/)。James Guillochon (2026). How to Be Seen: Polluting Your Own Star as a Beacon to the Galaxy. プレプリント。[arXiv:2612.32630v1](https://arxiv.org/abs/2612.32630v1) · [PDF](https://arxiv.org/pdf/2612.32630v1)

Guillochon (2026), 2612.32630v1 原著図3。HST/STISスペクトルと合成線。 [原著図](https://arxiv.org/pdf/2612.32630v1#page=9) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig3.webp](./technetium-technosignatures/images/fig3.webp)　2044 × 836 px　SHA-256 990744e6021f2ee53dce3704ce967da15e74dacf3214b30511c51299a4efe0f8。確認日 2026-12-25。

### radio-seti-repeat-visits

[電波が途切れたのか、発信が終わったのか。三度目の観測の意味](./radio-seti-repeat-visits/)。Hayato Shimabukuro (2026). Identifying technosignature lifetime distributions with repeated radio SETI observations. Publications of the Astronomical Society of Japan 投稿中。[arXiv:2612.34355v1](https://arxiv.org/abs/2612.34355v1) · [PDF](https://arxiv.org/pdf/2612.34355v1)

Shimabukuro (2026), 2612.34355v1 原著図3。© 2026 Astronomical Society of Japan。著者の確率モデル。 [原著図](https://arxiv.org/pdf/2612.34355v1#page=8) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig3.webp](./radio-seti-repeat-visits/images/fig3.webp)　2060 × 852 px　SHA-256 8cb5df31ec5087dfba0ac232f238945eb4f5f7287596757c4ebf5c95eef3a41b。確認日 2026-12-25。

### evidence-life-detection

[地球外生命の証拠を、もう一度試せるか](./evidence-life-detection/)。Jacob Haqq-Misra (2026). Comparing the Standards of Evidence for Recent Life Detection Claims. The Open Journal of Astrophysics 投稿中。[arXiv:2612.31440v1](https://arxiv.org/abs/2612.31440v1) · [PDF](https://arxiv.org/pdf/2612.31440v1)

Haqq-Misra (2026), 2612.31440v1 原著図2。著者が提案する問いで再評価した表形式の図。 [原著図](https://arxiv.org/pdf/2612.31440v1#page=10) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。PDFから図全体を抽出し、可逆WebPに変換。 [fig2.webp](./evidence-life-detection/images/fig2.webp)　2048 × 1032 px　SHA-256 5ef42b7fa63b7700394a18e1127e6810e7818711b8bc9bc94674db631b7303f0。確認日 2026-12-25。
