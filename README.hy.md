# ST-Image

[English](README.md) · **Հայերեն**

ST-Image-ը Codex-ի համար նախատեսված յոթ գործիքների հավաքածու է։ Լուսանկարից կամ գաղափարից կարող եք ստանալ շապիկ, կարուսել, կինոազդագիր կամ շարժական պիտակներ։ Նկարները ստեղծում է ձեր միջավայրում հասանելի պատկերի գեներացման գործիքը։

![Շապիկների երեք օրինակ](previews/st-image-versatile-cover-designer/example-01.png)

## Տեղադրում

macOS-ի կամ Linux-ի տերմինալում գործարկեք հետևյալ հրամանները։ Պետք են Git և Python 3։

```sh
git clone https://github.com/HS0055/ST-Image-Skill.git
cd ST-Image-Skill
python3 scripts/install_skills.py --all --lang hy
```

Եթե ձեզ միայն կարուսելի գործիքն է պետք, երրորդ հրամանի փոխարեն գործարկեք `python3 scripts/install_skills.py --skill st-image-xhs-design --lang hy`։ Տեղադրիչը պահպանում է նույն անունով գոյություն ունեցող պանակները։

Բացեք նոր զրույց Codex-ում, կցեք ձեր լուսանկարը և գրեք, օրինակ՝

> $st-image-xhs-design Մեր նոր հավելվածի համար պատրաստիր 5 սլայդից բաղկացած հայերեն կարուսել՝ 4:5 չափի։ Նախ ցույց տուր միայն շապիկը և սպասիր իմ հաստատմանը։

## Ո՞ր գործիքն ընտրել

Սեղմեք նկարի վրա՝ այն մեծացնելու համար։ Գործիքի անունը բացում է ուղեցույցը։

| Գործիք | Ինչի համար է | Օրինակ 1 | Օրինակ 2 |
| --- | --- | :---: | :---: |
| [`$st-image-xhs-design`](docs/st-image-xhs-design.md) | Սոցիալական ցանցերի կարուսելներ՝ կոլաժով, մինիմալիստական ձևավորմամբ կամ խոշոր տառերով։ | [<img src="previews/examples/skate.jpg" width="58" alt="Սքեյթ Երևանում">](previews/examples/skate.jpg) | [<img src="previews/examples/sorbet.jpg" width="58" alt="Ծիրանի սորբետ">](previews/examples/sorbet.jpg) |
| [`$st-image-versatile-cover-designer`](docs/st-image-versatile-cover-designer.md) | Լուսանկարից շապիկ ստանալու համար ընտրեք [99 ոճերից](skills/st-image-versatile-cover-designer/references/style-catalog.md) մեկը։ | [<img src="previews/examples/tidal.jpg" width="58" alt="Ափագիծ">](previews/examples/tidal.jpg) | [<img src="previews/examples/pip.jpg" width="58" alt="Ամառային թողարկում">](previews/examples/pip.jpg) |
| [`$st-image-cinematic-poster`](docs/st-image-cinematic-poster.md) | Ֆիլմի համար ընտրեք [36 դասավորություններից](skills/st-image-cinematic-poster/references/layouts.md) մեկը։ | [<img src="previews/examples/molt.jpg" width="58" alt="Թիթեռի ուրվագիծ">](previews/examples/molt.jpg) | [<img src="previews/examples/last-stop.jpg" width="58" alt="Վերջին կանգառը">](previews/examples/last-stop.jpg) |
| [`$st-image-book-cinema`](docs/st-image-book-cinema.md) | Գրքի կամ հատվածի հիման վրա ստեղծեք կինոազդագիր՝ առանց ավարտը բացահայտելու։ | [<img src="previews/examples/library.jpg" width="58" alt="Ջրասույզ գրադարանը">](previews/examples/library.jpg) | [<img src="previews/examples/orchard.jpg" width="58" alt="Փոխառված րոպեներ">](previews/examples/orchard.jpg) |
| [`$st-image-portrait-gif-stickers`](docs/portrait-gif-stickers.md) | Ստեղծեք շարժական GIF պիտակներ՝ ընտրելով 12 ոճերից ու 6 թեմաներից։ | [<img src="previews/examples/wave.gif" width="58" alt="Կատվի ողջույնը">](previews/examples/wave.gif) | [<img src="previews/examples/hug.gif" width="58" alt="Աղվեսը սրտիկով">](previews/examples/hug.gif) |
| [`$st-image-pet-new-year-portrait`](docs/st-image-pet-new-year-portrait.md) | Կցեք ձեր ընտանի կենդանու լուսանկարը՝ տոնական դիմանկարների շարք ստանալու համար։ | [<img src="previews/examples/envelope.jpg" width="58" alt="Կարմիր ֆոն">](previews/examples/envelope.jpg) | [<img src="previews/examples/bauble.jpg" width="58" alt="Սպիտակ ֆոն">](previews/examples/bauble.jpg) |
| [`$st-image-wechat-red-packet-cover`](docs/st-image-wechat-red-packet-cover.md) | Ձևավորեք WeChat-ի նվերի ծրարը և ստուգեք այն նախքան արտահանումը։ | [<img src="previews/examples/koi.jpg" width="58" alt="Ոսկեգույն ձկներ">](previews/examples/koi.jpg) | [<img src="previews/examples/cranes.jpg" width="58" alt="Կռունկներ">](previews/examples/cranes.jpg) |

## Լեզուն և թարմացումները

`--lang hy` տարբերակը փոխում է տեղադրիչի ու թարմացնող ծրագրի հաղորդագրությունների լեզուն։ Նկարի տեքստի լեզուն նշեք հենց զրույցում։ Ճշգրիտ գրության համար խնդրեք հայերեն տեքստը տեղադրել առանձին շերտով և ստուգեք այն։

Թարմացնելու համար նույն պանակում գործարկեք `python3 scripts/update_skills.py --lang hy`։ Ծրագիրը տեղադրում է նաև բացակայող գործիքները, փոխարինելուց առաջ պահուստավորում է ճանաչված տարբերակները և անփոփոխ է թողնում անծանոթ պանակները։

Տեղային արտահանման համար անհրաժեշտ է Pillow, իսկ MP4 նախադիտման համար՝ նաև FFmpeg։ Դրանք առանձին են տեղադրվում։

[Տեղադրման մանրամասներ](docs/installation.md) · [Թարմացման ուղեցույց](docs/updating.md) · [Լիցենզիա](LICENSE)
