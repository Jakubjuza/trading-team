# 🔮 XRP – predikce ceny (1. 1. 2027, cena $0.7391)

> Referenční cena je $0.7391, denní close z 31. 12. podle podkladu (research/predictions.py prepare). Od tohoto close se predikce vyhodnocuje.
> Datový list je **z ranního běhu GitHub Actions** (1. 1. 2027, 13:58 UTC). Živý datový list v sandboxu nešel, protože chybí ccxt. Cena v datovém listu byla $0.7480 (1H close), asi +1,2 % nad referencí.

Celkově 7 dní: ↑ 26 % · → 42 % · ↓ 32 %   (růst = nad $0.7734, pokles = pod $0.7063; práh ±4,64 %)
Celkově 30 dní: ↑ 26 % · → 38 % · ↓ 36 %   (růst = nad $0.8119, pokles = pod $0.6728; práh ±9,85 %)

Kam se přiklání většina: dolů, ale páka přeplněná není.
- Fear & Greed je 19, Extreme Fear. Před týdnem byl 15, 30denní průměr je 10,2 (alternative.me, datový list).
- 🌡️ Nálada je 17, pásmo silně medvědí. Před dvěma dny byla 25 (research/mood_log.jsonl, 1. 1.).
- Funding na Hyperliquid je +11 % p.a. Za 24 h byl v průměru −6,1 %, za 7 d +0,1 %. Premium je −0,04 %. Žádná strana tedy není přeplněná (datový list).
- Titulek Cointribune: „Fed: Markets Price In An 85% Chance Of Another Rate Hike In January“ ([cointribune.com](https://www.cointribune.com/en/fed-markets-price-in-an-85-chance-of-another-rate-hike-in-january/)). Viděl jsem jen titulek, FedWatch jsem přímo neověřil.
- Polymarket/Kalshi na cenu XRP, long/short ratio napříč burzami ani cílové ceny bank jsem neověřil, proto je neuvádím.

## Podle vrstev (30 dní; v závorce 7 dní)
- 📈 Indikátory: ↑ 24 · → 37 · ↓ 39 (7d 25/42/33), jistota nízká.
  - Týden je pod EMA21 (sklon −11,4 % za 4 týdny), RSI 31,8. Měsíc je pod SMA10, RSI 38,1.
  - Cena je ve 3,2 % 52týdenního pásma (52T low $0.6843). Od maxima v historii je to −80,8 %.
  - 1D: trend dolů, 35,5 % pod EMA200, RSI 37,0, pozice v 20denním pásmu 20,5 %. 4H je 8,6 % pod EMA200.
  - Odhadnutá delta za 24 h je −25 % objemu, objem je 0,71× průměru za 7 d. Proti tomu stojí denní swingy HH+HL (datový list).
- 👥 Tradeři a deriváty: ↑ 26 · → 38 · ↓ 36 (7d 26/42/32), jistota nízká.
  - Funding je neutrální. OI je $60,2M, ale jen jako snímek (Hyperliquid).
  - Order book mírně převažuje na straně bidů (imbalance do 1 % +0,11). Zdi jsou malé: bid ~$0.7459 (~$90k), ask ~$0.7558 (~$90k).
  - Opce pro XRP nejsou, Deribit má jen BTC a ETH.
- 💬 Sentiment a o čem se mluví: ↑ 27 · → 38 · ↓ 35 (7d 27/42/31), jistota nízká.
  - Extrémní strach trvá. Beru ho jako kontrariánský kontext, ne jako signál.
  - Zmínky o XRP jsou v normálu: 5 za 24 h, poměr 0,9 k obvyklému průměru, CoinGecko rank 6, 7 dní −9,3 % (research/scout.json).
  - Titulky jsou smíšené (datový list): 24/7 Wall St. „Why Is XRP Still Struggling to Recover While Other Cryptos Rise?“, CryptoRank „Can Ripple (XRP) End 2026 With a Bang, or Will Bears Strike Again?“. CryptoSlate (1. 1.) píše o nákladech XRP ETF.
  - 📡 Poslední záznamy radaru jsou smíšené: Tekedia o možném dnu BTC (bull) a WuBlockchain o odlivu z BTC ETF −$32,3M za 31. 12. (bear).
- 🏦 Makro a ekonomická politika: ↑ 23 · → 38 · ↓ 39 (7d 25/42/33), jistota střední.
  - US10Y je 5,20 % (+3,4 % za 5 d) a DXY 107,44 (+1,0 % za 5 d), obojí nad MA50.
  - QQQ je pod MA50 (−2,2 % za 5 d), VIX 17,7 (+12,8 % za 5 d). Korelace XRP s QQQ za 30 d je 0,41 (datový list, yfinance).
  - Titulky z 31. 12. v datovém listu: „Fed Minutes Signal More Rate Hikes as Inflation Fight Stalls“ (Ag Bull Trading) a „US Futures Slump as Surging Copper, Oil Reignite Inflation Fears“ (Bloomberg).
- 🌍 Geopolitika a události: ↑ 24 · → 38 · ↓ 38 (7d 25/42/33), jistota nízká.
  - 🧊 Křehkost je K +0,57 („křehký“): špatné zprávy se dotahují (+1,07), dobré se mažou (−0,79).
  - Titulky z 31. 12. (datový list): Bloomberg „Trump Jolts Metal Markets With 15% Tariff on Refined Copper“, CoinDesk „Bond market melts down, hitting bitcoin, as Trump approves copper tariffs, mulls Iran strikes“.
  - Kalendář ForexFactory v datovém listu chybí (HTTPError).
- ⛓️ On-chain: ↑ 25 · → 39 · ↓ 36 (7d 25/43/32), jistota nízká.
  - Stablecoiny jsou $278,1 mld., −0,86 % za 30 d. TVL na XRPL je $0,02 mld., −4,8 % za 30 d (DefiLlama).
  - Z BTC spot ETF odteklo za 31. 12. $32,3M (SoSoValue přes WuBlockchain, narrative_log). Toky do XRP ETF pro tento týden jsem neověřil.
- 📜 Historie (základ): ↑ 25,8 · → 38,4 · ↓ 35,8 (7d 26,0/42,3/31,7). Vychází z n = 3280 / 3303 dní se stejnou volatilitou (podklad).

**Vyřazené z celku:** všechny AI vrstvy (technika, tradeři, sentiment, makro, geopolitika, on-chain). Po 40 vyhodnoceních mají v layer_track_record verdikt ❌. Celek je proto roven historickému základu.

## Scénáře 30 dní
1. Býčí průraz (24 %): $0.812 – $0.99
   - Spouštěč: denní close nad VAH $0.7924 a potom nad $0.8119, zaplnění CME gapu k $0.818, měkčí lednová data.
   - Zneplatní: close zpět pod POC $0.7554.
2. Pokračování v pásmu (39 %): $0.673 – $0.812
   - Spouštěč: BTC bez nového šoku, data bez překvapení, cena se drží nad 52T low $0.6843.
   - Zneplatní: close mimo pásmo.
3. Medvědí pokračování (27 %): $0.598 – $0.673
   - Spouštěč: ztráta 52T low $0.6843, zvýšení sazeb na lednovém FOMC, US10Y dál nad 5,2 %.
   - Zneplatní: návrat nad $0.7554.
4. Šok (10 %): $0.50 – $0.598
   - Spouštěč: eskalace kolem Íránu nebo cel v křehkém trhu, likvidační kaskáda pod 10. percentilem 4týdenního pásma ($0.5977).
   - Zneplatní: návrat nad $0.6728 do týdne.

Pásma vycházejí z prahů podkladu a z 10. a 90. percentilu 4týdenního pásma v datovém listu ($0.5977 / $0.9873).

## Klíčová data a události v horizontu
- CME gap: páteční close $0.8180 a nedělní open $0.7968 (−2,6 %), gap zatím není zaplněný. Historicky se do 5 dní zaplnilo 74 % gapů, ale náhodná úroveň se zasáhla v 67 % případů (datový list, sessions).
- Lednový FOMC, kdy trh podle titulku Cointribune čeká zvýšení sazeb: přesné datum a data NFP/CPI jsem v tomto běhu neověřil, protože kalendář v datovém listu chybí. Při FOMC je rozkmit XRP 4 h po rozhodnutí historicky 1,3× vyšší (reports/events.md via datový list).
- Cla na měď a napětí kolem Íránu (titulky 31. 12. viz výše).

## Spolehlivost
- Všech 7 vrstev má po n = 40 verdikt ❌ zatím nepřidává. Skill proti základu je −0,061 až +0,014, nejlépe vychází geopolitika +0,014 a on-chain +0,010. Proto je final = base_rates.
- FAKTA: vše, co má v textu uvedený zdroj (datový list 1. 1. 13:58 UTC, logy desku, uvedené URL a titulky).
- ODHAD: posuny vrstev o 1–4 p. b. od základu a pravděpodobnosti scénářů.
- Nejde o finanční poradenství.
