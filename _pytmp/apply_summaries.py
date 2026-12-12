# -*- coding: utf-8 -*-
import json, os, datetime

D = 'data/pending_summaries/'
NOW = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

S = {
 'UCB1MBbdhhBGxxyX9I_3eLUg__SH-RPaCPUsc.json': {
   'summary_3lines': '8周年中盤は制圧戦ストーリー準拠のアビス系ガチャと予想\nセルマ・リラ・ウィル・白銀の4体が今週は濃厚\nキッカや黒絵は確実、千秋は当面見送りと読む',
   'key_topics': ['ガチャ日程予想', 'アビス系ガチャ', 'セルマ/リラ', 'キッカ濃厚', '千秋見送り'],
   'positive_points': ['セルマは立ち絵もドットも完成済み', 'リラはアビス化キハチのまぶだちで登場', 'キッカは八歌仙絡みで濃厚な当たり'],
   'negative_points': ['千秋は立ち絵のみで当面実装なしと読む', 'セシリアは名前だけで未実装'],
 },
 'UCB1MBbdhhBGxxyX9I_3eLUg__tGCcHTcaPvA.json': {
   'summary_3lines': '6ガチャ18体を比較、エロールと暦読みが2トップ\nキハチは万能で霊雷無効バリア6ターンが唯一無二\n優先度2まで全力、キッカまで、セルマ4は様子見',
   'key_topics': ['18体比較ランキング', 'エロール/暦読み', 'キハチ万能', '優先度評価', 'セルマ様子見'],
   'positive_points': ['エロールと暦読みは2トップで必ず確保', 'キハチは万能で霊雷無効バリア6ターンが強力', 'ボルカノは置き物バフとOD満タで便利さ抜群', 'セルマはデバフ＋オフェンシブで無難に強い'],
   'negative_points': ['ジニーはセルマより弱いデバッファーで不遇', 'リラはエロール/サイバと丸かぶりで刺さらずスルー', 'コーデリアは火力バフもSSSもナーフされ永久選択不可', '白銀はダメブロを使うと火力が下がる呪い'],
 },
 'UCdH4Ijk0D4FFJFRYrUFNzDQ__mRX5hHr08lk.json': {
   'summary_3lines': 'コーデリア厄の能力値早見表を公開し考察\nサポートはサイバ超え、アタッカーは陰/だ属性の新軸\n2ターン以降トリプルS24連打で中長期戦に活躍',
   'key_topics': ['コーデリア厄', '能力値早見表', 'サポート運用', 'アタッカー運用', '陰/だ属性'],
   'positive_points': ['サポート軸はサイバよりエクフォ付与・防御弱化・軽減が良い', '2ターン以降トリプルS24連打を永遠に撃てる', '陰/だ属性でキハチらと別軸の新規アタッカー'],
   'negative_points': ['アタッカー軸はバフが若干少なめ', '威力はキハチのクワトロに対しトリプルSどまり', '個人的に欲しいが必須ではない'],
 },
 'UCdH4Ijk0D4FFJFRYrUFNzDQ__uPzPiKXuhio.json': {
   'summary_3lines': 'アサシンボスの井戸3手100位編成を公開\nヴォルカノ＆ヴィクトール2体で攻略、残り3体は不動\n12/11時点で63位が狙える立ち回り',
   'key_topics': ['アサシンボスの井戸', '3手編成', '100位以内', 'ヴォルカノ軸', '神速陣'],
   'positive_points': ['3手で63位が狙える再現性のある編成', '難しい編成ではなく入れ替えで挑戦可能'],
   'negative_points': ['3手クリアが多くダメージ調整で上位争いになる'],
 },
 'UCv41cxF-vvrbJTjX3u4r2QQ__q2LQNgBy6d8.json': {
   'summary_3lines': '8周年制圧戦レイド鬼八厄の高速編成3種を解説\n弱点は斬突、剣技攻撃で防御弱化＋味方火力バフ\n1分48秒編成は運ゲーで記録再戦推奨',
   'key_topics': ['鬼八厄', '制圧戦レイド', '高速編成3種', '斬突弱点', '1000億報酬'],
   'positive_points': ['剣技攻撃で防御弱化＋味方全体に腕力知力バフが乗る', '報酬1000億を狙える成長判定40回'],
   'negative_points': ['1分48秒編成はかなりの運ゲーで記録再戦推奨'],
 },
 'UCNZslKXryDOOEZz7C5aW1TQ__Rq5WLRb5Ec0.json': {
   'summary_3lines': '8大ガチャを引くべき優先度でランキング\n1位エロール・2位コヨミは取るべき、どこでも活躍\nコーデリアやセルマは強いがボスを見てからでも可',
   'key_topics': ['8大ガチャランキング', 'エロール1位', 'コヨミ2位', 'セルマ/キッカ', 'ジニー評価'],
   'positive_points': ['エロールはどこでも入る万能で運営に愛される暦と強力', 'コヨミは軽減90%超＋高火力で短期決戦と差別化', 'キッカは継承技が全部強く文句なしの当たり枠', 'セルマは証券継承でデバフ量と火力が高く使いやすい'],
   'negative_points': ['ジニーは式が高すぎ捨てデバフのみでライバルに劣る', '白銀は継承完全体がないと中途半端な火力', 'コーデリアは全体消費BP増加が重く暦前提', 'リラは7回行動の敷居が高く評価を上げづらい'],
 },
 'UCBC_Fpd3wW-2kjYXVbQJ2hQ__BVjqI1fUAb0.json': {
   'summary_3lines': '新レイドボス登場、ダブルガチャと制圧戦を生配信で周回\n火力不足に苦戦しつつ視聴者と編成を試行錯誤\nボルカノ不在だと1000億は厳しそうと実感',
   'key_topics': ['新レイドボス', '制圧戦周回', 'ダブルガチャ', '火力不足', '育成枠周回'],
   'positive_points': ['周回は楽しく育成枠を回せるのが良い', '暦読みは能力吸収でカンストが早い'],
   'negative_points': ['火力が足りずボルカノ不在だと1000億がきつい', 'すり抜けが続きガチャが渋いと愚痴'],
 },
 'UCBC_Fpd3wW-2kjYXVbQJ2hQ__mvIsh2lSWoo.json': {
   'summary_3lines': '新レイドボスを生配信で周回し2分台編成を模索\nHPが高くダメージが通らず配置順を試行錯誤\n防具練磨の重要性を再認識、完走まで2日はかかりそう',
   'key_topics': ['新レイドボス', 'レイド周回', '編成配置順', '防具練磨', 'ボスHP高い'],
   'positive_points': ['練磨をしっかりやれば周回が安定すると実感', 'アセルスより今回のキハチの方が周回しやすい'],
   'negative_points': ['ボスのHPが高くダメージが通りにくい', '火力が足りず完走まで2日はかかりそう'],
 },
}

for fn, up in S.items():
    path = D + fn
    with open(path, encoding='utf-8') as fp:
        d = json.load(fp)
    d['summary_3lines'] = up['summary_3lines']
    d['key_topics'] = up['key_topics']
    d['positive_points'] = up['positive_points']
    d['negative_points'] = up['negative_points']
    d['summarized_at'] = NOW
    with open(path, 'w', encoding='utf-8') as fp:
        json.dump(d, fp, ensure_ascii=False, indent=2)
    print('updated', fn)

print('DONE', len(S), 'files at', NOW)
