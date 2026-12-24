# -*- coding: utf-8 -*-
import json, os, datetime
D = os.path.expanduser('~/mnt/youtube-summary/data/pending_summaries/')
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

S = {
"UCB1MBbdhhBGxxyX9I_3eLUg__iwVj0PQnD58": {
 "summary_3lines": "クリスマスガチャ考察。織りキャラなしでサンタ役の父親が登場。\nエレンが1ヶ月半後のデスサガ発売日に再登場との予想=2度美味しい。\n追加イベントは無人島のみで連達も少なめ、明後日のサプライズに期待。",
 "key_topics": ["クリスマスガチャ","エレン再登場予想","デスサガ発売日","無人島イベント","連達"],
 "positive_points": ["発売日にエレン再登場なら2度おいしい","無人島は簡単な所だけで1500ジュエル配布"],
 "negative_points": ["発売日に主人公を揃えない構成は狂気と評","イベントが無人島のみで薄い","連達が少なめ"]
},
"UCIzvPxpqEhy_HxidniB_3ow__6OYX70hJb3Y": {
 "summary_3lines": "12/24開始ドタバタホリデーナイトの更新情報まとめ。\nWガチャでエレン編と人間女編、ドロレスは最推しで絶対確保。\n報酬3000ジュエルやSSセイントブーツ入手可、無人島7回も開催。",
 "key_topics": ["ドタバタホリデーナイト","エレン編ガチャ","人間女編ガチャ","ドロレス確保","無人島第7回"],
 "positive_points": ["パネル報酬3000ジュエルはお得","SS副防具セイントブーツ入手可","ドロレスは最推しで絶対取る案件","期間限定2本でボリュームそこそこ"],
 "negative_points": ["最近全体的に引きがよくない","新年ガチャが年越し30分前の時間帯"]
},
"UCIzvPxpqEhy_HxidniB_3ow__bFlOz8l5AUY": {
 "summary_3lines": "UR機体ジ・Oの武装アニメーションを見せるショート動画。\n「ここまでだな」等の挑発的なセリフ演出が流れる。\nGジェネエターナルのEX武装紹介クリップ。",
 "key_topics": ["ジ・O","UR武装アニメ","ショート動画","Gジェネエターナル"],
 "positive_points": [],
 "negative_points": []
},
"UCIzvPxpqEhy_HxidniB_3ow__yamD5Dubjp8": {
 "summary_3lines": "Gジェネエターナルのロードマップ配信まとめ、情報量が膨大。\n12/31にGレコ参戦、月末ガチャはデスティニーSPEC2など限定多数。\nログボ等で計6000ダイヤ配布、UI改善や所持上限拡張も予定。",
 "key_topics": ["ロードマップ","Gレコ参戦","デスティニーSPEC2","6000ダイヤ配布","復刻ガチャ","UI改善"],
 "positive_points": ["デスティニーSPEC2の参戦が予想外で楽しみ","ログボ＋パネルで6000ダイヤ配布はありがたい","UR確定選択の無料10連がありがたい","Gセルフのスキル使用など新仕様が楽しみ","憎悪の螺旋で赤服クルーゼ入手は熱い","所持上限拡張がありがたい"],
 "negative_points": ["ダイヤが貯まっておらず300連がきつい","Gレコは敵サイドの印象が薄い","メインステージが横長でスクロールが面倒","2周年のボリュームが楽しみ半分で怖い"]
},
"UCNZslKXryDOOEZz7C5aW1TQ__P6ykFcIiRmA": {
 "summary_3lines": "アンサガ系新キャラの評価ランキング、カタラズ基準で査定。\n豪鬼はSS火力枠で長期戦に強い当たり、ヌワージとジュリーはS。\n軽減率と火力を両立する子を今後高評価する方針を提示。",
 "key_topics": ["新キャラランキング","カタラズ基準","豪鬼SS評価","ヌワージ","ジュリー","3強エロコヨセルマ"],
 "positive_points": ["豪鬼はSS当たりで長期戦に強い","ヌワージは防御軽減80%超で汎用性高い支援","ジュリーは配布家族5人シナジーで火力爆上げ","ゴーシュ入りガチャは多方面強化で当たり","ウルピナがついに輝ける環境"],
 "negative_points": ["ヌワージは登場時期不明で逃す可能性","ヌワージはペントと被り今はS止まり","ジュリーの家族シナジーはニッチで150階は厳しい","豪鬼は未入手で実感を語れない"]
},
"UCNZslKXryDOOEZz7C5aW1TQ__xoJmbfS1wKM": {
 "summary_3lines": "クリスマスWガチャの公式情報を速報チェック。\nエレン編と人間女編、エレンと父親がディフェンダー候補と予想。\n強いディフェンダー不足でカタラズは3回に1回しか勝てない状況。",
 "key_topics": ["ドタバタホリデーナイト","エレン編／人間女編","ディフェンダー予想","カタラズ攻略","無人島第7回"],
 "positive_points": ["ドロレスはさかえめ不足のこの時期に好適","ディフェンダーの価値が上がっている","無人島は応援でジュエルがもらえ助かる"],
 "negative_points": ["カタラズが難しく3回に1回しか勝てない","斬系スタイルが強くなさそう","強いディフェンダーが不足している"]
},
"UCTnmCbMtBLO1IJ6iwRPkySg__O6RwsbNBi1k": {
 "summary_3lines": "今年ラストのクリスマスガチャ告知を実況チェック。\nエレン編・人間女編の計6スタイル、エレンのイラストを大絶賛。\n後半は予想答え合わせ、投稿者は6分の0で全外れの結果に。",
 "key_topics": ["クリスマスガチャ告知","ドタバタホリデーナイト","6スタイル","エレン推し","予想答え合わせ"],
 "positive_points": ["エレンのクリスマスイラストが最高で500点","報酬3000ジュエルがありがたい","無人島チャレンジで多くのジュエル獲得可","ガチャが超豪華で楽しみ"],
 "negative_points": ["自身の登場キャラ予想が6分の0で全外れ","大晦日ガチャで年末年始に休みがない"]
},
}

for k,v in S.items():
    p = D + k + '.json'
    d = json.load(open(p, encoding='utf-8'))
    d['summary_3lines'] = v['summary_3lines']
    d['key_topics'] = v['key_topics']
    d['positive_points'] = v['positive_points']
    d['negative_points'] = v['negative_points']
    d['summarized_at'] = now
    with open(p, 'w', encoding='utf-8') as fp:
        json.dump(d, fp, ensure_ascii=False, indent=2)
    print('updated', k)
print('done at', now)
