# -*- coding: utf-8 -*-
import json, os, datetime
D = os.path.expanduser('~/mnt/youtube-summary/data/pending_summaries/')
TS = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

S = {
"UCB1MBbdhhBGxxyX9I_3eLUg__bTV4YuiBtuo.json": {
 "summary_3lines": "2026年クリスマスダブルガチャの出演キャラを徹底予想\n気質スタイルやシリーズ混入は薄くRSオリキャラが有力\nタチアナ・シェラハ・サンタ役アドラーなどを候補に挙げる",
 "key_topics": ["クリスマスガチャ予想","気質スタイル除外","RSオリキャラ","晴れ着ガチャ","サンタ候補"],
 "positive_points": ["クリスマスは例年1体は強キャラが含まれ目が離せない","初代クリモニアや昨年メロトセロなど大当たりが出た実績"],
 "negative_points": ["シングルガチャ時代は性能的に外れのケースもあった"],
},
"UCBC_Fpd3wW-2kjYXVbQJ2hQ__6bmD69Pm5vQ.json": {
 "summary_3lines": "誕生日記念の生配信でガチャを回しゴージ等を確保\n誕生日パワーでゴージ・ジュディ・代々を次々ゲット\nアントニウスの井戸攻略や語らず戦士編成も研究",
 "key_topics": ["誕生日配信","ガチャ(ゴージ/ジュディ/代々)","アントニウスの井戸","螺旋回廊630","語らず攻略","編成研究"],
 "positive_points": ["誕生日パワーでゴージ・ジュディ・代々を確保できた","代々は思ったより硬く火力も高く強い","AJのエクストラフォース設計がすごい"],
 "negative_points": ["代々は無属性攻撃を食らうのが難点","井戸の5手は自分には無理で火力が足りない","語らず戦士編成は安定して倒せない"],
},
"UCIzvPxpqEhy_HxidniB_3ow__HdK3RKCnTG8.json": {
 "summary_3lines": "GジェネETのUR武装アニメShorts\nガンダムアストレイ ゴールドフレーム天ミナを紹介\nアマテラス・天空の宣言などのボイス演出のみ",
 "key_topics": ["GジェネET","UR武装アニメ","ゴールドフレーム天ミナ","Shorts"],
 "positive_points": [],
 "negative_points": [],
},
"UCIzvPxpqEhy_HxidniB_3ow__uUfnU4ytq-o.json": {
 "summary_3lines": "GジェネETのUR武装アニメShorts\nZガンダム3号機P2型を紹介\n戦闘ボイス演出のみの短編",
 "key_topics": ["GジェネET","UR武装アニメ","Zガンダム3号機P2型","Shorts"],
 "positive_points": [],
 "negative_points": [],
},
"UCTnmCbMtBLO1IJ6iwRPkySg__50pqjL1fis4.json": {
 "summary_3lines": "今のロマサガRSのダメージ計算の仕組みを徹底解説\n最大9999万9999にエクストラフォース倍率を掛けて算出\n人との差は周回・連磨が9割でスタイル数は誤差",
 "key_topics": ["ダメージ計算解説","エクストラフォース倍率","9999万9999上限","ステータス/威力/火力補正","周回の重要性"],
 "positive_points": ["頑張れば頑張るほど強くなる良いゲームシステム","記憶再生で昔より周回が格段に楽になった"],
 "negative_points": ["周回量の差は縮めるのが難しいレベルになっている","スタイル数ボーナスの差はもう誤差で気にしなくていい"],
},
"UCTnmCbMtBLO1IJ6iwRPkySg__FimRMIFXbO4.json": {
 "summary_3lines": "螺旋回廊630階をベアのパリィ編成で攻略\nバジルの被弾バフはセオの絶望の歌で毎ターン解除\n8年前のベアと最新コヨミの火力が今も大活躍",
 "key_topics": ["螺旋回廊630階","ベアのパリィ","絶望の歌(バフ解除)","コヨミ/ハンズフォーダイ","混沌の帽子","ダグルボースのかばい"],
 "positive_points": ["8年前のベアのパリィが最新階層でも大活躍","コヨミはぶっ壊れでハンズフォーダイ44ヒットがえぐい","混沌の帽子の挑発で開幕の安定感が高い"],
 "negative_points": ["8連攻撃の1発目がベア以外に飛ぶと事故る","OD未使用時はワンちゃんのかばいが厄介","バジルの被弾バフを放置すると攻撃が通らなくなる"],
},
"UCTnmCbMtBLO1IJ6iwRPkySg__z0ypsN5l-Ac.json": {
 "summary_3lines": "12月24日のクリスマスダブルガチャを予想\n歴代の法則からRSキャラとキャラ被りなしを分析\nジョー編とシェラハ編の計6スタイルを予想",
 "key_topics": ["クリスマスガチャ予想","歴代スタイル法則","リンウッド家(ジョー編)","シェラハ編(アニー/タリア)","キャラ被りなし"],
 "positive_points": ["リンウッド家が未実装でそろそろ来る期待","毎年RSキャラを出す運営の心遣いを評価"],
 "negative_points": ["季節系ガチャ予想は当てるのが非常に難しい","ジョー編は3ヶ月前に来たばかりで時期的に早いかも"],
},
"UCdH4Ijk0D4FFJFRYrUFNzDQ__i4Hq6mNK0ZE.json": {
 "summary_3lines": "アントニウスの井戸100位以内向けの8手編成を紹介\nヴォルカノ・コヨミ・エロール・アセルス・AJの神速陣\n編成を少し変えれば6手50位も狙える",
 "key_topics": ["アントニウスの井戸","100位以内","8手立ち回り","神速陣編成","ランキング考察"],
 "positive_points": ["編成を少し組み替えれば6手50位まで狙える","紹介編成で手軽に100位台を狙える"],
 "negative_points": [],
},
"UChLJCB4jXvr1Zi0WT-a4ReQ__0uv19O572nU.json": {
 "summary_3lines": "人間男アビス編ガチャの追いガチャ実況\n150連から回し続けダブル天井(300連)に到達\n約9万ジュエルを費やしコンプ達成し自己記録更新",
 "key_topics": ["追いガチャ","人間男アビス編","ダブル天井300連","記録更新","約9万ジュエル消費"],
 "positive_points": ["人間男は4体目以降ぶち切れ強い","ダブル天井でコンプ達成し自己記録を更新"],
 "negative_points": ["ピックアップが出ているのに天井まで引く引きの悪さ","約9万ジュエル分を費やす大出費"],
},
"UCttGAXHA-hoLEVqsXoMVqXQ__tVMOwZ69drc.json": {
 "summary_3lines": "雲海の雷窟(ライクス)各シリーズのクリア生配信\nセルマが毒で語らずに刺さり確保優先度が上位に\nGBサガとエインサガが最新強スタイル不足できつい",
 "key_topics": ["雷窟(ライクス)攻略","セルマ確保","GBサガが難関","OD供給キャラ不足","クリスマスガチャ予想","年末企画告知"],
 "positive_points": ["セルマは毒が語らずに刺さり確保優先度が高い","白銀は最新スタイルで雷窟では完全エース級","ロマサガRSは毎年すぐインフレし来月には余裕で倒せる"],
 "negative_points": ["GBサガは女神/神/人間ばかりでシナジーがなく弱い","エインサガは毒持ちがビューネイだけで手数不足","今年は全体的にスタイル実装数が少ない"],
},
}

for fn, up in S.items():
    p = D + fn
    with open(p, encoding='utf-8') as fp:
        d = json.load(fp)
    d['summary_3lines'] = up['summary_3lines']
    d['key_topics'] = up['key_topics']
    d['positive_points'] = up['positive_points']
    d['negative_points'] = up['negative_points']
    d['summarized_at'] = TS
    with open(p, 'w', encoding='utf-8') as fp:
        json.dump(d, fp, ensure_ascii=False, indent=2)
    print('updated', fn)
print('ALL DONE', TS)
