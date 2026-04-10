import streamlit as st
import random

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Ilahi Player",
    page_icon="crescent",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
defaults = {
    "favorites": [],
    "current_index": 0,
    "shuffle": False,
    "repeat": False,
    "theme": "Light",
    "language": "Shqip",
}
for key, val in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = val

# ---------------- SONGS DATABASE ----------------
# ---------------- SONGS DATABASE (KORRIGJUAR) ----------------
songs = [
    {
        "title": "Maher Zain - Ya Nabi", 
        "artist": "Maher Zain",
        "category": "Teuhid",
        "yt_id": "K8u4j3D3XbA" 
    }, 
    {
        "title": "Tala Al Badru Alayna", 
        "artist": "Meshari Al Afasi", 
        "category": "Nasheed", 
        "yt_id": "z5HiXM9JGJQ"
    },
    {
        "title": "Ya Nabi Salam Alayka", 
        "artist": "Maher Zain", 
        "category": "Salavat", 
        "yt_id": "sc6DAwLl2qY"
    },
    {
        "title": "Allahu Allahu", 
        "artist": "Maher Zain", 
        "category": "Teuhid", 
        "yt_id": "D2vUDXFdlzk"
    },
    {
        "title": "Asma Allah Al Husna", 
        "artist": "Sami Yusuf", 
        "category": "Dua", 
        "yt_id": "14ymrG6Ew5M"
    },
    {
        "title": "Subhanallah", 
        "artist": "Maher Zain", 
        "category": "Teuhid", 
        "yt_id": "a5FhXe5RFZY"
    },
    {
        "title": "Muhammad Nabina", 
        "artist": "Dawud Wharnsby", 
        "category": "Salavat", 
        "yt_id": "cF2JdWfjKNE"
    }, # Këtu ishte gabimi, u shtua kllapa dhe presja
    {
        "title": "My Ummah", 
        "artist": "Sami Yusuf", 
        "category": "Nasheed", 
        "yt_id": "8i4pDomHRq4"
    },
    {
        "title": "Rahmatan Lil Alameen", 
        "artist": "Maher Zain", 
        "category": "Salavat", 
        "yt_id": "OGhbf9KYHrM"
    },
    {
        "title": "Al Quds", 
        "artist": "Maher Zain", 
        "category": "Nasheed", 
        "yt_id": "BzFGCIv3Jw4"
    },
    {
        "title": "Bismillah", 
        "artist": "Maher Zain", 
        "category": "Dua", 
        "yt_id": "oRpnQ2xSqoI"
    },
    {
        "title": "Forgive Me", 
        "artist": "Maher Zain", 
        "category": "Dua", 
        "yt_id": "3xSRPBG0XtA"
    },
    {
        "title": "Open Your Eyes", 
        "artist": "Maher Zain", 
        "category": "Nasheed", 
        "yt_id": "kE3QjFHCBwE"
    },
    {
        "title": "Insha Allah", 
        "artist": "Maher Zain", 
        "category": "Dua", 
        "yt_id": "EyBZAqJLzLQ"
    },
    {
        "title": "Hold My Hand", 
        "artist": "Maher Zain", 
        "category": "Nasheed", 
        "yt_id": "v5kkPK1cxcU"
    },
    {
        "title": "Number One for Me", 
        "artist": "Maher Zain", 
        "category": "Nasheed", 
        "yt_id": "n_pBilHCS8U"
    },
    {
        "title": "Ya Allah", 
        "artist": "Sami Yusuf", 
        "category": "Dua", 
        "yt_id": "gSSsm9dXFcQ"
    },
    {
        "title": "Al Mualim", 
        "artist": "Sami Yusuf", 
        "category": "Nasheed", 
        "yt_id": "DkJ5YH5-vlc"
    },
    {
        "title": "Hasbi Rabbi", 
        "artist": "Sami Yusuf", 
        "category": "Teuhid", 
        "yt_id": "7JJFu2g7wio"
    },
    {
        "title": "Salawat", 
        "artist": "Meshari Al Afasi", 
        "category": "Salavat", 
        "yt_id": "MBAbRBTzqpM"
    },
    {
        "title": "Atouna Tufuli", 
        "artist": "Nasheed Arabik", 
        "category": "Nasheed", 
        "yt_id": "j5VJhMGhsqc"
    },
    {
        "title": "Rabbana", 
        "artist": "Maher Zain", 
        "category": "Dua", 
        "yt_id": "Bqks3e5xvhs"
    }
]

