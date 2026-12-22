import json, sys
IV, NO, OR, BL, IF = "#F7F5F0", "#181715", "#B89658", "#FFFFFF", "#EDE8DE"
FIN, MOY = "#0000000f", "#00000021"          # traits presque transparents d'origine
CHAMPS = """background foreground border stars_icons_color primary_button_background primary_button_text primary_button_border
secondary_button_background secondary_button_text secondary_button_border primary_badge_background primary_badge_text primary_badge_border
secondary_badge_background secondary_badge_text secondary_badge_border input_background input_text_color input_border_color
selected_input_background selected_input_text_color selected_input_border_color variant_background_color variant_text_color variant_border_color
selected_variant_background_color selected_variant_text_color selected_variant_border_color tab_background_color tab_text_color tab_border_color
selected_tab_background_color selected_tab_text_color selected_tab_border_color""".split()
def clair(fond, trait=FIN):
    return dict(zip(CHAMPS, [fond, NO, trait, OR, NO, IV, NO, fond, NO, NO, BL, NO, FIN, OR, NO, OR,
        BL, NO, MOY, BL, NO, NO, BL, NO, MOY, NO, IV, NO, BL, NO, MOY, BL, NO, NO]))
sombre = dict(zip(CHAMPS, [NO, IV, IV + "4f", OR, OR, NO, OR, NO, IV, IV, IV, NO, IV, OR, NO, OR,
        BL, NO, IV + "80", BL, NO, OR, NO, IV, IV + "80", IV, NO, IV, NO, IV, IV + "80", IV, NO, IV]))
d = json.load(open("original.json")); c = d["current"]
c["color_schemes"] = {k: {"settings": v} for k, v in {"scheme-1": clair(IV), "scheme-2": clair(IF, MOY), "scheme-3": sombre,
    "scheme-bac29479-b88c-4243-9fa3-f0ff3463a085": clair(BL)}.items()}
c.update(type_heading_font=sys.argv[1], type_subheading_font="work_sans_n4", type_body_font="work_sans_n4",
         klaviyo_enabled=False, klaviyo_api_key="", instagram_url="")
def L(h):
    v = [int(h[i:i+2], 16)/255 for i in (1, 3, 5)]; v = [x/12.92 if x <= .03928 else ((x+.055)/1.055)**2.4 for x in v]
    return .2126*v[0]+.7152*v[1]+.0722*v[2]
def r(a, b): a, b = sorted((L(a), L(b)), reverse=True); return (a+.05)/(b+.05)
pire = 99
for n, s in c["color_schemes"].items():
    s = s["settings"]; assert len(s) == 34, len(s)
    for f, t in [("background","foreground")] + [(x+"_background", x+"_text") for x in ("primary_button","secondary_button","primary_badge","secondary_badge")] + \
                [(x+"_background"+y, x+"_text_color") for x, y in (("input",""),("selected_input",""),("variant","_color"),("selected_variant","_color"),("tab","_color"),("selected_tab","_color"))]:
        pire = min(pire, r(s[f], s[t]))
print("contraste texte le plus faible :", round(pire, 2), "(4,5 minimum)")
ENTETE = """/*
 * ------------------------------------------------------------
 * IMPORTANT: The contents of this file are auto-generated.
 *
 * This file may be updated by the Shopify admin theme editor
 * or related systems. Please exercise caution as any changes
 * made to this file may be overwritten.
 * ------------------------------------------------------------
 */
"""
t = ENTETE + json.dumps(d, indent=2, ensure_ascii=False) + "\n"
open("settings_data.json", "w").write(t); open("settings_data_a_coller.txt", "w", newline="\r\n").write(t)
o = json.load(open("original.json"))["current"]
print("réglages changés hors couleurs :", [k for k in o if k != "color_schemes" and o[k] != c[k]])
print("bleu/rose restants :", t.lower().count("0d4696"), t.lower().count("e88085"), "| lignes :", t.count("\n"))
