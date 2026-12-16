import csv
import io
import json
from datetime import datetime
import streamlit as st
import streamlit.components.v1 as components

try:
    from streamlit_js_eval import streamlit_js_eval
except ImportError:
    streamlit_js_eval = None

st.set_page_config(
    page_title="生活支援技術｜サーカディアンリズム ワーク",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ==============================================================================
# 強制ライトモード & 全漢字ルビ対応 高コントラストCSS
# ==============================================================================
st.markdown(
    """
    <style>
    :root {
        color-scheme: light !important;
    }
    html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
        background-color: #FFFFFF !important;
        color: #1A1A1A !important;
        font-family: "Hiragino Kaku Gothic ProN", "Yu Gothic", "Meiryo", sans-serif !important;
    }
    .block-container {
        padding-top: 1.2rem !important;
        padding-bottom: 3rem !important;
        max-width: 720px !important;
    }
    ruby {
        ruby-position: over;
    }
    rt {
        font-size: 0.62em;
        color: #333333;
        font-weight: 400;
    }
    .app-header {
        background-color: #1B4F72;
        color: #FFFFFF !important;
        padding: 18px 20px;
        border-radius: 8px;
        border-bottom: 4px solid #D68910;
        margin-bottom: 12px;
    }
    .app-header h1 {
        margin: 0 0 6px 0;
        font-size: 1.35rem;
        line-height: 2.0;
        color: #FFFFFF !important;
    }
    .app-header h1 rt {
        color: #EBF5FB !important;
    }
    .app-header .sub {
        font-size: 0.92rem;
        line-height: 1.8;
        color: #D6EAF8 !important;
    }
    .app-header .sub rt {
        color: #D6EAF8 !important;
    }
    .notice-bar {
        background-color: #F4F6F7;
        border: 1px solid #BDC3C7;
        border-left: 4px solid #1B4F72;
        padding: 8px 12px;
        border-radius: 4px;
        font-size: 0.85rem;
        line-height: 1.9;
        color: #1A1A1A !important;
        margin-bottom: 14px;
    }
    .part-title {
        background-color: #EBF5FB;
        border-left: 5px solid #1B4F72;
        color: #1B4F72 !important;
        padding: 8px 12px;
        font-size: 1.12rem;
        font-weight: 700;
        line-height: 2.0;
        border-radius: 4px;
        margin: 22px 0 10px 0;
    }
    .sec-label {
        font-size: 0.98rem;
        font-weight: 700;
        color: #1A1A1A !important;
        line-height: 2.0;
        margin: 10px 0 4px 0;
    }
    .sub-label {
        font-size: 0.92rem;
        font-weight: 600;
        color: #2C3E50 !important;
        line-height: 2.0;
        margin: 8px 0 2px 0;
    }
    .case-box {
        background-color: #F8FAFC;
        border: 1.5px solid #2E86C1;
        border-radius: 6px;
        padding: 14px 16px;
        line-height: 2.1;
        font-size: 0.96rem;
        color: #1A1A1A !important;
        margin-bottom: 10px;
    }
    .hint-box {
        background-color: #FEF9E7;
        border: 1px solid #D68910;
        border-radius: 6px;
        padding: 10px 14px;
        font-size: 0.9rem;
        line-height: 2.0;
        color: #1A1A1A !important;
        margin-bottom: 12px;
    }
    .time-badge {
        display: inline-block;
        background-color: #1B4F72;
        color: #FFFFFF !important;
        padding: 4px 12px;
        border-radius: 4px;
        font-weight: 700;
        font-size: 0.95rem;
        line-height: 1.9;
        margin-top: 14px;
        margin-bottom: 4px;
    }
    .time-badge rt {
        color: #EBF5FB !important;
    }
    .quiz-card {
        background-color: #FFFFFF;
        border: 1px solid #BDC3C7;
        border-radius: 6px;
        padding: 12px 14px;
        margin-top: 10px;
        margin-bottom: 6px;
        line-height: 2.1;
        font-size: 0.95rem;
        color: #1A1A1A !important;
    }
    .exp-box {
        background-color: #F4F8FB;
        border-left: 4px solid #148F77;
        padding: 10px 14px;
        margin: 6px 0;
        line-height: 2.0;
        font-size: 0.9rem;
        color: #1A1A1A !important;
    }
    .warn-box {
        background-color: #FDEDEC;
        border: 1.5px solid #B03A2E;
        border-radius: 6px;
        padding: 10px 14px;
        line-height: 2.0;
        font-size: 0.92rem;
        font-weight: 700;
        color: #78281F !important;
        margin: 10px 0;
    }
    .vocab-table {
        width: 100%;
        border-collapse: collapse;
        font-size: 0.88rem;
        line-height: 2.0;
    }
    .vocab-table td {
        border: 1px solid #D5DBDB;
        padding: 6px 8px;
        vertical-align: top;
        color: #1A1A1A !important;
        background-color: #FFFFFF !important;
    }
    .vocab-table td.v-term {
        width: 38%;
        font-weight: 700;
        background-color: #F4F8FB !important;
        color: #1B4F72 !important;
    }
    .stTextInput input, .stTextArea textarea, .stSelectbox div[data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        color: #1A1A1A !important;
        border: 1.5px solid #7F8C8D !important;
    }
    .stRadio label, .stRadio div[role="radiogroup"] label p {
        color: #1A1A1A !important;
        font-size: 0.95rem !important;
    }
    .stButton > button, .stDownloadButton > button, .stLinkButton > a {
        background-color: #1B4F72 !important;
        color: #FFFFFF !important;
        border: 1px solid #153A54 !important;
        font-weight: 700 !important;
        width: 100%;
    }
    .stButton > button:hover, .stDownloadButton > button:hover, .stLinkButton > a:hover {
        background-color: #153A54 !important;
        color: #FFFFFF !important;
    }
    div[data-testid="stExpander"] {
        background-color: #FFFFFF !important;
        border: 1px solid #BDC3C7 !important;
        border-radius: 6px !important;
    }
    div[data-testid="stExpander"] summary p {
        color: #1B4F72 !important;
        font-weight: 700 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# ルビ付きテキスト定義
# ==============================================================================
R = {'title': 'サーカディアンリズムを<ruby>整<rt>ととの</rt></ruby>える<ruby>生活支援<rt>せいかつしえん</rt></ruby>', 'subtitle': '<ruby>生活支援技術<rt>せいかつしえんぎじゅつ</rt></ruby>｜<ruby>活動<rt>かつどう</rt></ruby>と<ruby>休息<rt>きゅうそく</rt></ruby>・<ruby>睡眠<rt>すいみん</rt></ruby>の<ruby>介護<rt>かいご</rt></ruby>', 'dark_warn': '■ <ruby>画面<rt>がめん</rt></ruby>が<ruby>見<rt>み</rt></ruby>にくいときは、スマホのダークモードをオフにしてください。',
    'autosave_note': '■ <ruby>入力<rt>にゅうりょく</rt></ruby>した<ruby>内容<rt>ないよう</rt></ruby>はこのブラウザに<ruby>自動保存<rt>じどうほぞん</rt></ruby>されます（<ruby>画面<rt>がめん</rt></ruby>を<ruby>閉<rt>と</rt></ruby>じても<ruby>再<rt>ふたた</rt></ruby>び<ruby>開<rt>ひら</rt></ruby>くと<ruby>復元<rt>ふくげん</rt></ruby>されます）。', 'sec_info': '■ <ruby>基本情報<rt>きほんじょうほう</rt></ruby>（<ruby>必須<rt>ひっす</rt></ruby>）', 'lbl_class': 'クラス（<ruby>必須<rt>ひっす</rt></ruby>）', 'lbl_sid': '<ruby>学籍番号<rt>がくせきばんごう</rt></ruby>（<ruby>必須<rt>ひっす</rt></ruby>）', 'lbl_nick': 'ニックネーム（<ruby>必須<rt>ひっす</rt></ruby>）', 'lbl_group': 'グループ', 'part1': 'Part 1：<ruby>事例<rt>じれい</rt></ruby>の<ruby>確認<rt>かくにん</rt></ruby>', 'case_head': '■ <ruby>事例<rt>じれい</rt></ruby>：Aさん（84<ruby>歳<rt>さい</rt></ruby>・<ruby>女性<rt>じょせい</rt></ruby>・<ruby>軽度<rt>けいど</rt></ruby>の<ruby>認知症<rt>にんちしょう</rt></ruby>）', 'case_body': '<ruby>特別養護老人<rt>とくべつようごろうじん</rt></ruby>ホームに<ruby>入所中<rt>にゅうしょちゅう</rt></ruby>。<ruby>最近<rt>さいきん</rt></ruby>、<ruby>日中<rt>にっちゅう</rt></ruby>はリビングのいすに<ruby>座<rt>すわ</rt></ruby>ったまま<ruby>眠<rt>ねむ</rt></ruby>っている（<ruby>傾眠<rt>けいみん</rt></ruby>）ことが<ruby>増<rt>ふ</rt></ruby>えた。<ruby>昼食<rt>ちゅうしょく</rt></ruby>のあとも、ベッドで2<ruby>時間<rt>じかん</rt></ruby>ほど<ruby>昼寝<rt>ひるね</rt></ruby>をしている。<ruby>一方<rt>いっぽう</rt></ruby>、<ruby>夜中<rt>よなか</rt></ruby>の2<ruby>時<rt>じ</rt></ruby>ごろになると<ruby>目<rt>め</rt></ruby>が<ruby>覚<rt>さ</rt></ruby>め、「<ruby>家<rt>いえ</rt></ruby>に<ruby>帰<rt>かえ</rt></ruby>る」と<ruby>言<rt>い</rt></ruby>って<ruby>廊下<rt>ろうか</rt></ruby>を<ruby>歩<rt>ある</rt></ruby>き<ruby>回<rt>まわ</rt></ruby>る（<ruby>徘徊<rt>はいかい</rt></ruby>）ことがある。そのため、<ruby>翌朝<rt>よくあさ</rt></ruby>は<ruby>眠<rt>ねむ</rt></ruby>くて<ruby>起<rt>お</rt></ruby>きられず、<ruby>朝食<rt>ちょうしょく</rt></ruby>をあまり<ruby>食<rt>た</rt></ruby>べられない<ruby>日<rt>ひ</rt></ruby>が<ruby>続<rt>つづ</rt></ruby>いている。', 'hint': '【ヒント：4つの<ruby>視点<rt>してん</rt></ruby>】 ①<ruby>光<rt>ひかり</rt></ruby>\u3000②<ruby>食事<rt>しょくじ</rt></ruby>・<ruby>水分<rt>すいぶん</rt></ruby>\u3000③<ruby>活動<rt>かつどう</rt></ruby>・<ruby>運動<rt>うんどう</rt></ruby>\u3000④<ruby>環境<rt>かんきょう</rt></ruby>（<ruby>音<rt>おと</rt></ruby>・<ruby>温度<rt>おんど</rt></ruby>・<ruby>照明<rt>しょうめい</rt></ruby>）', 'part2': 'Part 2：1<ruby>日<rt>にち</rt></ruby>の<ruby>生活支援<rt>せいかつしえん</rt></ruby>プラン', 'part2_desc': 'Aさんの「<ruby>日中<rt>にっちゅう</rt></ruby>の<ruby>活動<rt>かつどう</rt></ruby>」と「<ruby>夜間<rt>やかん</rt></ruby>の<ruby>休息<rt>きゅうそく</rt></ruby>」のリズムを<ruby>整<rt>ととの</rt></ruby>えるために、4つの<ruby>時間帯<rt>じかんたい</rt></ruby>ごとに<ruby>具体的<rt>ぐたいてき</rt></ruby>な<ruby>支援<rt>しえん</rt></ruby>（2つ<ruby>以上<rt>いじょう</rt></ruby>）と、その<ruby>理由<rt>りゆう</rt></ruby>（<ruby>根拠<rt>こんきょ</rt></ruby>）を<ruby>入力<rt>にゅうりょく</rt></ruby>しましょう。', 't_morning': '① <ruby>朝<rt>あさ</rt></ruby>（<ruby>起床<rt>きしょう</rt></ruby>〜<ruby>午前<rt>ごぜん</rt></ruby>）', 't_noon': '② <ruby>昼<rt>ひる</rt></ruby>（<ruby>昼食<rt>ちゅうしょく</rt></ruby>〜15<ruby>時<rt>じ</rt></ruby>）', 't_evening': '③ <ruby>夕方<rt>ゆうがた</rt></ruby>（15<ruby>時<rt>じ</rt></ruby>〜<ruby>夕食<rt>ゆうしょく</rt></ruby>）', 't_night': '④ <ruby>夜<rt>よる</rt></ruby>（<ruby>就寝前<rt>しゅうしんまえ</rt></ruby>〜<ruby>夜間<rt>やかん</rt></ruby>）', 'lbl_care': '<ruby>具体的<rt>ぐたいてき</rt></ruby>な<ruby>介護支援<rt>かいごしえん</rt></ruby>（2つ<ruby>以上<rt>いじょう</rt></ruby>）', 'lbl_reason': 'なぜそれを<ruby>行<rt>おこな</rt></ruby>うのか（<ruby>根拠<rt>こんきょ</rt></ruby>）', 'lbl_best': '■ <ruby>一番大切<rt>いちばんたいせつ</rt></ruby>だと<ruby>思<rt>おも</rt></ruby>った<ruby>支援<rt>しえん</rt></ruby>と<ruby>理由<rt>りゆう</rt></ruby>', 'part3': 'Part 3：<ruby>確認小<rt>かくにんしょう</rt></ruby>テスト（<ruby>全<rt>ぜん</rt></ruby>5<ruby>問<rt>もん</rt></ruby>）', 'q1_3_inst': '【<ruby>問<rt>とい</rt></ruby>1〜3】<ruby>正<rt>ただ</rt></ruby>しいものに「○」、<ruby>誤<rt>あやま</rt></ruby>っているものに「×」を<ruby>選<rt>えら</rt></ruby>びなさい。', 'q1': '<ruby>問<rt>とい</rt></ruby>1. <ruby>人間<rt>にんげん</rt></ruby>のサーカディアンリズム（<ruby>概日<rt>がいじつ</rt></ruby>リズム）は、<ruby>朝<rt>あさ</rt></ruby>に<ruby>太陽<rt>たいよう</rt></ruby>の<ruby>光<rt>ひかり</rt></ruby>を<ruby>浴<rt>あ</rt></ruby>びることでリセットされる。', 'q2': '<ruby>問<rt>とい</rt></ruby>2. <ruby>高齢者<rt>こうれいしゃ</rt></ruby>は<ruby>加齢<rt>かれい</rt></ruby>にともない、<ruby>深<rt>ふか</rt></ruby>い<ruby>睡眠<rt>すいみん</rt></ruby>が<ruby>増<rt>ふ</rt></ruby>え、<ruby>夜中<rt>よなか</rt></ruby>に<ruby>目<rt>め</rt></ruby>が<ruby>覚<rt>さ</rt></ruby>めにくくなる。', 'q3': '<ruby>問<rt>とい</rt></ruby>3. <ruby>夜<rt>よる</rt></ruby>ぐっすり<ruby>眠<rt>ねむ</rt></ruby>るためには、<ruby>夕方<rt>ゆうがた</rt></ruby>17<ruby>時<rt>じ</rt></ruby>ごろに1<ruby>時間<rt>じかん</rt></ruby>ほど<ruby>昼寝<rt>ひるね</rt></ruby>をするのが<ruby>効果的<rt>こうかてき</rt></ruby>である。', 'q4': '【<ruby>問<rt>とい</rt></ruby>4】<ruby>睡眠<rt>すいみん</rt></ruby>を<ruby>促<rt>うなが</rt></ruby>すホルモンとして、<ruby>最<rt>もっと</rt></ruby>も<ruby>適切<rt>てきせつ</rt></ruby>なものを1つ<ruby>選<rt>えら</rt></ruby>びなさい。', 'q4_opts': '1. インスリン\u3000／\u30002. メラトニン\u3000／\u30003. アドレナリン\u3000／\u30004. コルチゾール\u3000／\u30005. ガストリン', 'q5': '【<ruby>問<rt>とい</rt></ruby>5】<ruby>概日<rt>がいじつ</rt></ruby>リズム<ruby>睡眠障害<rt>すいみんしょうがい</rt></ruby>に<ruby>関<rt>かん</rt></ruby>する<ruby>記述<rt>きじゅつ</rt></ruby>として、<ruby>最<rt>もっと</rt></ruby>も<ruby>適切<rt>てきせつ</rt></ruby>なものを1つ<ruby>選<rt>えら</rt></ruby>びなさい。', 'q5_opts': '1. <ruby>睡眠中<rt>すいみんちゅう</rt></ruby>に<ruby>呼吸<rt>こきゅう</rt></ruby>が<ruby>何度<rt>なんど</rt></ruby>も<ruby>止<rt>と</rt></ruby>まる。<br>2. <ruby>睡眠中<rt>すいみんちゅう</rt></ruby>に<ruby>大声<rt>おおごえ</rt></ruby>を<ruby>出<rt>だ</rt></ruby>したり、<ruby>手足<rt>てあし</rt></ruby>を<ruby>激<rt>はげ</rt></ruby>しく<ruby>動<rt>うご</rt></ruby>かしたりする。<br>3. <ruby>夕方<rt>ゆうがた</rt></ruby>に<ruby>強<rt>つよ</rt></ruby>い<ruby>眠気<rt>ねむけ</rt></ruby>を<ruby>感<rt>かん</rt></ruby>じて<ruby>就寝<rt>しゅうしん</rt></ruby>し、<ruby>深夜<rt>しんや</rt></ruby>に<ruby>目<rt>め</rt></ruby>が<ruby>覚<rt>さ</rt></ruby>めてしまう。<br>4. <ruby>夕方<rt>ゆうがた</rt></ruby>から<ruby>夜<rt>よる</rt></ruby>にかけて、<ruby>脚<rt>あし</rt></ruby>の<ruby>中<rt>なか</rt></ruby>を<ruby>虫<rt>むし</rt></ruby>がはうような<ruby>不快感<rt>ふかいかん</rt></ruby>がある。<br>5. <ruby>睡眠中<rt>すいみんちゅう</rt></ruby>に<ruby>下肢<rt>かし</rt></ruby>が<ruby>勝手<rt>かって</rt></ruby>にピクピクと<ruby>動<rt>うご</rt></ruby>いてしまう。', 'exp1': '<ruby>問<rt>とい</rt></ruby>1（<ruby>正解<rt>せいかい</rt></ruby>：○）：<ruby>朝<rt>あさ</rt></ruby>の<ruby>光<rt>ひかり</rt></ruby>が<ruby>網膜<rt>もうまく</rt></ruby>から<ruby>視交叉上核<rt>しこうさじょうかく</rt></ruby>に<ruby>伝<rt>つた</rt></ruby>わり、<ruby>体内時計<rt>たいないどけい</rt></ruby>が24<ruby>時間<rt>じかん</rt></ruby>にリセットされます。', 'exp2': '<ruby>問<rt>とい</rt></ruby>2（<ruby>正解<rt>せいかい</rt></ruby>：×）：<ruby>加齢<rt>かれい</rt></ruby>にともない<ruby>深<rt>ふか</rt></ruby>い<ruby>睡眠<rt>すいみん</rt></ruby>は<ruby>減<rt>へ</rt></ruby>り、<ruby>中途覚醒<rt>ちゅうとかくせい</rt></ruby>や<ruby>早朝覚醒<rt>そうちょうかくせい</rt></ruby>が<ruby>増<rt>ふ</rt></ruby>えます。', 'exp3': '<ruby>問<rt>とい</rt></ruby>3（<ruby>正解<rt>せいかい</rt></ruby>：×）：<ruby>昼寝<rt>ひるね</rt></ruby>は15<ruby>時<rt>じ</rt></ruby>までに30<ruby>分以内<rt>ふんいない</rt></ruby>が<ruby>望<rt>のぞ</rt></ruby>ましく、<ruby>夕方<rt>ゆうがた</rt></ruby>の<ruby>長<rt>なが</rt></ruby>い<ruby>昼寝<rt>ひるね</rt></ruby>は<ruby>夜<rt>よる</rt></ruby>の<ruby>入眠<rt>にゅうみん</rt></ruby>を<ruby>妨<rt>さまた</rt></ruby>げます。', 'exp4': '<ruby>問<rt>とい</rt></ruby>4（<ruby>正解<rt>せいかい</rt></ruby>：2 メラトニン）：<ruby>朝<rt>あさ</rt></ruby>の<ruby>光<rt>ひかり</rt></ruby>を<ruby>浴<rt>あ</rt></ruby>びてから<ruby>約<rt>やく</rt></ruby>14〜16<ruby>時間後<rt>じかんご</rt></ruby>に<ruby>分泌<rt>ぶんぴつ</rt></ruby>が<ruby>高<rt>たか</rt></ruby>まり、<ruby>自然<rt>しぜん</rt></ruby>な<ruby>眠気<rt>ねむけ</rt></ruby>をつくります。', 'exp5': '<ruby>問<rt>とい</rt></ruby>5（<ruby>正解<rt>せいかい</rt></ruby>：3）：<ruby>体内時計<rt>たいないどけい</rt></ruby>のずれによる<ruby>睡眠<rt>すいみん</rt></ruby>・<ruby>覚醒時間帯<rt>かくせいじかんたい</rt></ruby>の<ruby>異常<rt>いじょう</rt></ruby>です（1＝<ruby>睡眠時無呼吸症候群<rt>すいみんじむこきゅうしょうこうぐん</rt></ruby>、2＝レム<ruby>睡眠行動障害<rt>すいみんこうどうしょうがい</rt></ruby>、4＝レストレスレッグス<ruby>症候群<rt>しょうこうぐん</rt></ruby>、5＝<ruby>周期性四肢運動障害<rt>しゅうきせいししうんどうしょうがい</rt></ruby>）。', 'part4': 'Part 4：<ruby>振<rt>ふ</rt></ruby>り<ruby>返<rt>かえ</rt></ruby>り・<ruby>提出<rt>ていしゅつ</rt></ruby>', 'ref1': '1. <ruby>今日<rt>きょう</rt></ruby>の<ruby>授業<rt>じゅぎょう</rt></ruby>の<ruby>理解度<rt>りかいど</rt></ruby>を<ruby>選<rt>えら</rt></ruby>んでください。', 'ref2': '2. <ruby>今日<rt>きょう</rt></ruby>の<ruby>授業<rt>じゅぎょう</rt></ruby>で<ruby>一番印象<rt>いちばんいんしょう</rt></ruby>に<ruby>残<rt>のこ</rt></ruby>ったこと・<ruby>新<rt>あたら</rt></ruby>しく<ruby>知<rt>し</rt></ruby>ったことは<ruby>何<rt>なん</rt></ruby>ですか？', 'ref3': '3. <ruby>介護実習<rt>かいごじっしゅう</rt></ruby>や<ruby>現場<rt>げんば</rt></ruby>で、<ruby>利用者<rt>りようしゃ</rt></ruby>の「<ruby>活動<rt>かつどう</rt></ruby>と<ruby>休息<rt>きゅうそく</rt></ruby>」を<ruby>支援<rt>しえん</rt></ruby>するときに<ruby>意識<rt>いしき</rt></ruby>したいことを1つ<ruby>書<rt>か</rt></ruby>いてください。', 'submit_title': '■ <ruby>回答<rt>かいとう</rt></ruby>の<ruby>保存<rt>ほぞん</rt></ruby>と<ruby>提出<rt>ていしゅつ</rt></ruby>', 'submit_note': '1. <ruby>下<rt>した</rt></ruby>のボタンからファイル（TXT<ruby>推奨<rt>すいしょう</rt></ruby> または CSV）を<ruby>保存<rt>ほぞん</rt></ruby>してください。<br>2. <ruby>保存<rt>ほぞん</rt></ruby>したファイルを Google Classroom の<ruby>課題<rt>かだい</rt></ruby>に<ruby>添付<rt>てんぷ</rt></ruby>して<ruby>提出<rt>ていしゅつ</rt></ruby>してください。', 'err_missing': '■ <ruby>未入力<rt>みにゅうりょく</rt></ruby>の<ruby>必須項目<rt>ひっすこうもく</rt></ruby>があります：<ruby>基本情報<rt>きほんじょうほう</rt></ruby>の「クラス」「<ruby>学籍番号<rt>がくせきばんごう</rt></ruby>」「ニックネーム」をすべて<ruby>入力<rt>にゅうりょく</rt></ruby>してください。', 'share_note': '※ iPhone（Safari）でファイルがうまく<ruby>保存<rt>ほぞん</rt></ruby>できない<ruby>場合<rt>ばあい</rt></ruby>は、<ruby>下<rt>した</rt></ruby>の「iPhone・スマホ<ruby>共有<rt>きょうゆう</rt></ruby>ボタン」から「ファイルに<ruby>保存<rt>ほぞん</rt></ruby>」を<ruby>選<rt>えら</rt></ruby>んでください。'}
VOCAB_ROWS = "<tr><td class='v-term'>サーカディアンリズム（<ruby>概日<rt>がいじつ</rt></ruby>リズム）</td><td class='v-desc'><ruby>約<rt>やく</rt></ruby>24<ruby>時間<rt>じかん</rt></ruby>の<ruby>体内時計<rt>たいないどけい</rt></ruby>。<ruby>朝<rt>あさ</rt></ruby>の<ruby>光<rt>ひかり</rt></ruby>と<ruby>食事<rt>しょくじ</rt></ruby>でリセットする。</td></tr><tr><td class='v-term'><ruby>視交叉上核<rt>しこうさじょうかく</rt></ruby></td><td class='v-desc'><ruby>脳<rt>のう</rt></ruby>にあり、<ruby>体内時計<rt>たいないどけい</rt></ruby>をコントロールする<ruby>場所<rt>ばしょ</rt></ruby>。</td></tr><tr><td class='v-term'>セロトニン</td><td class='v-desc'><ruby>日中<rt>にっちゅう</rt></ruby>の<ruby>活動<rt>かつどう</rt></ruby>や<ruby>気持<rt>きも</rt></ruby>ちの<ruby>安定<rt>あんてい</rt></ruby>にかかわる<ruby>物質<rt>ぶっしつ</rt></ruby>。<ruby>朝<rt>あさ</rt></ruby>の<ruby>光<rt>ひかり</rt></ruby>で<ruby>増<rt>ふ</rt></ruby>える。</td></tr><tr><td class='v-term'>メラトニン</td><td class='v-desc'><ruby>夜<rt>よる</rt></ruby>に<ruby>出<rt>で</rt></ruby>て<ruby>自然<rt>しぜん</rt></ruby>な<ruby>眠気<rt>ねむけ</rt></ruby>をつくるホルモン。</td></tr><tr><td class='v-term'><ruby>交感神経<rt>こうかんしんけい</rt></ruby>／<ruby>副交感神経<rt>ふくこうかんしんけい</rt></ruby></td><td class='v-desc'><ruby>昼<rt>ひる</rt></ruby>の「<ruby>活動<rt>かつどう</rt></ruby>モード」と<ruby>夜<rt>よる</rt></ruby>の「リラックスモード」を<ruby>切<rt>き</rt></ruby>りかえる<ruby>神経<rt>しんけい</rt></ruby>。</td></tr><tr><td class='v-term'><ruby>深部体温<rt>しんぶたいおん</rt></ruby></td><td class='v-desc'>からだの<ruby>奥<rt>おく</rt></ruby>の<ruby>温度<rt>おんど</rt></ruby>。<ruby>下<rt>さ</rt></ruby>がるときに<ruby>眠気<rt>ねむけ</rt></ruby>が<ruby>起<rt>お</rt></ruby>きる。</td></tr><tr><td class='v-term'><ruby>睡眠圧<rt>すいみんあつ</rt></ruby></td><td class='v-desc'><ruby>日中<rt>にっちゅう</rt></ruby>に<ruby>活動<rt>かつどう</rt></ruby>するほどたまる「<ruby>眠<rt>ねむ</rt></ruby>りたい<ruby>力<rt>ちから</rt></ruby>」。</td></tr><tr><td class='v-term'><ruby>睡眠相前進<rt>すいみんそうぜんしん</rt></ruby></td><td class='v-desc'><ruby>高齢者<rt>こうれいしゃ</rt></ruby>に<ruby>多<rt>おお</rt></ruby>い「<ruby>早寝早起<rt>はやねはやお</rt></ruby>き」の<ruby>変化<rt>へんか</rt></ruby>。</td></tr><tr><td class='v-term'><ruby>中途覚醒<rt>ちゅうとかくせい</rt></ruby>／<ruby>早朝覚醒<rt>そうちょうかくせい</rt></ruby></td><td class='v-desc'><ruby>夜中<rt>よなか</rt></ruby>や<ruby>朝早<rt>あさはや</rt></ruby>くに<ruby>目<rt>め</rt></ruby>が<ruby>覚<rt>さ</rt></ruby>めてしまうこと。</td></tr><tr><td class='v-term'><ruby>傾眠<rt>けいみん</rt></ruby></td><td class='v-desc'><ruby>日中<rt>にっちゅう</rt></ruby>、うとうとと<ruby>眠<rt>ねむ</rt></ruby>っている<ruby>状態<rt>じょうたい</rt></ruby>。</td></tr><tr><td class='v-term'><ruby>夜間<rt>やかん</rt></ruby>せん<ruby>妄<rt>もう</rt></ruby></td><td class='v-desc'><ruby>夜<rt>よる</rt></ruby>に<ruby>急<rt>きゅう</rt></ruby>に<ruby>混乱<rt>こんらん</rt></ruby>したり<ruby>興奮<rt>こうふん</rt></ruby>したりする<ruby>状態<rt>じょうたい</rt></ruby>。</td></tr><tr><td class='v-term'><ruby>離床<rt>りしょう</rt></ruby>／<ruby>日光浴<rt>にっこうよく</rt></ruby></td><td class='v-desc'><ruby>朝<rt>あさ</rt></ruby>ベッドから<ruby>起<rt>お</rt></ruby>きること／<ruby>太陽<rt>たいよう</rt></ruby>の<ruby>光<rt>ひかり</rt></ruby>を<ruby>浴<rt>あ</rt></ruby>びること。</td></tr><tr><td class='v-term'><ruby>足浴<rt>そくよく</rt></ruby>／<ruby>睡眠衛生<rt>すいみんえいせい</rt></ruby></td><td class='v-desc'>お<ruby>湯<rt>ゆ</rt></ruby>に<ruby>足<rt>あし</rt></ruby>をつけて<ruby>温<rt>あたた</rt></ruby>めるケア／よい<ruby>睡眠<rt>すいみん</rt></ruby>のための<ruby>環境<rt>かんきょう</rt></ruby>づくり。</td></tr>"

DEFAULTS = {
    "student_class": None,
    "student_id": "",
    "nickname": "",
    "group_name": "個人ワーク",
    "m_care": "", "m_reason": "",
    "n_care": "", "n_reason": "",
    "e_care": "", "e_reason": "",
    "ni_care": "", "ni_reason": "",
    "best_care": "",
    "q1": None, "q2": None, "q3": None, "q4": None, "q5": None,
    "graded": False,
    "ref_level": None,
    "ref_impr": "",
    "ref_action": "",
}
STORAGE_KEY = "circadian_rhythm_work_v1"
PERSIST_KEYS = list(DEFAULTS.keys())
VALID_OPTIONS = {
    "student_class": {None, "26A", "26B", "27A", "27B"},
    "group_name": {"個人ワーク", "1班", "2班", "3班", "4班", "5班", "6班"},
    "q1": {None, "○", "×"},
    "q2": {None, "○", "×"},
    "q3": {None, "○", "×"},
    "q4": {None, "1", "2", "3", "4", "5"},
    "q5": {None, "1", "2", "3", "4", "5"},
    "ref_level": {None, "よくわかった", "だいたいわかった", "少し難しかった", "わからなかった"},
}

for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

if "_ls_loaded" not in st.session_state:
    st.session_state["_ls_loaded"] = False
if "_last_saved_json" not in st.session_state:
    st.session_state["_last_saved_json"] = ""
if "_save_seq" not in st.session_state:
    st.session_state["_save_seq"] = 0
if "_need_ls_clear" not in st.session_state:
    st.session_state["_need_ls_clear"] = False
if "_clear_seq" not in st.session_state:
    st.session_state["_clear_seq"] = 0

# 初回ロード時のみブラウザの localStorage から入力内容を復元（ウィジェット生成前に実行）
if streamlit_js_eval is not None and not st.session_state["_ls_loaded"]:
    ls_read_js = (
        f"(() => {{ try {{ return localStorage.getItem({json.dumps(STORAGE_KEY)}) || ''; }}"
        " catch(e) { return ''; } })()"
    )
    ls_raw = streamlit_js_eval(js_expressions=ls_read_js, key="ls_load_once")
    if ls_raw is not None:
        st.session_state["_ls_loaded"] = True
        if isinstance(ls_raw, str) and ls_raw.strip():
            try:
                saved = json.loads(ls_raw)
                if isinstance(saved, dict):
                    for k in PERSIST_KEYS:
                        if k not in saved:
                            continue
                        val = saved[k]
                        if k in VALID_OPTIONS:
                            if val in VALID_OPTIONS[k]:
                                st.session_state[k] = val
                        elif k == "graded":
                            if isinstance(val, bool):
                                st.session_state[k] = val
                        else:
                            if isinstance(val, str):
                                st.session_state[k] = val
            except Exception:
                pass
        st.session_state["_last_saved_json"] = json.dumps(
            {k: st.session_state[k] for k in PERSIST_KEYS},
            ensure_ascii=False,
        )

# ==============================================================================
# ヘッダー & ミニ単語帳
# ==============================================================================
st.markdown(
    f"""
    <div class="app-header">
        <h1>{R["title"]}</h1>
        <div class="sub">{R["subtitle"]}</div>
    </div>
    <div class="notice-bar">{R["dark_warn"]}<br>{R["autosave_note"]}</div>
    """,
    unsafe_allow_html=True,
)

with st.expander("■ 専門用語 ミニ単語帳（タップして開く／とじる）", expanded=False):
    st.markdown(
        f'<table class="vocab-table">{VOCAB_ROWS}</table>',
        unsafe_allow_html=True,
    )

# ==============================================================================
# 基本情報入力
# ==============================================================================
st.markdown(f'<div class="part-title">{R["sec_info"]}</div>', unsafe_allow_html=True)

st.markdown(f'<div class="sec-label">{R["lbl_class"]}</div>', unsafe_allow_html=True)
st.radio(
    "クラス",
    options=["26A", "26B", "27A", "27B"],
    index=None,
    horizontal=True,
    key="student_class",
    label_visibility="collapsed",
)

col_id, col_nick = st.columns(2)
with col_id:
    st.markdown(f'<div class="sec-label">{R["lbl_sid"]}</div>', unsafe_allow_html=True)
    st.text_input("学籍番号", placeholder="926xxxx", key="student_id", label_visibility="collapsed")
with col_nick:
    st.markdown(f'<div class="sec-label">{R["lbl_nick"]}</div>', unsafe_allow_html=True)
    st.text_input("ニックネーム", placeholder="タロウ", key="nickname", label_visibility="collapsed")

st.markdown(f'<div class="sec-label">{R["lbl_group"]}</div>', unsafe_allow_html=True)
st.selectbox(
    "グループ",
    options=["個人ワーク", "1班", "2班", "3班", "4班", "5班", "6班"],
    key="group_name",
    label_visibility="collapsed",
)

# ==============================================================================
# Part 1: 事例の確認
# ==============================================================================
st.markdown(f'<div class="part-title">{R["part1"]}</div>', unsafe_allow_html=True)
st.markdown(
    f"""
    <div class="case-box">
        <div style="font-weight:700; color:#1B4F72; margin-bottom:6px;">{R["case_head"]}</div>
        <div>{R["case_body"]}</div>
    </div>
    <div class="hint-box">{R["hint"]}</div>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# Part 2: 1日の生活支援プラン
# ==============================================================================
st.markdown(f'<div class="part-title">{R["part2"]}</div>', unsafe_allow_html=True)
st.markdown(f'<div style="line-height:2.0; font-size:0.94rem; margin-bottom:6px;">{R["part2_desc"]}</div>', unsafe_allow_html=True)

TIME_SLOTS = [
    ("t_morning", "m_care", "m_reason", "例：カーテンを開けて朝日を浴びる／決まった時間に朝食をとる", "例：朝の光と食事で体内時計をリセットするため"),
    ("t_noon", "n_care", "n_reason", "例：散歩やレクリエーションに参加する／昼寝は15時までに30分以内", "例：日中の活動で夜の睡眠圧を高めるため"),
    ("t_evening", "e_care", "e_reason", "例：入浴や足浴を行う／夕方以降のカフェインを控える", "例：深部体温を一時的に上げ、夜の自然な体温低下を促すため"),
    ("t_night", "ni_care", "ni_reason", "例：就寝前に照明を暗くする／排泄を済ませて安心できる声かけをする", "例：メラトニン分泌を促し、中途覚醒やせん妄を防ぐため"),
]

for title_key, care_key, reason_key, ph_care, ph_reason in TIME_SLOTS:
    st.markdown(f'<div class="time-badge">{R[title_key]}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="sub-label">{R["lbl_care"]}</div>', unsafe_allow_html=True)
    st.text_area(care_key, placeholder=ph_care, height=85, key=care_key, label_visibility="collapsed")
    st.markdown(f'<div class="sub-label">{R["lbl_reason"]}</div>', unsafe_allow_html=True)
    st.text_area(reason_key, placeholder=ph_reason, height=75, key=reason_key, label_visibility="collapsed")

st.markdown(f'<div class="sec-label">{R["lbl_best"]}</div>', unsafe_allow_html=True)
st.text_area("一番大切だと思った支援と理由", placeholder="一番大切だと思った支援と、その理由を入力してください", height=90, key="best_care", label_visibility="collapsed")

# ==============================================================================
# Part 3: 確認小テスト（全5問）
# ==============================================================================
st.markdown(f'<div class="part-title">{R["part3"]}</div>', unsafe_allow_html=True)
st.markdown(f'<div style="line-height:2.0; font-size:0.93rem; font-weight:700;">{R["q1_3_inst"]}</div>', unsafe_allow_html=True)

for qk in ["q1", "q2", "q3"]:
    st.markdown(f'<div class="quiz-card">{R[qk]}</div>', unsafe_allow_html=True)
    st.radio(qk, options=["○", "×"], index=None, horizontal=True, key=qk, label_visibility="collapsed")

st.markdown(
    f'<div class="quiz-card"><div><b>{R["q4"]}</b></div><div style="margin-top:6px;">{R["q4_opts"]}</div></div>',
    unsafe_allow_html=True,
)
st.radio("q4", options=["1", "2", "3", "4", "5"], index=None, horizontal=True, key="q4", label_visibility="collapsed")

st.markdown(
    f'<div class="quiz-card"><div><b>{R["q5"]}</b></div><div style="margin-top:6px;">{R["q5_opts"]}</div></div>',
    unsafe_allow_html=True,
)
st.radio("q5", options=["1", "2", "3", "4", "5"], index=None, horizontal=True, key="q5", label_visibility="collapsed")

ANSWERS = {"q1": "○", "q2": "×", "q3": "×", "q4": "2", "q5": "3"}

def calc_score():
    return sum(1 for k, ans in ANSWERS.items() if st.session_state.get(k) == ans)

if st.button("■ 小テストを採点する（答えと解説を見る）", key="btn_grade"):
    st.session_state["graded"] = True

if st.session_state["graded"]:
    score = calc_score()
    st.markdown(
        f'<div class="hint-box" style="font-weight:700; font-size:1.05rem;">■ <ruby>採点結果<rt>さいてんけっか</rt></ruby>：{score} / 5 <ruby>点<rt>てん</rt></ruby></div>',
        unsafe_allow_html=True,
    )
    for idx in range(1, 6):
        user_a = st.session_state.get(f"q{idx}") or "未回答"
        mark = "○ 正解" if user_a == ANSWERS[f"q{idx}"] else f"× 不正解（あなたの回答：{user_a}）"
        st.markdown(
            f'<div class="exp-box"><b>[{mark}]</b><br>{R[f"exp{idx}"]}</div>',
            unsafe_allow_html=True,
        )

# ==============================================================================
# Part 4: 振り返り・提出
# ==============================================================================
st.markdown(f'<div class="part-title">{R["part4"]}</div>', unsafe_allow_html=True)

st.markdown(f'<div class="sec-label">{R["ref1"]}</div>', unsafe_allow_html=True)
st.radio(
    "理解度",
    options=["よくわかった", "だいたいわかった", "少し難しかった", "わからなかった"],
    index=None,
    horizontal=True,
    key="ref_level",
    label_visibility="collapsed",
)

st.markdown(f'<div class="sec-label">{R["ref2"]}</div>', unsafe_allow_html=True)
st.text_area("印象に残ったこと", height=85, key="ref_impr", label_visibility="collapsed")

st.markdown(f'<div class="sec-label">{R["ref3"]}</div>', unsafe_allow_html=True)
st.text_area("実習や現場で意識したいこと", height=85, key="ref_action", label_visibility="collapsed")

# ==============================================================================
# 保存・提出セクション
# ==============================================================================
st.markdown(f'<div class="part-title">{R["submit_title"]}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="notice-bar">{R["submit_note"]}</div>', unsafe_allow_html=True)

cls_val = st.session_state["student_class"]
sid_val = st.session_state["student_id"].strip()
nick_val = st.session_state["nickname"].strip()
grp_val = st.session_state["group_name"]
is_valid = bool(cls_val and sid_val and nick_val)

if not is_valid:
    st.markdown(f'<div class="warn-box">{R["err_missing"]}</div>', unsafe_allow_html=True)
else:
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    safe_sid = "".join(c for c in sid_val if c.isalnum() or c in ("-", "_")) or "student"
    base_filename = f"{cls_val}_{safe_sid}_circadian_rhythm"
    score_val = calc_score()

    record_pairs = [
        ("提出日時", now_str),
        ("クラス", cls_val),
        ("学籍番号", sid_val),
        ("ニックネーム", nick_val),
        ("グループ", grp_val),
        ("朝（起床〜午前）具体的な介護支援", st.session_state["m_care"]),
        ("朝（起床〜午前）根拠", st.session_state["m_reason"]),
        ("昼（昼食〜15時）具体的な介護支援", st.session_state["n_care"]),
        ("昼（昼食〜15時）根拠", st.session_state["n_reason"]),
        ("夕方（15時〜夕食）具体的な介護支援", st.session_state["e_care"]),
        ("夕方（15時〜夕食）根拠", st.session_state["e_reason"]),
        ("夜（就寝前〜夜間）具体的な介護支援", st.session_state["ni_care"]),
        ("夜（就寝前〜夜間）根拠", st.session_state["ni_reason"]),
        ("一番大切だと思った支援と理由", st.session_state["best_care"]),
        ("確認小テスト 問1", st.session_state["q1"] or ""),
        ("確認小テスト 問2", st.session_state["q2"] or ""),
        ("確認小テスト 問3", st.session_state["q3"] or ""),
        ("確認小テスト 問4", st.session_state["q4"] or ""),
        ("確認小テスト 問5", st.session_state["q5"] or ""),
        ("確認小テスト 得点", f"{score_val}/5"),
        ("振り返り 理解度", st.session_state["ref_level"] or ""),
        ("振り返り 印象に残ったこと", st.session_state["ref_impr"]),
        ("振り返り 実習や現場で意識したいこと", st.session_state["ref_action"]),
    ]

    txt_lines = [
        "========================================",
        "生活支援技術：サーカディアンリズム ワーク提出",
        "========================================",
    ]
    for label, val in record_pairs:
        txt_lines.append(f"【{label}】\n{val}\n")
    txt_content = "\n".join(txt_lines)

    csv_buf = io.StringIO()
    writer = csv.writer(csv_buf)
    writer.writerow([k for k, _ in record_pairs])
    writer.writerow([v for _, v in record_pairs])
    csv_str = "\ufeff" + csv_buf.getvalue()
    csv_bytes = csv_str.encode("utf-8")

    col_d1, col_d2 = st.columns(2)
    with col_d1:
        st.download_button(
            label="■ TXTファイルで保存（推奨）",
            data=txt_content.encode("utf-8"),
            file_name=f"{base_filename}.txt",
            mime="text/plain",
        )
    with col_d2:
        st.download_button(
            label="■ CSVファイルで保存",
            data=csv_bytes,
            file_name=f"{base_filename}.csv",
            mime="text/csv",
        )

    # 提出用テキストをコピーする（貼付け提出用）
    copy_template = """
    <div style="font-family:sans-serif; margin-top:6px;">
      <button id="copySubmitBtn" style="width:100%; padding:11px 12px; background:#145A32; color:#FFFFFF; border:none; border-radius:6px; font-weight:700; font-size:14px; cursor:pointer;">
        ■ 提出用テキストをコピーする（貼付け提出用）
      </button>
      <div id="copyMsg" style="font-size:12px; color:#145A32; font-weight:700; margin-top:6px;"></div>
    </div>
    <script>
      const copyTextData = __COPY_TXT_JSON__;
      document.getElementById("copySubmitBtn").addEventListener("click", async () => {
        const msg = document.getElementById("copyMsg");
        try {
          if (navigator.clipboard && navigator.clipboard.writeText) {
            await navigator.clipboard.writeText(copyTextData);
          } else {
            throw new Error("Clipboard API unavailable");
          }
          msg.textContent = "■ コピーしました！Google Classroom に貼り付けて提出してください。";
        } catch (err) {
          try {
            const ta = document.createElement("textarea");
            ta.value = copyTextData;
            ta.style.position = "fixed";
            ta.style.opacity = "0";
            document.body.appendChild(ta);
            ta.focus();
            ta.select();
            document.execCommand("copy");
            document.body.removeChild(ta);
            msg.textContent = "■ コピーしました！Google Classroom に貼り付けて提出してください。";
          } catch (e2) {
            msg.textContent = "■ 自動コピーできない場合は、下の「提出用テキストを確認・手動コピー」からコピーしてください。";
          }
        }
      });
    </script>
    """
    copy_html = copy_template.replace("__COPY_TXT_JSON__", json.dumps(txt_content))
    components.html(copy_html, height=78)

    with st.expander("■ 提出用テキストを確認・手動コピーする", expanded=False):
        st.code(txt_content, language=None)

    st.markdown(f'<div style="font-size:0.84rem; line-height:1.9; color:#333333; margin-top:8px;">{R["share_note"]}</div>', unsafe_allow_html=True)

    share_template = """
    <div style="font-family:sans-serif; display:flex; gap:8px; margin-top:4px;">
      <button id="shareTxtBtn" style="flex:1; padding:10px; background:#2C3E50; color:#FFFFFF; border:none; border-radius:6px; font-weight:700; font-size:14px; cursor:pointer;">
        ■ iPhone・スマホ共有（TXT）
      </button>
      <button id="shareCsvBtn" style="flex:1; padding:10px; background:#566573; color:#FFFFFF; border:none; border-radius:6px; font-weight:700; font-size:14px; cursor:pointer;">
        ■ iPhone・スマホ共有（CSV）
      </button>
    </div>
    <div id="shareMsg" style="font-size:12px; color:#1B4F72; margin-top:6px;"></div>
    <script>
      const txtData = __TXT_JSON__;
      const csvData = __CSV_JSON__;
      const baseName = __NAME_JSON__;
      async function shareFile(content, filename, mime) {
        const msg = document.getElementById("shareMsg");
        try {
          const file = new File([content], filename, { type: mime });
          if (navigator.canShare && navigator.canShare({ files: [file] })) {
            await navigator.share({ files: [file], title: filename });
            msg.textContent = "■ 共有メニューを開きました。";
          } else {
            const blob = new Blob([content], { type: mime });
            const url = URL.createObjectURL(blob);
            const a = document.createElement("a");
            a.href = url;
            a.download = filename;
            a.click();
            URL.revokeObjectURL(url);
            msg.textContent = "■ ダウンロードを開始しました。";
          }
        } catch (e) {
          if (e.name !== "AbortError") {
            msg.textContent = "■ 上の保存ボタンをご利用ください。";
          }
        }
      }
      document.getElementById("shareTxtBtn").addEventListener("click", () => shareFile(txtData, baseName + ".txt", "text/plain;charset=utf-8"));
      document.getElementById("shareCsvBtn").addEventListener("click", () => shareFile(csvData, baseName + ".csv", "text/csv;charset=utf-8"));
    </script>
    """
    share_html = (
        share_template
        .replace("__TXT_JSON__", json.dumps(txt_content))
        .replace("__CSV_JSON__", json.dumps(csv_str))
        .replace("__NAME_JSON__", json.dumps(base_filename))
    )
    components.html(share_html, height=80)

st.markdown("<hr style='margin:16px 0; border:none; border-top:1px solid #D5DBDB;'>", unsafe_allow_html=True)

col_g, col_r = st.columns(2)
with col_g:
    st.link_button("■ Google Classroom を開く", "https://classroom.google.com/")
def reset_all():
    for k, v in DEFAULTS.items():
        st.session_state[k] = v
    st.session_state["_need_ls_clear"] = True
    st.session_state["_clear_seq"] += 1
    st.session_state["_last_saved_json"] = json.dumps(
        {k: DEFAULTS[k] for k in PERSIST_KEYS},
        ensure_ascii=False,
    )

with col_r:
    st.button(
        "■ 入力内容をすべてリセット",
        key="btn_reset",
        on_click=reset_all,
    )

# ==============================================================================
# ブラウザ localStorage 自動保存 / リセット時クリア
# ==============================================================================
if streamlit_js_eval is not None:
    if st.session_state["_need_ls_clear"]:
        clear_js = (
            f"(() => {{ try {{ localStorage.removeItem({json.dumps(STORAGE_KEY)}); }}"
            " catch(e) {} })()"
        )
        streamlit_js_eval(
            js_expressions=clear_js,
            want_output=False,
            key=f"ls_clear_{st.session_state['_clear_seq']}",
        )
        st.session_state["_need_ls_clear"] = False
    elif st.session_state["_ls_loaded"]:
        current_json = json.dumps(
            {k: st.session_state[k] for k in PERSIST_KEYS},
            ensure_ascii=False,
        )
        if current_json != st.session_state["_last_saved_json"]:
            st.session_state["_save_seq"] += 1
            save_js = (
                f"(() => {{ try {{ localStorage.setItem({json.dumps(STORAGE_KEY)}, {json.dumps(current_json)}); }}"
                " catch(e) {} })()"
            )
            streamlit_js_eval(
                js_expressions=save_js,
                want_output=False,
                key=f"ls_save_{st.session_state['_save_seq']}",
            )
            st.session_state["_last_saved_json"] = current_json