# ---------------- LANGUAGE ----------------
lang = st.session_state.language
T = {
    "Shqip": {
        "title": "Ilahi Player",
        "search": "Kerko ilahi...",
        "all": "Te gjitha",
        "playlist": "Playlist",
        "now_playing": "Duke luajtur tani",
        "favorites": "Favoritet",
        "no_fav": "Nuk keni favorit akoma.",
        "settings": "Cilesimet",
        "theme": "Tema",
        "language": "Gjuha",
        "artist_filter": "Filtro sipas artistit",
        "all_artists": "Te gjithe artistet",
        "prev": "Prapa",
        "next": "Para",
        "about": "Ilahi Player - Muzike Islame",
        "total": "Gjithsej",
        "songs": "kenge",
        "notif": "Njoftime",
    },
    "English": {
        "title": "Ilahi Player",
        "search": "Search ilahi...",
        "all": "All",
        "playlist": "Playlist",
        "now_playing": "Now Playing",
        "favorites": "Favorites",
        "no_fav": "No favorites yet.",
        "settings": "Settings",
        "theme": "Theme",
        "language": "Language",
        "artist_filter": "Filter by artist",
        "all_artists": "All artists",
        "prev": "Prev",
        "next": "Next",
        "about": "Ilahi Player - Islamic Music",
        "total": "Total",
        "songs": "songs",
        "notif": "Notifications",
    }
}
t = T.get(lang, T["Shqip"])

# ---------------- THEME ----------------
is_dark = (st.session_state.theme == "Dark")
if is_dark:
    bg        = "#0f1923"
    bg2       = "#162230"
    bg3       = "#1e3040"
    text      = "#e8f4f0"
    subtext   = "#8ab4a8"
    accent    = "#2ec4a0"
    accent2   = "#1a9e82"
    card_bg   = "#162230"
    border    = "#2a4a3e"
    player_bg = "#0d2030"
else:
    bg        = "#f5faf8"
    bg2       = "#eaf5f1"
    bg3       = "#dff0ea"
    text      = "#1a3329"
    subtext   = "#4a7a6a"
    accent    = "#0aaa8a"
    accent2   = "#087a62"
    card_bg   = "#ffffff"
    border    = "#c8e8df"
    player_bg = "#e0f5ef"

# ---------------- CSS ----------------
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@300;400;600;700;800&family=Amiri:wght@400;700&display=swap');

html, body, [class*="css"] {{
    font-family: 'Nunito', sans-serif;
    background-color: {bg} !important;
    color: {text} !important;
}}
.stApp {{ background-color: {bg} !important; }}
#MainMenu, footer, header {{ visibility: hidden; }}
section[data-testid="stSidebar"] {{
    background-color: {bg2} !important;
    border-right: 1px solid {border};
}}

.app-header {{
    background: linear-gradient(135deg, {accent} 0%, {accent2} 100%);
    border-radius: 20px;
    padding: 28px 32px;
    margin-bottom: 24px;
    text-align: center;
    box-shadow: 0 8px 32px rgba(10,170,138,0.20);
}}
.app-header h1 {{
    font-family: 'Amiri', serif;
    font-size: 2.6rem;
    font-weight: 700;
    color: white;
    margin: 0;
    letter-spacing: 1px;
}}
.app-header p {{
    color: rgba(255,255,255,0.82);
    margin: 6px 0 0 0;
    font-size: 0.9rem;
    letter-spacing: 3px;
    font-weight: 300;
}}

.song-card {{
    background: {card_bg};
    border: 1.5px solid {border};
    border-radius: 14px;
    padding: 12px 16px;
    margin-bottom: 6px;
    cursor: pointer;
    transition: all 0.2s ease;
}}
.song-card:hover {{
    border-color: {accent};
    box-shadow: 0 4px 16px rgba(10,170,138,0.13);
    transform: translateY(-1px);
}}
.song-card.active {{
    border-color: {accent};
    background: linear-gradient(135deg, {bg3}, {card_bg});
    box-shadow: 0 4px 20px rgba(10,170,138,0.22);
}}
.song-num {{
    font-size: 0.78rem;
    color: {subtext};
    font-weight: 700;
    min-width: 24px;
}}
.song-title-text {{
    font-weight: 700;
    font-size: 0.97rem;
    color: {text};
}}
.song-sub {{
    font-size: 0.80rem;
    color: {subtext};
    margin-top: 1px;
}}
.badge {{
    background: {bg3};
    color: {accent2};
    border-radius: 20px;
    padding: 2px 9px;
    font-size: 0.70rem;
    font-weight: 700;
    border: 1px solid {border};
    white-space: nowrap;
}}

