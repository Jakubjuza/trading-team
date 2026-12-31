# 🔮 XRP – predikce ceny (31. 12. 2026, cena $0.7569)

> Referenční cena $0.7569 je denní close 30. 12. z podkladu (research/predictions.py prepare, svíčky ze záložního CSV z ranního běhu). Od tohoto close se predikce i vyhodnocuje.
> Datový list je **z ranního běhu GitHub Actions** (31. 12. 2026, 13:30 UTC). Živý datový list v sandboxu nešel, chybí ccxt. Cena v datovém listu byla $0.7611 (1H close), asi +0,6 % nad referencí.

Celkově 7 dní: ↑ 26 % · → 42 % · ↓ 32 %   (růst = nad $0.7920, pokles = pod $0.7234; práh ±4,64 %)
Celkově 30 dní: ↑ 26 % · → 38 % · ↓ 36 %   (růst = nad $0.8314, pokles = pod $0.6891; práh ±9,84 %)

Kam se přiklání většina: dolů, ale bez přeplněné páky.
- Fear & Greed je 19, Extreme Fear (před týdnem 13, 30denní průměr 10; alternative.me, datový list).
- 🌡️ Nálada je 19, pásmo silně medvědí (mood_log 31. 12.).
- Pákové fondy zvýšily čistou medvědí expozici v XRP na ~46 mil. tokenů (CryptoSlate 31. 12., research/scout.json).
- Funding na Hyperliquid je +9,2 % p.a. (7denní průměr +1,9 %), premium −0,03 %. Ani longy, ani shorty tedy nejsou přeplněné (datový list).
- Před zápisem FOMC trh nacenil ~85 % na zvýšení sazeb v lednu ([longbridge.com](https://longbridge.com/en/news/309835854)).
- Polymarket/Kalshi, long/short ratio napříč burzami ani cílové ceny bank jsem neověřil, proto je neuvádím.

## Podle vrstev (30 dní; v závorce 7 dní)
- 📈 Indikátory: ↑ 24 · → 37 · ↓ 39 (7d 25/42/33), jistota nízká.
  - Týden je pod EMA21 (sklon −11,4 % za 4 týdny), RSI 31,8. Měsíc je pod SMA10.
  - Cena je ve 4,2 % 52týdenního pásma, 52T low je $0.6843. Od maxima v dostupné historii je to −80 %.
  - 4H má strukturu LH+LL a je 7,9 % pod EMA200. 1D je 34 % pod EMA200, RSI 39,7.
  - Proti tomu stojí denní swingy HH+HL a odhadnutá delta +17 % objemu za 24 h (+9,5 % za 7 d). Objem je ale slabý (24 h = 0,71× průměru za 7 d).
- 👥 Tradeři a deriváty: ↑ 26 · → 38 · ↓ 36 (7d 26/42/32), jistota nízká.
  - Funding je neutrální, OI $62,9M (jen snímek, Hyperliquid).
  - Order book je vyrovnaný (imbalance do 1 % +0,01). Velká ask zeď je na $0.7631 ($0,53M), bid zdi na $0.7527–0.7534 (~$0,42M).
  - Čistý short pákových fondů (CryptoSlate) může působit i kontrariánsky, proto ho nevážím jen jedním směrem.
  - Opce pro XRP nejsou (Deribit má jen BTC a ETH).
- 💬 Sentiment a o čem se mluví: ↑ 27 · → 38 · ↓ 35 (7d 27/42/31), jistota nízká.
  - Extrémní strach trvá, ale F&G se zvedl z 13 na 19. Je to kontrariánský kontext, ne signál.
  - Zmínky o XRP v médiích jsou pod průměrem (3 za 24 h, poměr 0,49 k obvyklému průměru; scout.json).
  - Titulky jsou smíšené: TMGM píše o rostoucí poptávce po derivátech a odrazu, CryptoPotato o riziku dalšího poklesu. Startup Fortune uvádí, že Ripple dostal zpět 50 mil. XRP před lednovým uvolněním z escrow.
- 🏦 Makro a ekonomická politika: ↑ 23 · → 38 · ↓ 39 (7d 25/42/33), jistota střední.
  - Podle zápisu z prosincového FOMC počítají představitelé Fedu s dalším zvyšováním sazeb v roce 2027 (Economic Times a Livemint 31. 12., titulky v datovém listu).
  - US10Y je 5,06 % a DXY 107,1, obojí nad MA50.
  - QQQ je pod MA50 (−0,75 % za den), VIX 17,9 (+14 % za 5 d). Korelace XRP s QQQ za 30 d je 0,41 (datový list).
- 🌍 Geopolitika a události: ↑ 24 · → 38 · ↓ 38 (7d 25/42/33), jistota nízká.
  - 🧊 Křehkost K +0,57 („křehký“): špatné zprávy se dotahují (+1,07), dobré se mažou (−0,79).
  - Titulky z 31. 12. v datovém listu: Trump uvalil nová cla na měď (NBC News, London South East), obavy z války s Íránem zvedají ropu (Israel Hayom, Investing.com).
  - Kalendář ForexFactory v datovém listu chybí (HTTPError).
- ⛓️ On-chain: ↑ 25 · → 39 · ↓ 36 (7d 26/42/32), jistota nízká.
  - Stablecoiny jsou ploché ($278,6 mld., +0,15 % za 7 d, −0,27 % za 30 d; DefiLlama).
  - TVL XRPL je $0,02 mld., za 30 d −3,5 %.
  - Denní toky do XRP ETF za konec prosince 2026 jsem neověřil. Vyhledávání vracelo články bez jasného data nebo z roku 2025.
- 📜 Historie (základ): ↑ 25,8 · → 38,4 · ↓ 35,8 (7d 26,0/42,3/31,7), n = 3279, resp. 3302 dní při stejné volatilitě, beze změny z podkladu.

**Vyřazené vrstvy: všechny AI vrstvy** (technika, tradeři, sentiment, makro, geopolitika, on-chain). Po n = 32 mají všechny verdikt ❌. Celek (`final`) je proto roven historickému základu, zaokrouhlenému. Vrstvy se dál zapisují a měří.

## Scénáře 30 dní (cena k ~30. 1. 2027)
1. Býčí průraz (24 %): $0.831 – $1.02
   - Spouštěč: denní close nad high minulého týdne $0.8323 (nad poolem $0.80) a zavření CME gapu $0.818. Pomohla by úleva z extrémního strachu a NFP 8. 1. a CPI 13. 1. bez jestřábího překvapení.
   - Zneplatní: denní close pod $0.7357 (low minulého týdne).
2. Pokračování v pásmu (38 %): $0.689 – $0.831
   - Spouštěč: data i FOMC 26.–27. 1. bez překvapení. Cena se drží kolem POC 7 d $0.757 a value area $0.740–0.807.
   - Zneplatní: close mimo pásmo.
3. Medvědí pokračování (30 %): $0.609 – $0.689
   - Spouštěč: close pod $0.7357 a pod 52T low $0.6843, k tomu silné NFP/CPI a zvýšení sazeb 27. 1.
   - Zneplatní: denní close nad $0.80.
4. Šok (8 %): $0.50 – $0.609
   - Spouštěč: celotržní kapitulace pod 10. percentil 4týdenního pásma ($0.609), třeba eskalace kolem Íránu spolu s jestřábím Fedem.
   - Zneplatní: cena drží $0.68.

## Klíčová data a události v horizontu
- **1. 1. 2027**: měsíční uvolnění XRP z escrow (Startup Fortune, titulek v datovém listu).
- **8. 1. 2027**: NFP za prosinec. **13. 1. 2027**: CPI za prosinec. **26.–27. 1. 2027**: FOMC. Data jsou převzatá z rozborů z 29.–30. 12., dnes jsem je znovu neověřoval.
- **18. 1. 2027**: newyorská pravidla pro stablecoiny sladěná s GENIUS Act (FinanceFeeds, titulek v datovém listu).
- CME gap −2,6 % ($0.818 → $0.797) zatím není zavřený. Historicky se do 5 dní zavřelo 74 % gapů, náhodná úroveň 67 % (datový list, sessions).

## Spolehlivost
Úspěšnost z layer_track_record (n = 32, vše ❌ zatím nepřidává):
- Skill proti základu: technika −0,082, tradeři −0,038, sentiment −0,009, makro −0,002, geopolitika +0,015, on-chain +0,010.
- Žádná vrstva nepřekročila hranici +0,02, proto celek = historie.

FAKTA (se zdrojem):
- ceny, indikátory, funding, order book, F&G, stablecoiny, TVL, křehkost a titulky (datový list z rána 31. 12.),
- nálada (mood_log), zmínky a CryptoSlate (scout.json),
- nacenění Fedu ~85 % ([longbridge.com](https://longbridge.com/en/news/309835854)).

ODHAD:
- pravděpodobnosti vrstev a scénáře.
- Mírný sklon dolů ve vrstvách stojí na týdenním a měsíčním downtrendu a jestřábím Fedu. Proti němu jdou extrémní strach, neutrální funding a denní HH+HL.

Nejde o finanční poradenství.
