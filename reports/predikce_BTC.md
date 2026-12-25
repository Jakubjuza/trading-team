# 🔮 BTC – predikce ceny (25. 12. 2026, referenční cena $46 999 = close 23. 12.)

Celkově 7 dní: ↑ 35 % · → 40 % · ↓ 25 %   (růst = nad $49 546, pokles = pod $44 582)
Celkově 30 dní: ↑ 38 % · → 34,5 % · ↓ 27,5 %   (růst = nad $52 425, pokles = pod $42 134)
Kam se přiklání většina: Kalshi, cena BTC k 1. 1. 2027 (cryptorank.io, uložená kopie z 24. 12. 2026 10:13 UTC): $45–50k **46,4 %**, $50–55k 23,6 %, $40–45k 18,5 %, $55–60k 4,6 % ([cryptorank.io](https://cryptorank.io/prediction-markets/kxbtcy-27jan0100)). Po přepočtu na prahy (můj odhad) to dává asi ↑ 35 % · → 45 % · ↓ 20 %, tedy většina čeká pásmo. CME FedWatch ukazuje asi 85 % na zvýšení sazeb o 0,25 p. b. v lednu 2027 ([Reuters přes Virginia Business, 23. 12.](https://virginiabusiness.com/sticky-us-inflation-keeps-fed-on-track-for-2027-rate-hikes/)).

> **Zdroj dat:** podklad má svíčky jen do 23. 12. 2026 (záloha, živá data v sandboxu nejdou). **Datový list je ze 24. 12. 2026 12:48 UTC** (záloha z GitHub Actions). Deriváty, opce a order book jsou tedy asi 18 h staré. Proti referenční ceně $46 999 už cena vzrostla: mid order booku byl 24. 12. $48 478 (datový list) a radar desku 25. 12. 05:18 UTC zapsal $49 365 (research/narrative_log.jsonl). To je jen asi 0,4 % pod prahem růstu pro 7 dní, a proto je technika pro 7 dní posunutá k růstu.

## Podle vrstev (30 dní)
- 📈 Indikátory: ↑ 38 % · → 38 % · ↓ 24 % (nízká; pro 7 dní střední jistota: ↑ 42 · → 42 · ↓ 16).
  - Startovní bod: cena ~$49,4k je už 5 % nad referencí. Pokles pod $42 134 by znamenal −14,6 % od aktuální ceny, růst nad $52 425 jen +6,2 %.
  - Proti růstu hraje trend: 1D je klesající (close $47 055 pod EMA20 $48 465, EMA50 $56 257 a EMA200 $68 595, RSI 41). Týden je pod EMA21 se sklonem −10,5 % za 4 týdny.
  - Pro odraz: týdenní RSI 27 (přeprodané), 4H HH+HL, 1H RSI 71,7.
  - Úrovně: odpor je zeď asků $49 591 (1,59 M$), přímo na prahu 7 dní. Podporu tvoří zeď bidů $47 285 (1,51 M$) a POC 7 dní $45 479 (datový list).
  - Podle reports/scenarios.md se směr podle režimu v testu nepotvrdil, proto se u 30 dní od základu odchyluji jen málo.
- 👥 Tradeři a deriváty: ↑ 36 % · → 38 % · ↓ 26 % (nízká; pro 7 dní střední: ↑ 36 · → 44 · ↓ 20).
  - Kalshi k 1. 1. dává pásmu $45–50k 46,4 %.
  - Funding na Hyperliquid je 11 % p.a. (průměr 7 dní 8,7 %), tedy bez přeplněných longů.
  - Deribit: put/call OI 0,69, skew 25d +7,8 (puty dražší), ATM IV 30 dní 59,2 %, DVOL −10,4 % za 7 dní. Implikovaný pohyb 1σ za 7 dní je 8,19 % (datový list).
  - Likvidační pásma CoinGlass: ~$48,15–48,2k nad cenou, ~$44,3–44,4k a $43,55–43,6k pod ní ([crypto.news, 23. 12.](https://crypto.news/bitcoin-weekly-price-50000-rally-christmas-expiry/)).
  - Long/short ratio napříč burzami jsem neověřil.
- 💬 Sentiment a o čem se mluví: ↑ 41 % · → 33 % · ↓ 26 % (nízká).
  - Fear & Greed je 13 (Extreme Fear, před týdnem 8, průměr 30 dní 9,6). Extrémní strach beru jako kontrariánský kontext. 🌡️ nálada je 26 (medvědí pásmo, 24. 12.).
  - 📡 Radar za 24.–25. 12. převážil k býčím titulkům. Ze zdrojů s n ≥ 10 a úspěšností > 55 % se ozval jen Wu Blockchain (30 dní 24/36 = 67 %): přítok do ETF +282 M$ 24. 12. Ostatní býčí titulky jsou z „Analytici (Google News)“ s úspěšností 51 %.
  - Zmínky BTC v médiích jsou na 0,61× obvyklého průměru (research/scout.json), takže žádná euforie.
- 🏦 Makro a ekonomická politika: ↑ 36 % · → 34 % · ↓ 30 % (nízká).
  - Core PCE za listopad 3,4 % (nejvýš za 3 roky), PCE 3,8 %. FedWatch dává ~85 % na zvýšení v lednu a víc než 50 % na další v březnu ([Reuters, 23. 12.](https://virginiabusiness.com/sticky-us-inflation-keeps-fed-on-track-for-2027-rate-hikes/)). FOMC 27. 1. je až za 30denním horizontem (vyhodnocení 24. 1.), NFP 8. 1. a CPI v polovině ledna do něj spadají.
  - Proti BTC: US10Y 5,03 % a DXY 106,2, oba nad MA50.
  - Pro BTC: QQQ +6 % za 5 dní, VIX 15,6 (−23,6 % za 5 dní). Korelace s QQQ je jen 0,35 (datový list).
- 🌍 Geopolitika a události: ↑ 36 % · → 33 % · ↓ 31 % (nízká).
  - USA–Írán: 22. 12. Brent +3,6 % nad $93 po útocích na tankery v Hormuzu a na saúdská zařízení. 23. 12. ropa klesla po Trumpově „žádné okamžité akci“ ([warhistory.org](https://warhistory.org/maps/iran/2026-12-22/brent-crude-jumps-3-6-to-close-above-93-a-barrel-its-highest-in-nearly-three-weeks-as-attacks-on-tankers-in-the-gulf-and-houthi-claims-of-strikes-on-saudi-energy-sites-threaten-supplies)). NDTV Profit 24. 12.: Brent drží nad $90 i přes signály deeskalace (titulek v datovém listu).
  - 25. 12. 08:00 UTC byla čtvrtletní expirace na Deribitu, asi $10 mld. podle QCP ([crypto.news](https://crypto.news/bitcoin-weekly-price-50000-rally-christmas-expiry/)).
  - 🧊 Trh je křehký: K +0,58, před týdnem +0,38. Špatné zprávy se dotahují (+0,94), dobré se mažou (−0,79). To mírně zvyšuje váhu poklesu.
- ⛓️ On-chain: ↑ 37 % · → 34 % · ↓ 29 % (nízká).
  - Stablecoiny $278,2 mld., −0,6 % za 7 dní a −1,47 % za 30 dní, kapitál tedy odtéká (DefiLlama).
  - Hashrate 966 EH/s (+1 % za 30 dní), transakcí −4 % (datový list).
  - ETF: po −293,9 M$ v pondělí a úterý (Farside přes [crypto.news](https://crypto.news/bitcoin-weekly-price-50000-rally-christmas-expiry/)) přišel 24. 12. přítok +282 M$ (Wu Blockchain, research/narrative_log.jsonl). Za prosinec do 21. 12. odteklo 1,71 mld. $ ([Crypto Briefing](https://cryptobriefing.com/bitcoin-christmas-rally-volatility/)). Data jsou smíšená.
- 📜 Historie (základ): ↑ 38,4 % · → 33,9 % · ↓ 27,7 % (n = 3 589); pro 7 dní ↑ 33,6 · → 39,2 · ↓ 27,2 (n = 3 612).

Vyřazené vrstvy: žádné (layer_track_record je zatím prázdný). Celek = 0,5 × historie + 0,5 × vážený průměr vrstev (střední 2, nízká 1). Strop 0,65 nebyl potřeba.

## Scénáře 30 dní
1. **Býčí průraz (36 %): $52 425 – $70 000.**
   - Spouštěč: denní close nad $50k (Murrey $50k, týdenní max $49 588), pokračující přítoky do ETF a měkčí NFP 8. 1. Cíl relief rally $57,7–61,5k (Crypto Patel, [crypto.news](https://crypto.news/bitcoin-weekly-price-50000-rally-christmas-expiry/)), minulé měsíční minimum $55 150.
   - Zneplatní ho denní close pod $45 000.
2. **Pokračování v pásmu (34,5 %): $42 134 – $52 425.**
   - Spouštěč: po expiraci trh během svátků s nízkou likviditou čeká na NFP a FOMC a zeď $49,6k drží.
   - Zneplatní ho denní close mimo pásmo.
3. **Medvědí pokračování (21 %): $36 000 – $42 134.**
   - Spouštěč: silná lednová data posílí sázky na další zvýšení sazeb, vrátí se odlivy z ETF a padnou $44,3k a $42,5k (minimum 16. 12.).
   - Zneplatní ho denní close nad $50 000.
4. **Šok / kapitulace (8,5 %): $28 000 – $36 000.**
   - Spouštěč: ztráta 52týdenního minima $40 864 nebo eskalace USA–Írán s Brentem nad $100. 10. percentil pro 4 týdny je $35 319 (datový list).
   - Zneplatní ho udržení $40,9k na denním close.

## Klíčová data a události v horizontu
- 25. 12. 08:00 UTC: čtvrtletní expirace opcí BTC/ETH na Deribitu (~$10 mld., QCP).
- 1. 1. 2027: vyhodnocení 7denní predikce (denní close). Ve stejný den se vyhodnocuje i trh Kalshi.
- 8. 1. 2027: NFP (kalendář desku, research/lessons.md).
- Polovina ledna: CPI za prosinec. Přesné datum jsem neověřil, protože kalendář pro příští týden v datovém listu selhal (HTTPError).
- 24. 1. 2027: vyhodnocení 30denní predikce. FOMC 27. 1. (FedWatch ~85 % na zvýšení) je až po něm.

## Spolehlivost
Zatím málo dat: layer_track_record je prázdný a žádná vrstva nemá ≥ 30 vyhodnocení.

FAKTA (se zdrojem): ceny, prahy, indikátory, deriváty a opce z datového listu ze 24. 12. Dále kurzy Kalshi, FedWatch a PCE, ETF toky a Brent (URL výše).

ODHAD: všechny pravděpodobnosti vrstev, přepočet Kalshi na prahy a pásma scénářů. Hlavní slabina je zastaralá reference: cena už leží těsně pod prahem růstu pro 7 dní, takže výsledek za 7 dní rozhodne pár procent pohybu kolem $49,5–50k.

Nejde o finanční poradenství.