.player-box {{
    background: {player_bg};
    border-radius: 20px;
    padding: 24px;
    border: 1.5px solid {border};
    box-shadow: 0 8px 30px rgba(10,170,138,0.10);
    margin-bottom: 16px;
}}
.np-label {{
    font-size: 0.72rem;
    font-weight: 800;
    letter-spacing: 3px;
    color: {accent};
    text-transform: uppercase;
    margin-bottom: 6px;
}}
.np-title {{
    font-family: 'Amiri', serif;
    font-size: 1.6rem;
    font-weight: 700;
    color: {text};
    margin-bottom: 2px;
    line-height: 1.3;
}}
.np-artist {{
    color: {subtext};
    font-size: 0.88rem;
    margin-bottom: 0;
}}

.yt-wrap {{
    border-radius: 14px;
    overflow: hidden;
    border: 1.5px solid {border};
    box-shadow: 0 4px 20px rgba(0,0,0,0.07);
    margin-bottom: 16px;
}}

.ctrl-label {{
    text-align: center;
    font-size: 0.68rem;
    color: {subtext};
    font-weight: 600;
    margin-top: 2px;
}}

.fav-row {{
    background: {card_bg};
    border: 1px solid {border};
    border-radius: 12px;
    padding: 10px 14px;
    margin-bottom: 6px;
}}
.fav-title {{
    font-weight: 700;
    font-size: 0.92rem;
    color: {text};
}}
.fav-artist {{
    font-size: 0.76rem;
    color: {subtext};
    font-weight: 400;
}}

.stat-pill {{
    display: inline-block;
    background: {bg3};
    color: {subtext};
    border-radius: 20px;
    padding: 4px 12px;
    font-size: 0.78rem;
    font-weight: 700;
    margin-bottom: 10px;
    border: 1px solid {border};
}}

.section-head {{
    font-size: 1.05rem;
    font-weight: 800;
    color: {text};
    margin: 14px 0 10px 0;
    display: flex;
    align-items: center;
    gap: 8px;
}}
.section-head-bar {{
    display: inline-block;
    width: 4px;
    height: 18px;
    background: {accent};
    border-radius: 4px;
}}

.stTabs [data-baseweb="tab-list"] {{
    gap: 4px;
    background: {bg2};
    border-radius: 12px;
    padding: 4px;
    border: 1px solid {border};
}}
.stTabs [data-baseweb="tab"] {{
    border-radius: 8px;
    font-family: 'Nunito', sans-serif;
    font-weight: 700;
    color: {subtext};
    background: transparent;
    border: none;
    padding: 6px 14px;
}}
.stTabs [aria-selected="true"] {{
    background: {accent} !important;
    color: white !important;
}}

.stButton > button {{
    border-radius: 10px;
    font-family: 'Nunito', sans-serif;
    font-weight: 700;
    font-size: 0.82rem;
    transition: all 0.18s;
}}
.stButton > button:hover {{
    transform: translateY(-1px);
    box-shadow: 0 3px 10px rgba(10,170,138,0.18);
}}

