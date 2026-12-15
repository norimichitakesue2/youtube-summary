# -*- coding: utf-8 -*-
import json, os, datetime
D = os.path.join(os.path.dirname(__file__), "..", "data", "pending_summaries") + "/"
NOW = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00","Z")

data = {
"UCNZslKXryDOOEZz7C5aW1TQ__D9LgU9UCDAc.json": {
 "summary_3lines": "鬼八【厄】レイドを★2編成で最速討伐に挑戦\n2パターン試し1回目は初動技が入り失敗\n本命編成で2分11秒の討伐を達成",
 "key_topics": ["鬼八厄レイド","★2編成討伐","最速タイム","アルベルト","2分11秒"],
 "positive_points": ["キャッシュが鬼八によく刺さり火力が伸びる","★2編成でも2分11秒まで詰められた"],
 "negative_points": ["1回目は初動技が入って失敗しタイムロス","弓の鬼八なのに幻気鬼八で弓が使いづらい"]
},
"UCTnmCbMtBLO1IJ6iwRPkySg__FL7gp_r16Kk.json": {
 "summary_3lines": "制圧戦の追加報酬・弓武器と新陣形を解説\n羅刹の顎は専用素材でしか錬磨できず要注意\nオーバーアクセラレート改は汎用性抜群の当たり",
 "key_topics": ["制圧戦追加要素","羅刹の顎","専用錬磨素材","オーバーアクセラレート改","間接攻撃プラス"],
 "positive_points": ["羅刹の顎は武器威力75・術威力75で優秀","エクストラフォース羅刹が無条件付与で誰でも使える","新陣形は全バフ50%・被ダメ軽減25%で化け物クラス","ゲージ加速15%が編成次第で便利"],
 "negative_points": ["羅刹の顎は専用素材でしか錬磨できない罠がある","制圧戦の期間があと10日と短く計画的に作る必要"]
},
"UCBC_Fpd3wW-2kjYXVbQJ2hQ__sbg4BS-L1fI.json": {
 "summary_3lines": "螺旋620で最強ジャマー3体を比較検証\n短期戦はセルマ、汎用性は聖王アビスが優秀\nクジンシーも技術切替で現役と判明",
 "key_topics": ["最強ジャマー検証","螺旋回廊620","セルマ厄","聖王アビス","クジンシー"],
 "positive_points": ["セルマは敵のBPを大きく削りデバフ量も多い","セルマは攻撃参加でき短期戦の火力貢献が高い","聖王アビスは継承技が豊富で活躍の場が広い","流派の歌が凄かった","クジンシーも技術切替で現役で活躍できる"],
 "negative_points": ["ジョーカ戦はダメージがランダムで検証しづらい","防御強化量が足りず長期戦は耐えにくい"]
},
"UCNZslKXryDOOEZz7C5aW1TQ__c4O_k4AcGOU.json": {
 "summary_3lines": "コーディリアの技2/技3二つの型を試用\n継承技ありでセルマと相乗し火力爆発\nこよみ・エロールとの引属性編成が好相性",
 "key_topics": ["コーディリア","デビルステア","クリスタルプリズン","継承技シナジー","引属性編成"],
 "positive_points": ["コーディリアはスイッチ型として完成度が高い","継承技ありで相乗効果によりセルマの火力も上がる","オーバードライブ台で味方全員が火力1.75倍","エロール組でPP・HP回復まで入って強力"],
 "negative_points": ["バランス型は継承技がないと重く扱いづらい","EP(BP)消費が重くなりやすい"]
},
"UCTnmCbMtBLO1IJ6iwRPkySg__4mxTp0lygnA.json": {
 "summary_3lines": "コーディ編ガチャでキッカ狙いに挑戦\n序盤SS4体も欲しいキャラは出ず\n結局天井まで回しキッカは交換で確保",
 "key_topics": ["コーディアビス編ガチャ","キッカ狙い","物欲センサー","天井","コンプリート"],
 "positive_points": ["序盤の無料20連でSSが4体も出た","コーディのセリフに感動しキャラ愛を語れた"],
 "negative_points": ["一番欲しいキッカが最後まで出ず物欲センサーを痛感","すり抜けが多く天井3万ジュエルまで届いた","ビカビカ演出が大きくても爆発しないのが寒い"]
},
"UCTnmCbMtBLO1IJ6iwRPkySg__BwZdjpdKcco.json": {
 "summary_3lines": "8周年18スタイルの確保優先度をランク付け\n最優先はエロール・コヨミ・リラの3体\nインフレで環境が大きく変わると予想",
 "key_topics": ["確保優先度ランキング","8周年ガチャ","エロール","リラ","環境変化"],
 "positive_points": ["エロールは環境を作る最優先キャラ","リラは7コスト編成リーダーで替えが効かない","ボルカノは極熱化持ちで暦と好相性","キッカ・セルマアビスもエクストラフォースが優秀"],
 "negative_points": ["ガチャが次々被る期間で全部取るとキリがない","シレは編成に入りづらく不遇","極何々を全属性揃えるのは至難の業"]
},
"UCdH4Ijk0D4FFJFRYrUFNzDQ__nOPCKL0HMuM.json": {
 "summary_3lines": "第150回メタルアルカイザーの井戸を実装前考察\n弱点は雷と妖属性、奇数ターン有利の掟\n適正23体とおすすめ6編成を紹介",
 "key_topics": ["メタルアルカイザーの井戸","雷妖属性弱点","適正キャラ23体","おすすめ6編成","奇数ターン"],
 "positive_points": ["最近の井戸はやりごたえがあり運営を評価","大本命のボルカノ・夢羽・ヴィクトール編成が良い","キッカもかなりやばいキャラで活躍見込み"],
 "negative_points": ["雷と妖が弱点でキャラ選びが難航","こよみ編成はボルカノ抜きだと少し厳しい"]
},
"UCTnmCbMtBLO1IJ6iwRPkySg__4uulhLmVUwo.json": {
 "summary_3lines": "セルマ厄編ガチャにコンプ狙いで挑戦\nすり抜け連発もステップ6-7で巻き返し\n80連でコンプ、両ガチャ計230連で完了",
 "key_topics": ["セルマアビス編ガチャ","引属性編成強化","すり抜け","ステップガチャ","コンプリート"],
 "positive_points": ["セルマとコーディの引属性編成が好相性","ステップ6-7の救済でコンプできた","引(陰例)編成がトップレベルに強化された"],
 "negative_points": ["すり抜けが多くピックアップがなかなか出ない","一度天井に行くと3万ジュエルが一気に減る","結局1万3000円の課金が必要だった"]
},
"UCVWjF9UkqPAgr4myD6L91QA__UU4AZ4jpBM4.json": {
 "summary_3lines": "螺旋620ボクオーンを8周年キャラで攻略\n敵ギミックに応じた技/術・OD対応を解説\n行動順デバフと火力確保がポイント",
 "key_topics": ["ボクオーン","螺旋回廊620","敵ギミック対応","行動順デバフ","OD配布"],
 "positive_points": ["技と術の両方＋OD配布を持つキャラが扱いやすい","被弾時デバフを持つキャラと相性が良い"],
 "negative_points": ["敵のギミックが多く対応が複雑","長期戦では強制終了ギミックがありある程度の火力が必要"]
},
"UCv41cxF-vvrbJTjX3u4r2QQ__1ZuTJnYiBJg.json": {
 "summary_3lines": "制圧戦の魂一致EXF無し自己最速1分21秒を解説\n前回から2秒短縮した編成変更点を紹介\n環境次第で1分20秒切りも可能と展望",
 "key_topics": ["制圧戦ホーリーライト回帰","自己最速1分21秒","魂一致EXF無し","編成変更","ヴィンセント"],
 "positive_points": ["前回より2秒短縮し1分21秒を達成","環境次第で1分20秒切りも狙える"],
 "negative_points": ["魂一致エクストラフォース無しだとこれが限界"]
},
"UCv41cxF-vvrbJTjX3u4r2QQ__ezNoEG51KPQ.json": {
 "summary_3lines": "制圧戦で気づいた3点と複数編成を解説\nアーニャ回避の前回解説ミスを訂正・謝罪\n最速1分23秒〜アセルス無し2分7秒まで紹介",
 "key_topics": ["制圧戦ホーリーライト回帰","アビスの深淵","コーデリアアビス術領域","自己最速1分23秒","アセルス無し編成"],
 "positive_points": ["コーデリアアビスは術領域で術ダメージが上昇し周回おすすめ","火力別に複数の編成選択肢を提示"],
 "negative_points": ["前回のアーニャ回避解説が誤りだった(毎ターン回避ではない)","最速編成は記憶再戦推奨でアタッカー2人を瀕死にする必要"]
},
"UCttGAXHA-hoLEVqsXoMVqXQ__1ujO3uR95Do.json": {
 "summary_3lines": "新規勢向けお悩み相談会の生配信\n育成優先度・錬磨・属性など多数の質問に回答\n好きなキャラ・シリーズを追う遊び方を推奨",
 "key_topics": ["新規お悩み相談","ソウルアビリティ","エクストラフォース重複","錬磨おすすめ","育成優先度"],
 "positive_points": ["最新スタイルや暦み・エロールを優先育成すればOK","ジュエルが貯まりやすく少し我慢で前線復帰できる","好きなキャラ・シリーズを追う遊び方が長続きする","エロールは置くだけで仕事する超万能キャラ"],
 "negative_points": ["アビリティ説明が複雑でUIが老眼に厳しいと不満","エクストラフォースゲーになっており表記が分かりづらい","アビス系は術属性を他スタイルに継承できず将来性が薄い"]
},
}

done=[]
for fn, fields in data.items():
    p = D+fn
    with open(p, encoding="utf-8") as fp:
        d = json.load(fp)
    d["summary_3lines"] = fields["summary_3lines"]
    d["key_topics"] = fields["key_topics"]
    d["positive_points"] = fields["positive_points"]
    d["negative_points"] = fields["negative_points"]
    d["summarized_at"] = NOW
    with open(p, "w", encoding="utf-8") as fp:
        json.dump(d, fp, ensure_ascii=False, indent=2)
    done.append(fn)
print("UPDATED", len(done), "files at", NOW)
