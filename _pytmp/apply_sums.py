# -*- coding: utf-8 -*-
import json, os
from datetime import datetime, timezone

D = os.path.expanduser('~/mnt/youtube-summary/data/pending_summaries/')
TS = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

S = {
"UCB1MBbdhhBGxxyX9I_3eLUg__G0n4m7o2iSY.json": {
 "summary_3lines": "サラ[厄]レイド速報。関節無効で直接攻撃アタッカーが必須。\nエロール有りなら世界記録は2分前半の見込み。\nエロール無しでも3分切り編成で満額1000億達成可能。",
 "key_topics": ["サラ厄レイド","関節無効","エロール","アタッカー厳選","3分切り編成"],
 "positive_points": ["エロール無しでも3分切りで満額1000億に到達可能","エロールが裁定を更新した編成のキー存在"],
 "negative_points": ["新アタッカーの性能は未検証で具合が不明"],
},
"UCB1MBbdhhBGxxyX9I_3eLUg__NrLMtwvmeOY.json": {
 "summary_3lines": "12月闘者の関門「穢れし聖獣」の速報解説。\nエロール＆フォルネウスがキーで自由枠を2枠作成可能。\n冷雷アタッカーと新置物で3パターンの編成を紹介。",
 "key_topics": ["闘者の関門","穢れし聖獣","自由枠","エロール/フォルネウス","バッサール/ブーケ"],
 "positive_points": ["エロール＋フォルネウスで自由枠を2枠作れる","バッサールは挙動が早く最速向き","ブーケは20連打でワンパンしやすく楽"],
 "negative_points": ["手持ちが少ないと編成に工夫が必要になる"],
},
"UCB1MBbdhhBGxxyX9I_3eLUg__a0TgCYqAXNE.json": {
 "summary_3lines": "8周年エロールのガチャ性能評価。汎用SSS・総合SS。\n万能エクストラ・火力バフ・防御・デバフが一通り揃う。\nダメブロ2回でサイヴァ超えの軸スタイル、引き推奨。",
 "key_topics": ["エロール","ガチャ評価","万能エクストラ","ダメブロ2回","軸スタイル"],
 "positive_points": ["攻撃せず火力サポートでき高難度も周回も隙がない","ダメブロ2回という久々の回数更新","裁判を超える数値で引いておくべき神性能"],
 "negative_points": ["復刻の裁判(サイヴァ)は罠で優先度が下がる","技＆術エクストラ被りで裁判が1.5倍にパワーダウン","爆発的に強い箇所はなく平均値型の強さ"],
},
"UCBC_Fpd3wW-2kjYXVbQJ2hQ__b0IpVkvvKA0.json": {
 "summary_3lines": "サラ厄レイドでエロール・サイヴァ・コッペパンを比較検証。\n補助技のみでもエロール編成が火力・回復ともに優秀。\nエロールは時短とバフ量が大きく裁判超えの新神候補。",
 "key_topics": ["バフサポーター比較","エロール","サイヴァ","コッペパン","レイドサラ厄"],
 "positive_points": ["エロールは攻撃せず時短とバフ量を両立できる","回復量が大きくダメブロ付きで高難度も活躍","補助技だけで火力が約5億も伸びる"],
 "negative_points": ["コッペパンは瀕死維持できず火力が落ちる","コッペパンは冷属性と回復で相性が悪い"],
},
"UCIzvPxpqEhy_HxidniB_3ow__1oczFH7vRZ8.json": {
 "summary_3lines": "ジージェネエターナルのSRガンダムジェミナス01紹介。\nアサルトブースター装備の武装アニメを収録したショート。\nEXシステム発動のボイス演出を見せる短尺動画。",
 "key_topics": ["ジージェネエターナル","ガンダムジェミナス01","武装アニメ","Shorts"],
 "positive_points": [],
 "negative_points": [],
},
"UCIzvPxpqEhy_HxidniB_3ow__6DZpuEKF9zk.json": {
 "summary_3lines": "ジージェネエターナルのSRガンダムジェミナス02紹介。\nアサルトブースター装備の武装アニメを収録したショート。\nBXシステム起動のボイス演出を見せる短尺動画。",
 "key_topics": ["ジージェネエターナル","ガンダムジェミナス02","武装アニメ","Shorts"],
 "positive_points": [],
 "negative_points": [],
},
"UCIzvPxpqEhy_HxidniB_3ow__zQfZbaeYoow.json": {
 "summary_3lines": "8周年記念フェス暦編・エロール編を無償ジュエルで回す前編。\n暦編80連はヴィンセントのみでピックが伸び悩む。\nエロール編も1体ずつと渋く、後編の優勝ガチャへ続く。",
 "key_topics": ["8周年ガチャ","暦(こよみ)編","エロール編","無償160連","すり抜け"],
 "positive_points": ["エロールは置き物サポーターとして引きダッシュ級に強そう","無償ジュエルが大量に配られお得"],
 "negative_points": ["すり抜けが多くピックが全然出ない","終盤で引きが止まり爆死気味"],
},
"UCNZslKXryDOOEZz7C5aW1TQ__E3Vi7bH9cr0.json": {
 "summary_3lines": "8周年優勝ガチャとエロール編をW合計200連引く配信。\nエロールを最優先で確保、ジニー等すり抜けも多数。\n優勝セールが値下げで超お得、暦読みも強化され必引き。",
 "key_topics": ["Wガチャ200連","エロール優先","暦読み","優勝ガチャセール","すり抜け"],
 "positive_points": ["エロールは置き物性能が良くレイドで使えそうで最優先","優勝ガチャセールが値下げで非常にお得","熱属性強化ターンでボルカノも欲しい性能"],
 "negative_points": ["ジニー等のすり抜けが多発","暦読みは天井1でも出ず引きが渋い"],
},
"UCNZslKXryDOOEZz7C5aW1TQ__G4mJCxTBh0A.json": {
 "summary_3lines": "サラ厄レイドで900億～満額の3分前後編成を実況。\n関節無効の豪体でモドのデバフ後に直接攻撃で削る。\n追撃事故で3分超過も、編成改良で最速2分24秒達成。",
 "key_topics": ["サラレイド","満額1000億","関節無効豪体","モドデバフ","2分台編成"],
 "positive_points": ["モドのデバフで火力が伸ばしやすくなる","キハ編成やコッペパン採用で2分24秒まで短縮","語りのカタリナは火力が出て優秀"],
 "negative_points": ["モドやキャッシュの追撃発生でタイムをロス","接石(継承)失敗で火力が足りない場面あり"],
},
"UCNZslKXryDOOEZz7C5aW1TQ__TAiGacMpLBk.json": {
 "summary_3lines": "8周年新スタイル6人の性能をテキストで確認する配信。\nこよみ編は約5億アタッカー、暦読みは約7億級の火力。\nエロールはダメブロ2回級でぶっ壊れ、最優先で引き推奨。",
 "key_topics": ["新キャラ6人性能","こよみ編","暦読み","エロール","ダメブロ2回"],
 "positive_points": ["エロールは明らかに盛られ事実上ダメブロ2回でぶっ壊れ","暦読みはこのガチャ分だけで約7億に届く火力","こよみ編は約5億アタッカーで防御性能もあり勧めやすい"],
 "negative_points": ["こよみ系は20回行動以下に抑える制約がある","ビーバーは大打のため様子見評価","新ビンセントは構成が尖りすぎで様子見"],
},
"UCNZslKXryDOOEZz7C5aW1TQ__qCs1c6RrUJM.json": {
 "summary_3lines": "無料63連ガチャ(7月末までのロマフェス闇鍋)の優先度解説。\n最優先はサイヴァ、次いで西王アビス・ビクトール・暦読み。\n過去の使用回数ランキングと一致する神ガチャとの評価。",
 "key_topics": ["63連ガチャ","闇鍋ガチャ","サイヴァ最優先","西王アビス","天井交換優先度"],
 "positive_points": ["サイヴァ・西王アビス・暦読みが大当たりで最優先","AJ・ビクトール・ターミンも継承や特攻で有用","過去一狂った神ガチャ級のラインナップ"],
 "negative_points": ["サイはゴリ押しに向かず人を選ぶ評価"],
},
"UCSQQQENHsSigOcawOR2Pl4A__eUUUG9bPpIM.json": {
 "summary_3lines": "8周年「厄淵第1弾」ガチャを視聴者と雑談しつつ性能確認。\nエロールは持ち技＋追撃で火力十分、暦読みは控えめな印象。\nビンセントは火力低めだがクリティカル台は悪くない評価。",
 "key_topics": ["厄淵第1弾ガチャ","エロール","暦読み","ビンセント","ボルカノ"],
 "positive_points": ["エロールは持ち技と追撃で結構な火力がある","ビンセントのクリティカルエクストラ台は悪くない","ボルカノは元が強く良い調整"],
 "negative_points": ["暦読みは控えめで別格な強さは感じない","ビンセント自身の火力はなさそう","呪爆20個超過で強力デバフが付き扱いが難しい"],
},
"UCTnmCbMtBLO1IJ6iwRPkySg__qQZ-KmBrlN8.json": {
 "summary_3lines": "8周年公式生放送直後の大盛り上がりガチャライブ配信。\n錬成1000個化や記憶再戦の支援アイテム解禁を高評価。\nエロール・こよみの2枚看板と新ビンセントの性能を解説。",
 "key_topics": ["8周年ガチャライブ","公式生放送振り返り","錬成1000個","記憶再戦改善","エロール/こよみ"],
 "positive_points": ["錬成が5個から1000個まで一括可能になり大好評","記憶再戦中に支援アイテムが使えるアプデが便利","エロール＆こよみの2枚看板で環境を作りそう"],
 "negative_points": ["公式生放送が長くメンテ待ちが長かった"],
},
"UCttGAXHA-hoLEVqsXoMVqXQ__S_JihLMN6So.json": {
 "summary_3lines": "8周年SS3体確定63連ガチャの当たり＆天井交換おすすめ解説。\n西王アビス・暦み・サイヴァ・ビクトール等を実践視点で評価。\n幻影迷宮向けにエリス・大決戦アイス・水着ヒューズ等も紹介。",
 "key_topics": ["63連ガチャ","天井交換","西王アビス","暦み(万能型)","幻影迷宮向け"],
 "positive_points": ["西王アビスは2スタイル分の性能で狙い目","7.5周年暦みは弱点がなく新規に特におすすめ","水着お玉やエジは周回・置き物で現役"],
 "negative_points": ["サイヴァはエロール実装で取得優先度が下がった","DQタクトコラボスタイルは対象外で入手不可","旧ビンセントは新スタイル実装で優先度を落としてよい"],
},
"UCv41cxF-vvrbJTjX3u4r2QQ__pC_1BcEJbeI.json": {
 "summary_3lines": "8周年制圧戦サラ[厄]レイドの満額2分台編成を2種紹介。\n関節99%カットの豪体のため直接攻撃アタッカーが必須。\n最速はファイター編成2分3秒、レッド編成は2分28秒。",
 "key_topics": ["制圧戦サラ厄","満額1000億","関節99%カット","2分3秒編成","カタリナ/レッド"],
 "positive_points": ["ファイターシフト編成で最速2分3秒の満額達成","レッド活用編成でも2分28秒で満額可能"],
 "negative_points": ["原流・バッサール・暦みは関節主体でダメージを稼げない","全制圧後はリキャスト・スタンバイ無効で編成が変わりそう"],
},
}

done=0; miss=[]
for fn, fields in S.items():
    p = D+fn
    if not os.path.exists(p):
        miss.append(fn); continue
    d = json.load(open(p, encoding='utf-8'))
    d['summary_3lines']   = fields['summary_3lines']
    d['key_topics']       = fields['key_topics']
    d['positive_points']  = fields['positive_points']
    d['negative_points']  = fields['negative_points']
    d['summarized_at']    = TS
    with open(p, 'w', encoding='utf-8') as fp:
        json.dump(d, fp, ensure_ascii=False, indent=2)
    done+=1
print('done:', done, 'ts:', TS)
if miss: print('MISSING:', miss)