.stTextInput > div > div > input {{
    border-radius: 12px;
    border: 1.5px solid {border};
    background: {card_bg};
    color: {text};
    font-family: 'Nunito', sans-serif;
    padding: 10px 16px;
}}
.stTextInput > div > div > input:focus {{
    border-color: {accent};
    box-shadow: 0 0 0 2px rgba(10,170,138,0.15);
}}
.stSelectbox > div > div {{
    border-radius: 12px;
    border: 1.5px solid {border};
    background: {card_bg};
}}
hr {{ border-color: {border} !important; }}
</style>
""", unsafe_allow_html=True)

# ========================= SIDEBAR =========================
with st.sidebar:
    st.markdown(
        f"<div style='font-family:Amiri,serif;font-size:1.3rem;font-weight:700;"
        f"color:{accent};text-align:center;margin-bottom:16px;'>{t['settings']}</div>",
        unsafe_allow_html=True
    )

    theme_ch = st.selectbox(
        t["theme"], ["Light", "Dark"],
        index=0 if st.session_state.theme == "Light" else 1
    )
    if theme_ch != st.session_state.theme:
        st.session_state.theme = theme_ch
        st.rerun()

    lang_ch = st.selectbox(
        t["language"], ["Shqip", "English"],
        index=0 if st.session_state.language == "Shqip" else 1
    )
    if lang_ch != st.session_state.language:
        st.session_state.language = lang_ch
        st.rerun()

    st.toggle(t["notif"], value=True)
    st.divider()

    all_artists = [t["all_artists"]] + sorted(set(s["artist"] for s in songs))
    artist_filter = st.selectbox(t["artist_filter"], all_artists)

    st.divider()
    st.markdown(
        f"<div style='font-size:0.75rem;color:{subtext};text-align:center;line-height:1.7;'>"
        f"{t['about']}<br>v2.1 | 2025</div>",
        unsafe_allow_html=True
    )

# ========================= HEADER =========================
st.markdown(f"""
<div class="app-header">
  <h1>&#9836; {t['title']}</h1>
  <p>MUZIKE ISLAME &nbsp;|&nbsp; ISLAMIC MUSIC</p>
</div>
""", unsafe_allow_html=True)

# ========================= SEARCH =========================
search = st.text_input(
    label="search_label",
    placeholder=t["search"],
    label_visibility="collapsed"
)

# ========================= LAYOUT =========================
col_list, col_player = st.columns([1.35, 1], gap="large")

# ---------- helper: filter songs ----------
def get_filtered(cat_name):
    result = songs[:]
    if cat_name != t["all"]:
        result = [s for s in result if s["category"] == cat_name]
    if artist_filter != t["all_artists"]:
        result = [s for s in result if s["artist"] == artist_filter]
    if search:
        q = search.lower()
        result = [s for s in result if q in s["title"].lower() or q in s["artist"].lower()]
    return result

# ========================= SONG LIST =========================
with col_list:
    st.markdown(
        f'<div class="section-head">'
        f'<span class="section-head-bar"></span>{t["playlist"]}'
        f'</div>',
        unsafe_allow_html=True
    )

    categories = [t["all"], "Teuhid", "Nasheed", "Dua", "Salavat"]
    tabs = st.tabs(categories)

    for tab_i, tab in enumerate(tabs):
        with tab:
            cat_name = categories[tab_i]
            filtered = get_filtered(cat_name)

            st.markdown(
                f'<div class="stat-pill">{t["total"]}: {len(filtered)} {t["songs"]}</div>',
                unsafe_allow_html=True
            )

            if not filtered:
                st.info("Nuk u gjet asnje ilahi / No ilahi found.")
            else:
                for row_i, song in enumerate(filtered):
                    # Global index in full songs list
                    global_idx = next(
                        (gi for gi, s in enumerate(songs) if s["yt_id"] == song["yt_id"]),
                        0
                    )
                    is_active = (st.session_state.current_index == global_idx)
                    is_fav    = any(f["yt_id"] == song["yt_id"] for f in st.session_state.favorites)

                    # Card HTML
                    active_cls  = "active" if is_active else ""
                    num_display = "&#9654;" if is_active else str(row_i + 1)
                    fav_star    = f'<span style="color:#e8a020;font-size:1rem;">&#9733;</span>' if is_fav else ""

                    st.markdown(f"""
                    <div class="song-card {active_cls}" style="display:flex;align-items:center;gap:12px;">
                      <div class="song-num">{num_display}</div>
                      <div style="flex:1;min-width:0;">
                        <div class="song-title-text">{song['title']}</div>
                        <div class="song-sub">{song['artist']}</div>
                      </div>
                      <div class="badge">{song['category']}</div>
                      {fav_star}
                    </div>
                    """, unsafe_allow_html=True)

                    # --- BUTTONS ---
                    # Use a UNIQUE key combining tab index + row index
                    btn_play_key = f"p_{tab_i}_{row_i}"
                    btn_fav_key  = f"f_{tab_i}_{row_i}"

                    b1, b2 = st.columns([1, 1])

                    with b1:
                        play_label = "NOW PLAYING" if is_active else "PLAY"
                        # *** THIS IS THE FIX: direct assignment before rerun ***
                        if st.button(
                            play_label,
                            key=btn_play_key,
                            use_container_width=True,
                            type="primary" if is_active else "secondary"
                        ):
                            st.session_state.current_index = global_idx
                            st.rerun()

                    with b2:
                        fav_label = "- FAV" if is_fav else "+ FAV"
                        if st.button(
                            fav_label,
                            key=btn_fav_key,
                            use_container_width=True
                        ):
                            if is_fav:
                                st.session_state.favorites = [
                                    f for f in st.session_state.favorites
                                    if f["yt_id"] != song["yt_id"]
                                ]
                            else:
                                st.session_state.favorites.append(song)
                            st.rerun()

# ========================= PLAYER =========================
with col_player:
    current = songs[st.session_state.current_index]

    st.markdown(f"""
    <div class="player-box">
      <div class="np-label">{t['now_playing']}</div>
      <div class="np-title">{current['title']}</div>
      <div class="np-artist">{current['artist']} &nbsp;&#183;&nbsp; {current['category']}</div>
    </div>
    """, unsafe_allow_html=True)

    # YouTube embed — autoplay=1 so it starts immediately on play click
    yt_embed = (
        f"https://www.youtube.com/embed/{current['yt_id']}"
        f"?autoplay=1&rel=0&modestbranding=1&fs=1"
    )
    st.markdown(f"""
    <div class="yt-wrap">
      <iframe
        width="100%" height="255"
        src="{yt_embed}"
        frameborder="0"
        allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
        allowfullscreen
      ></iframe>
    </div>
    """, unsafe_allow_html=True)

    # ---- CONTROLS ----
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        if st.button("Prev", key="ctrl_prev", use_container_width=True):
            if st.session_state.shuffle:
                st.session_state.current_index = random.randint(0, len(songs) - 1)
            else:
                st.session_state.current_index = max(0, st.session_state.current_index - 1)
            st.rerun()
        st.markdown(f'<div class="ctrl-label">{t["prev"]}</div>', unsafe_allow_html=True)

    with c2:
        if st.button("Next", key="ctrl_next", use_container_width=True):
            if st.session_state.shuffle:
                st.session_state.current_index = random.randint(0, len(songs) - 1)
            else:
                st.session_state.current_index = min(len(songs) - 1, st.session_state.current_index + 1)
            st.rerun()
        st.markdown(f'<div class="ctrl-label">{t["next"]}</div>', unsafe_allow_html=True)

    with c3:
        shuf_type = "primary" if st.session_state.shuffle else "secondary"
        shuf_lbl  = "SHUFFLE ON" if st.session_state.shuffle else "Shuffle"
        if st.button(shuf_lbl, key="ctrl_shuf", use_container_width=True, type=shuf_type):
            st.session_state.shuffle = not st.session_state.shuffle
            st.rerun()
        st.markdown('<div class="ctrl-label">Shuffle</div>', unsafe_allow_html=True)

    with c4:
        rep_type = "primary" if st.session_state.repeat else "secondary"
        rep_lbl  = "REPEAT ON" if st.session_state.repeat else "Repeat"
        if st.button(rep_lbl, key="ctrl_rep", use_container_width=True, type=rep_type):
            st.session_state.repeat = not st.session_state.repeat
            st.rerun()
        st.markdown('<div class="ctrl-label">Repeat</div>', unsafe_allow_html=True)

    st.divider()

    # ---- FAVORITES ----
    st.markdown(
        f'<div class="section-head">'
        f'<span class="section-head-bar"></span>{t["favorites"]}'
        f'</div>',
        unsafe_allow_html=True
    )

    if st.session_state.favorites:
        for fav in st.session_state.favorites:
            fa, fb = st.columns([3, 1])
            with fa:
                st.markdown(f"""
                <div class="fav-row">
                  <div class="fav-title">&#9733; {fav['title']}</div>
                  <div class="fav-artist">{fav['artist']}</div>
                </div>
                """, unsafe_allow_html=True)
            with fb:
                if st.button("Play", key=f"fp_{fav['yt_id']}"):
                    idx = next(
                        (i for i, s in enumerate(songs) if s["yt_id"] == fav["yt_id"]),
                        0
                    )
                    st.session_state.current_index = idx
                    st.rerun()
    else:
        st.markdown(
            f"<div style='color:{subtext};font-size:0.88rem;padding:8px 2px;'>"
            f"{t['no_fav']}</div>",
            unsafe_allow_html=True
        )
